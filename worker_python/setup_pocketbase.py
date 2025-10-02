# setup_pocketbase.py
# Script para configurar PocketBase automáticamente usando la API REST

import requests
import json
from dotenv import load_dotenv
import os

# Cargar variables de entorno
load_dotenv('.env_worker')

POCKETBASE_URL = os.getenv("POCKETBASE_URL", "http://127.0.0.1:8090")
PB_ADMIN_EMAIL = os.getenv("PB_ADMIN_EMAIL", "rojasalexander10@gmail.com")
PB_ADMIN_PASSWORD = os.getenv("PB_ADMIN_PASSWORD", "Mx32sysuwu")

def authenticate_admin():
    """Autenticar como administrador"""
    try:
        response = requests.post(f"{POCKETBASE_URL}/api/collections/_superusers/auth-with-password", 
                               json={"identity": PB_ADMIN_EMAIL, "password": PB_ADMIN_PASSWORD})
        response.raise_for_status()
        token = response.json()["token"]
        return token
    except Exception as e:
        print(f"❌ Error al autenticar: {e}")
        return None

def create_collection(token, name, schema):
    """Crear una colección"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.post(f"{POCKETBASE_URL}/api/collections", 
                               json={"name": name, "schema": schema},
                               headers=headers)
        response.raise_for_status()
        print(f"✅ Colección '{name}' creada exitosamente")
        return True
    except Exception as e:
        if "already exists" in str(e) or "duplicate" in str(e).lower():
            print(f"⚠️ Colección '{name}' ya existe")
            return True
        else:
            print(f"❌ Error al crear colección '{name}': {e}")
            return False

def create_record(token, collection, data):
    """Crear un registro"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.post(f"{POCKETBASE_URL}/api/collections/{collection}/records", 
                               json=data, headers=headers)
        response.raise_for_status()
        print(f"✅ Registro creado en {collection}")
        return True
    except Exception as e:
        if "already exists" in str(e) or "duplicate" in str(e).lower():
            print(f"⚠️ Registro ya existe en {collection}")
            return True
        else:
            print(f"❌ Error al crear registro en {collection}: {e}")
            return False

def main():
    print("🚀 Configurando PocketBase automáticamente...")
    
    # Autenticar
    token = authenticate_admin()
    if not token:
        print("❌ No se pudo autenticar. Abortando.")
        return
    
    print("✅ Autenticado exitosamente")
    
    # Crear colección 'estados'
    estados_schema = [
        {"name": "clave", "type": "text", "required": True, "unique": True},
        {"name": "nombre", "type": "text", "required": True},
        {"name": "id_api", "type": "number", "required": True}
    ]
    
    if not create_collection(token, "estados", estados_schema):
        return
    
    # Crear colección 'api_data'
    api_data_schema = [
        {"name": "estado_id", "type": "relation", "required": True, "options": {"collectionId": "", "maxSelect": 1, "cascadeDelete": False}},
        {"name": "api_name", "type": "text", "required": True},
        {"name": "api_url", "type": "text"},
        {"name": "raw_data", "type": "json"},
        {"name": "processed_data", "type": "json"},
        {"name": "last_updated", "type": "date"},
        {"name": "status", "type": "text"},
        {"name": "error_message", "type": "text"}
    ]
    
    if not create_collection(token, "api_data", api_data_schema):
        return
    
    # Obtener ID de la colección estados para la relación
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{POCKETBASE_URL}/api/collections", headers=headers)
        collections = response.json()["items"]
        estados_collection_id = None
        for col in collections:
            if col["name"] == "estados":
                estados_collection_id = col["id"]
                break
        
        if estados_collection_id:
            # Actualizar el schema de api_data con el ID correcto de la relación
            api_data_schema[0]["options"]["collectionId"] = estados_collection_id
            print(f"📍 ID de colección estados: {estados_collection_id}")
        
    except Exception as e:
        print(f"⚠️ No se pudo obtener ID de colección estados: {e}")
    
    # Insertar estados de prueba
    print("\n📍 Insertando estados de prueba...")
    
    estados_data = [
        {"clave": "jalisco", "nombre": "Jalisco", "id_api": 14},
        {"clave": "guanajuato", "nombre": "Guanajuato", "id_api": 11},
        {"clave": "mexico", "nombre": "Estado de México", "id_api": 15},
        {"clave": "ciudad de mexico", "nombre": "Ciudad de México", "id_api": 9},
        {"clave": "aguascalientes", "nombre": "Aguascalientes", "id_api": 1},
        {"clave": "baja california", "nombre": "Baja California", "id_api": 2},
        {"clave": "baja california sur", "nombre": "Baja California Sur", "id_api": 3},
        {"clave": "campeche", "nombre": "Campeche", "id_api": 4},
        {"clave": "coahuila", "nombre": "Coahuila", "id_api": 5},
        {"clave": "colima", "nombre": "Colima", "id_api": 6}
    ]
    
    for estado in estados_data:
        create_record(token, "estados", estado)
    
    print("\n🎉 Configuración completada!")
    print("🎯 Ahora puedes ejecutar: python main_worker.py")

if __name__ == "__main__":
    main()
