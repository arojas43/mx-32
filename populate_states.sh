#!/bin/bash
# Script para poblar la colección 'estados' con los 32 estados de México.

echo "🚀 Poblando la base de datos con los 32 estados..."
echo "(Es normal ver errores para los estados que ya existen)"

./pocketbase records create estados --data 'clave="aguascalientes"' --data 'nombre="Aguascalientes"' --data 'id_api=1'
./pocketbase records create estados --data 'clave="baja california"' --data 'nombre="Baja California"' --data 'id_api=2'
./pocketbase records create estados --data 'clave="baja california sur"' --data 'nombre="Baja California Sur"' --data 'id_api=3'
./pocketbase records create estados --data 'clave="campeche"' --data 'nombre="Campeche"' --data 'id_api=4'
./pocketbase records create estados --data 'clave="coahuila"' --data 'nombre="Coahuila de Zaragoza"' --data 'id_api=5'
./pocketbase records create estados --data 'clave="colima"' --data 'nombre="Colima"' --data 'id_api=6'
./pocketbase records create estados --data 'clave="chiapas"' --data 'nombre="Chiapas"' --data 'id_api=7'
./pocketbase records create estados --data 'clave="chihuahua"' --data 'nombre="Chihuahua"' --data 'id_api=8'
./pocketbase records create estados --data 'clave="ciudad de mexico"' --data 'nombre="Ciudad de México"' --data 'id_api=9'
./pocketbase records create estados --data 'clave="durango"' --data 'nombre="Durango"' --data 'id_api=10'
./pocketbase records create estados --data 'clave="guanajuato"' --data 'nombre="Guanajuato"' --data 'id_api=11'
./pocketbase records create estados --data 'clave="guerrero"' --data 'nombre="Guerrero"' --data 'id_api=12'
./pocketbase records create estados --data 'clave="hidalgo"' --data 'nombre="Hidalgo"' --data 'id_api=13'
./pocketbase records create estados --data 'clave="jalisco"' --data 'nombre="Jalisco"' --data 'id_api=14'
./pocketbase records create estados --data 'clave="mexico"' --data 'nombre="México"' --data 'id_api=15'
./pocketbase records create estados --data 'clave="michoacan"' --data 'nombre="Michoacán de Ocampo"' --data 'id_api=16'
./pocketbase records create estados --data 'clave="morelos"' --data 'nombre="Morelos"' --data 'id_api=17'
./pocketbase records create estados --data 'clave="nayarit"' --data 'nombre="Nayarit"' --data 'id_api=18'
./pocketbase records create estados --data 'clave="nuevo leon"' --data 'nombre="Nuevo León"' --data 'id_api=19'
./pocketbase records create estados --data 'clave="oaxaca"' --data 'nombre="Oaxaca"' --data 'id_api=20'
./pocketbase records create estados --data 'clave="puebla"' --data 'nombre="Puebla"' --data 'id_api=21'
./pocketbase records create estados --data 'clave="queretaro"' --data 'nombre="Querétaro"' --data 'id_api=22'
./pocketbase records create estados --data 'clave="quintana roo"' --data 'nombre="Quintana Roo"' --data 'id_api=23'
./pocketbase records create estados --data 'clave="san luis potosi"' --data 'nombre="San Luis Potosí"' --data 'id_api=24'
./pocketbase records create estados --data 'clave="sinaloa"' --data 'nombre="Sinaloa"' --data 'id_api=25'
./pocketbase records create estados --data 'clave="sonora"' --data 'nombre="Sonora"' --data 'id_api=26'
./pocketbase records create estados --data 'clave="tabasco"' --data 'nombre="Tabasco"' --data 'id_api=27'
./pocketbase records create estados --data 'clave="tamaulipas"' --data 'nombre="Tamaulipas"' --data 'id_api=28'
./pocketbase records create estados --data 'clave="tlaxcala"' --data 'nombre="Tlaxcala"' --data 'id_api=29'
./pocketbase records create estados --data 'clave="veracruz"' --data 'nombre="Veracruz de Ignacio de la Llave"' --data 'id_api=30'
./pocketbase records create estados --data 'clave="yucatan"' --data 'nombre="Yucatán"' --data 'id_api=31'
./pocketbase records create estados --data 'clave="zacatecas"' --data 'nombre="Zacatecas"' --data 'id_api=32'

echo "✅ ¡Población completada! Ahora deberías tener los 32 estados en tu base de datos."
