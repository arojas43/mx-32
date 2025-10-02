#!/bin/bash

# Script para configurar las colecciones de PocketBase
# Ejecutar desde la carpeta mx-32

echo "🚀 Configurando colecciones de PocketBase..."

# Crear colección 'estados'
echo "📋 Creando colección 'estados'..."
./pocketbase collections create \
  --name "estados" \
  --schema "clave:Text:required,unique|nombre:Text:required|id_api:Number:required"

# Crear colección 'api_data'
echo "📋 Creando colección 'api_data'..."
./pocketbase collections create \
  --name "api_data" \
  --schema "estado_id:Relation:estados|api_name:Text:required|api_url:Text|raw_data:Json|processed_data:Json|last_updated:DateTime|status:Text|error_message:Text"

# Insertar algunos estados de prueba
echo "📍 Insertando estados de prueba..."

# Jalisco
./pocketbase records create estados \
  --data "clave=jalisco" \
  --data "nombre=Jalisco" \
  --data "id_api=14"

# Guanajuato
./pocketbase records create estados \
  --data "clave=guanajuato" \
  --data "nombre=Guanajuato" \
  --data "id_api=11"

# Estado de México
./pocketbase records create estados \
  --data "clave=mexico" \
  --data "nombre=Estado de México" \
  --data "id_api=15"

# Ciudad de México
./pocketbase records create estados \
  --data "clave=ciudad de mexico" \
  --data "nombre=Ciudad de México" \
  --data "id_api=9"

# Aguascalientes
./pocketbase records create estados \
  --data "clave=aguascalientes" \
  --data "nombre=Aguascalientes" \
  --data "id_api=1"

echo "✅ Configuración completada!"
echo "🎯 Ahora puedes ejecutar el Worker ETL"
