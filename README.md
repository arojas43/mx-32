# MX-32

Sistema de extracción y visualización de datos para México (estados y municipios).

## Descripción

MX-32 es una aplicación web que permite extraer, procesar y visualizar datos de los 32 estados de México. El sistema incluye un backend Python con API, una base de datos PocketBase y un frontend web.

## Características

- **Backend Python**: API REST para procesamiento de datos
- **Base de datos**: PocketBase para almacenamiento de datos
- **Frontend**: Interfaz web con Flask
- **ETL**: Proceso de extracción, transformación y carga de datos
- **API de datos**: Integración con APIs externas de México

## Estructura del Proyecto

```
mx-32/
├── frontend_server.py          # Servidor web Flask
├── frontend_example.html       # Ejemplo de interfaz
├── templates/
│   └── index.html             # Plantilla principal
├── worker_python/             # Backend Python
│   ├── main_worker.py         # Worker principal
│   ├── api_server.py          # Servidor API
│   ├── modules/
│   │   ├── extractor.py       # Módulo de extracción
│   │   └── pb_client.py       # Cliente PocketBase
│   └── venv/                  # Entorno virtual
├── pb_data/                   # Datos de PocketBase
├── pb_migrations/             # Migraciones de base de datos
├── pb_public/                 # Archivos públicos
└── setup_collections.sh       # Script de configuración
```

## Requisitos

- Python 3.10+
- PocketBase
- Flask
- requests
- python-dotenv

## Instalación

1. Clona el repositorio:
```bash
git clone <url-del-repositorio>
cd mx-32
```

2. Configura el entorno virtual:
```bash
cd worker_python
python -m venv venv
source venv/bin/activate  # En Linux/Mac
# o
venv\Scripts\activate     # En Windows
```

3. Instala las dependencias:
```bash
pip install -r requirements.txt
```

4. Configura PocketBase y ejecuta las migraciones:
```bash
./setup_collections.sh
```

## Uso

1. Inicia PocketBase:
```bash
./pocketbase serve
```

2. Ejecuta el worker de extracción:
```bash
cd worker_python
python main_worker.py
```

3. Inicia el servidor API:
```bash
cd worker_python
python api_server.py
```

4. Inicia el frontend:
```bash
python frontend_server.py
```

## API Endpoints

- `GET /api/states` - Obtener lista de estados
- `GET /api/data` - Obtener datos procesados
- `POST /api/process` - Procesar nuevos datos

## Configuración

El sistema se configura principalmente a través de variables de entorno y archivos de configuración en `worker_python/api_config.py`.

## Contribución

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.
