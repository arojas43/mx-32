# debug_collections.py
# Script para debuggear las colecciones de PocketBase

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

def list_collections(token):
    """Listar todas las colecciones"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{POCKETBASE_URL}/api/collections", headers=headers)
        response.raise_for_status()
        collections = response.json()["items"]
        
        print("📋 Colecciones disponibles:")
        for col in collections:
            print(f"  - {col['name']} (ID: {col['id']})")
            print(f"    Schema: {[field['name'] for field in col['schema']]}")
        
        return collections
    except Exception as e:
        print(f"❌ Error al listar colecciones: {e}")
        return []

def list_estados(token):
    """Listar todos los estados"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{POCKETBASE_URL}/api/collections/estados/records", headers=headers)
        response.raise_for_status()
        records = response.json()["items"]
        
        print(f"\n📍 Estados en la base de datos ({len(records)} registros):")
        for record in records:
            print(f"  - {record['clave']} | {record['nombre']} | ID API: {record['id_api']} | ID: {record['id']}")
        
        return records
    except Exception as e:
        print(f"❌ Error al listar estados: {e}")
        return []

def test_filter(token):
    """Probar diferentes tipos de filtros"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        
        # Probar filtro simple
        print("\n🔍 Probando filtro simple...")
        response = requests.get(f"{POCKETBASE_URL}/api/collections/estados/records?filter=clave='jalisco'", headers=headers)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Resultados: {len(data['items'])} registros")
            for item in data['items']:
                print(f"  - {item['clave']}")
        else:
            print(f"Error: {response.text}")
        
        # Probar sin filtro
        print("\n🔍 Probando sin filtro...")
        response = requests.get(f"{POCKETBASE_URL}/api/collections/estados/records", headers=headers)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Total registros: {len(data['items'])}")
        
    except Exception as e:
        print(f"❌ Error en pruebas: {e}")

def main():
    print("🔍 Debugging PocketBase collections...")
    
    # Autenticar
    token = authenticate_admin()
    if not token:
        print("❌ No se pudo autenticar. Abortando.")
        return
    
    print("✅ Autenticado exitosamente")
    
    # Listar colecciones
    collections = list_collections(token)
    
    # Listar estados
    estados = list_estados(token)
    
    # Probar filtros
    test_filter(token)

if __name__ == "__main__":
    main()
