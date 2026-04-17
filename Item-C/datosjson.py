#!/usr/bin/env python3
import json
from datetime import datetime

# Abrir archivo JSON y guardarlo en json_file
with open("myfile.json", "r") as json_file:
    # Cargar contenido en ourjson
    ourjson = json.load(json_file)

# Obtener datos
token = ourjson.get("token")
expira = ourjson.get("expires")

print("=== Resultado ===")
print("Token:", token)

# Calcular tiempo restante
if expira:
    try:
        fecha_exp = datetime.fromisoformat(expira)
        ahora = datetime.now()
        tiempo_restante = fecha_exp - ahora

        print("Tiempo restante antes de expirar:", tiempo_restante)
    except:
        print("Error en formato de fecha")
else:
    print("No se encontró fecha de expiración")
