# Despliegue en AWS (ECS Fargate + RDS PostgreSQL)

> **Ensayo verificado (01/12/2026, eu-north-1).** Imagen `linux/amd64` en ECR, API y
> ejecutor en ECS e ingesta de 20 fragmentos con pgvector en RDS 17.12. Desde el Mac se
> comprobaron los códigos de la API, RAG, MCP, investigación y CloudWatch.
> [Resultados del ensayo](../evidencias/aws-ensayo-2026-12-01.md).

## Qué crea la plantilla

| Recurso | Para qué | Nota |
|---|---|---|
| VPC, subred pública y dos subredes de datos | Red propia del laboratorio | Sin NAT ni balanceador |
| Grupo de seguridad del agente | Entrada al puerto 8020 **solo desde tu IP /32**; salida 443 | Y salida 5432 solo hacia la base |
| Grupo de seguridad de datos | PostgreSQL solo acepta al agente | La base no tiene IP pública |
| RDS PostgreSQL `db.t4g.micro` | Memoria, fragmentos y trabajos | Contraseña gestionada por RDS en Secrets Manager |
| ECS Fargate: una tarea con dos contenedores | `api` (uvicorn) y `ejecutor` (investigaciones) | La misma imagen, distinto comando |
| CloudWatch Logs | Una línea JSON por turno | Retención de tres días |
| Roles IAM | Arranque del contenedor y lectura de los secretos | El rol de tarea no tiene permisos |

El servidor MCP no se despliega aparte: es un subproceso (stdio) dentro del contenedor `api`.

## Qué cambia respecto a local y qué no

| | Local | AWS |
|---|---|---|
| Código e imagen | Los mismos | Los mismos (imagen por digest) |
| Configuración | `.env` o variables | Variables de la tarea |
| Contraseña de la base | Ficticia en `compose.yaml` | Secrets Manager, inyectada como `S20_DB_PASSWORD` |
| Clave del modelo | Variable local | Secrets Manager (solo perfil real) |
| PostgreSQL | Contenedor en tu portátil | RDS privado |
| Logs | Terminal | CloudWatch Logs |
| Tokens de laboratorio | Los del ejemplo | **Otros**, propios (parámetro `Usuarios`) |

## Pasos

Sustituye `<…>` por tus valores. Usa el perfil del laboratorio y su Región asignada en todos
los comandos. Comprueba en privado que STS devuelve la cuenta esperada antes de crear recursos.

```bash
LAB='s20-<tu-nombre>'
REGION='<tu-region>'
export AWS_PROFILE='<perfil-del-laboratorio>'
CUENTA=$(aws sts get-caller-identity --region "$REGION" --query Account --output text)

# 1. Repositorio de imágenes y publicación (la arquitectura debe ser linux/amd64)
aws ecr create-repository --repository-name "$LAB" --region "$REGION" >/dev/null
aws ecr get-login-password --region "$REGION" | docker login --username AWS --password-stdin "$CUENTA.dkr.ecr.$REGION.amazonaws.com"
docker build --platform linux/amd64 -t "$LAB:local" .
docker tag "$LAB:local" "$CUENTA.dkr.ecr.$REGION.amazonaws.com/$LAB:v1"
docker push "$CUENTA.dkr.ecr.$REGION.amazonaws.com/$LAB:v1" >/dev/null
DIGEST=$(aws ecr describe-images --repository-name "$LAB" --image-ids imageTag=v1 --region "$REGION" --query 'imageDetails[0].imageDigest' --output text)

# 2. Versión de PostgreSQL disponible en tu Región (elige una 17.x de la lista)
aws rds describe-orderable-db-instance-options --engine postgres --db-instance-class db.t4g.micro \
  --region "$REGION" --query 'OrderableDBInstanceOptions[?StorageType==`gp3`].EngineVersion' --output text
VERSION='<17.x>'

# 3. Crear la pila con tokens aleatorios en un directorio ignorado por Git.
umask 077
PRIVADO=$(mktemp -d .venv/s20-aws.XXXXXX)
Cidr="$(curl -fsS https://checkip.amazonaws.com)/32"
uv run python - "$PRIVADO" "$LAB" "$CUENTA.dkr.ecr.$REGION.amazonaws.com/$LAB@$DIGEST" "$Cidr" "$VERSION" <<'PY'
import json
import secrets
import sys
from pathlib import Path

directorio, lab, imagen, cidr, version = sys.argv[1:]
usuarios = ",".join(f"{secrets.token_urlsafe(32)}:{nombre}" for nombre in ("ana", "luis"))
parametros = dict(Lab=lab, ImageUri=imagen, AllowedCidr=cidr, VersionPostgres=version,
                  Perfil="doble", Usuarios=usuarios)
Path(directorio, "parametros.json").write_text(json.dumps([
    {"ParameterKey": clave, "ParameterValue": valor} for clave, valor in parametros.items()
]))
PY
aws cloudformation create-stack --region "$REGION" --stack-name "$LAB" \
  --template-body file://infra/plantilla.json --capabilities CAPABILITY_IAM \
  --timeout-in-minutes 35 \
  --parameters "file://$PRIVADO/parametros.json" >/dev/null
aws cloudformation wait stack-create-complete --stack-name "$LAB" --region "$REGION"

# 4. Ingesta puntual: misma definición y red del servicio.
TAREA_DEF=$(aws ecs describe-services --cluster "$LAB" --services "$LAB" --region "$REGION" \
  --query 'services[0].taskDefinition' --output text)
aws ecs describe-services --cluster "$LAB" --services "$LAB" --region "$REGION" \
  --query 'services[0].networkConfiguration' > "$PRIVADO/red.json"
INGESTA=$(aws ecs run-task --cluster "$LAB" --task-definition "$TAREA_DEF" --launch-type FARGATE \
  --platform-version 1.4.0 --network-configuration "file://$PRIVADO/red.json" --region "$REGION" \
  --overrides '{"containerOverrides":[{"name":"api","command":["python","-m","agente.cli","ingestar"]}]}' \
  --query 'tasks[0].taskArn' --output text)
aws ecs wait tasks-stopped --cluster "$LAB" --tasks "$INGESTA" --region "$REGION"
aws ecs describe-tasks --cluster "$LAB" --tasks "$INGESTA" --region "$REGION" \
  --query "tasks[0].containers[?name=='api'].exitCode" --output text
aws logs get-log-events --log-group-name "/thepower/$LAB" --log-stream-name "api/api/${INGESTA##*/}" \
  --region "$REGION" --query 'events[].message' --output text

# 5. IP pública de la tarea del servicio y comprobación.
TAREA=$(aws ecs list-tasks --cluster "$LAB" --service-name "$LAB" --region "$REGION" --query 'taskArns[0]' --output text)
ENI=$(aws ecs describe-tasks --cluster "$LAB" --tasks "$TAREA" --region "$REGION" --query "tasks[0].attachments[0].details[?name=='networkInterfaceId'].value" --output text)
IP=$(aws ec2 describe-network-interfaces --network-interface-ids "$ENI" --region "$REGION" --query 'NetworkInterfaces[0].Association.PublicIp' --output text)
curl -s "http://$IP:8020/health"
```

La ingesta termina con código 0, 10 documentos y 20 fragmentos. Usa la definición del
servicio con el comando de `api` sustituido, así que no hace falta ECS Exec ni registrar
otra revisión. El contenedor `ejecutor` depende del estado sano de `api` y la tarea termina
cuando sale `api`, que es el contenedor esencial. Para la prueba de HTTP sigue el recorrido
de [comandos.md](comandos.md#diapositiva-10--api) con los tokens de laboratorio que generaste.

## Limpieza

```bash
aws cloudformation delete-stack --stack-name "$LAB" --region "$REGION"
aws cloudformation wait stack-delete-complete --stack-name "$LAB" --region "$REGION"
aws ecr delete-repository --repository-name "$LAB" --force --region "$REGION" >/dev/null
if [ -n "${TAREA_DEF:-}" ]; then
  aws ecs delete-task-definitions --task-definitions "$TAREA_DEF" --region "$REGION" >/dev/null
fi
rm -f "$PRIVADO/parametros.json" "$PRIVADO/red.json"
rmdir "$PRIVADO"
```

La pila borra la base con sus copias automáticas y el secreto que creó RDS. CloudFormation
da de baja la revisión de ECS y el comando del ejemplo solicita su borrado definitivo.
El repositorio ECR y el secreto de la clave del modelo (si creaste uno) se borran aparte.
Comprueba las revisiones por familia con `aws ecs list-task-definitions`: una revisión
en `DELETE_IN_PROGRESS` sigue pendiente de purga por parte de ECS.

## Avisos

- **HTTP sin TLS.** La API queda en `http://IP:8020`, accesible solo desde tu IP. Es un
  laboratorio: en producción va detrás de un balanceador con HTTPS.
- **Coste.** Fargate, RDS, almacenamiento, Secrets Manager y logs facturan mientras existan.
  No se incluye una estimación: consulta la [calculadora de AWS](https://calculator.aws/) para tu
  Región y borra la pila al terminar.
- **Copias de seguridad.** Retención de un día y borrado con la instancia: adecuado para una
  práctica, no para datos que importen.
- **pgvector en RDS.** `esquema.sql` ejecuta `CREATE EXTENSION IF NOT EXISTS vector` con el
  usuario maestro. La preparación y la ingesta de 20 fragmentos terminaron correctamente
  en RDS 17.11 en el ensayo del 26/11.
