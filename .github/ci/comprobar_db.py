"""Una suite de integración verde debe haber ejercitado la base de datos."""

import sys
import xml.etree.ElementTree as ET

casos = ET.parse(sys.argv[1]).findall(".//testcase")
if not casos or any(caso.find("skipped") is not None for caso in casos):
    sys.exit("PostgreSQL: la suite está vacía o contiene pruebas omitidas.")
print(f"PostgreSQL: {len(casos)} pruebas ejecutadas.")
