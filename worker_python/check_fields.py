# check_fields.py
# Script para verificar los campos reales de las colecciones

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

def check_collection_details(token):
    """Verificar detalles de la colección estados"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{POCKETBASE_URL}/api/collections/estados", headers=headers)
        response.raise_for_status()
        collection = response.json()
        
        print("📋 Detalles de la colección 'estados':")
        print(f"  Nombre: {collection.get('name', 'N/A')}")
        print(f"  ID: {collection.get('id', 'N/A')}")
        print(f"  Schema:")
        for field in collection.get('schema', []):
            print(f"    - {field.get('name', 'N/A')} ({field.get('type', 'N/A')})")
        
        return collection
    except Exception as e:
        print(f"❌ Error al obtener detalles: {e}")
        return None

def check_records(token):
    """Verificar los registros existentes"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{POCKETBASE_URL}/api/collections/estados/records", headers=headers)
        response.raise_for_status()
        data = response.json()
        
        print(f"\n📍 Registros en la colección ({len(data['items'])}):")
        if data['items']:
            # Mostrar las claves del primer registro
            first_record = data['items'][0]
            print(f"  Campos disponibles: {list(first_record.keys())}")
            
            # Mostrar algunos registros
            for i, record in enumerate(data['items'][:3]):
                print(f"  Registro {i+1}: {record}")
        
        return data['items']
    except Exception as e:
        print(f"❌ Error al obtener registros: {e}")
        return []

def main():
    print("🔍 Verificando campos de las colecciones...")
    
    # Autenticar
    token = authenticate_admin()
    if not token:
        print("❌ No se pudo autenticar. Abortando.")
        return
    
    print("✅ Autenticado exitosamente")
    
    # Verificar colección
    collection = check_collection_details(token)
    
    # Verificar registros
    records = check_records(token)

if __name__ == "__main__":
    main()
