# Segundo ensayo de S20 en AWS · 01/12/2026

Pila `s20-ensayo` en la Región asignada `eu-north-1`. Perfil doble y datos ficticios.
El despliegue comenzó a las 00:30 (Madrid) y la creación de la pila tardó 10 min 40 s.

| Comprobación | Resultado |
|---|---|
| Imagen y servicio | Imagen `linux/amd64` publicada en ECR por digest. CloudFormation llegó a `CREATE_COMPLETE`. La tarea ECS arrancó la API y el ejecutor. |
| PostgreSQL y pgvector | RDS PostgreSQL 17.12 privado. La tarea puntual de ingesta terminó con código 0 y CloudWatch registró 10 documentos y 20 fragmentos. |
| HTTP desde el Mac | `/health` devolvió **200** y mostró 20 fragmentos en PostgreSQL. `/chat` devolvió **401** sin token, **200** para Ana y **404** para Luis en el hilo de Ana. |
| RAG y MCP | La consulta sobre el plan Estándar devolvió una cita de la política interna. La consulta del T-100 devolvió la fuente `ticket:T-100` y la llamada `consultar_ticket`. |
| Ejecutor e investigación | El ejecutor de ECS completó un trabajo con una cita interna y dos fuentes públicas. Al repetir la petición, se recuperó la misma investigación. |
| CloudWatch | El `request_id` de la respuesta coincidió con el registrado en CloudWatch para el turno de RAG y para el turno de MCP. |

Para localizar las comprobaciones en CloudWatch mientras exista el grupo de logs:

- RAG: `78815748-d0ae-4904-8b59-a53c77b0c516`
- MCP: `ad06256a-158c-4a9e-aaec-1472dfc293cf`

La verificación reunió los mensajes multilínea de la ingesta antes de leer el JSON.
CloudFormation registró el inicio de la creación a las 00:30:47 CET y `CREATE_COMPLETE`
a las 00:41:27. La limpieza estaba prevista para las 03:15, con límite a las 03:30.
Los eventos reales muestran `DELETE_IN_PROGRESS` a las 04:47:18 y `DELETE_COMPLETE`
a las 04:51:41. La pila existió 4 h 20 min 54 s y superó la ventana de tres horas.
Se comprobó el historial en la consola de Estocolmo y con `describe-stack-events`.

El inventario posterior confirmó la eliminación de los 21 recursos de la pila. Las consultas
a ECS, ECR, RDS, Secrets Manager y CloudWatch devolvieron cero clústeres activos, revisiones
de tarea, repositorios, instancias, snapshots, copias automatizadas, secretos de RDS y
grupos de logs del ensayo. El coste individual quedó sin verificar en Cost Explorer.
