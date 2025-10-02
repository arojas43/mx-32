# MX-32

Sistema completo de extracción y visualización de datos para México (estados y municipios).

## Descripción

MX-32 es una aplicación web moderna que permite extraer, procesar y visualizar datos de los 32 estados de México. El sistema incluye un frontend React/Next.js, un backend Python con API, una base de datos PocketBase y un proceso ETL automatizado.

## Características

- **Frontend Next.js**: Aplicación web moderna con React, TypeScript y Tailwind CSS
- **Backend Python**: API REST para procesamiento de datos con Flask
- **Base de datos**: PocketBase para almacenamiento de datos
- **ETL**: Proceso automatizado de extracción, transformación y carga de datos
- **API de datos**: Integración con APIs externas de México
- **Interfaz moderna**: Dashboard interactivo con mapas y visualizaciones

## Estructura del Proyecto

```
mx-32/
├── src/                       # Frontend Next.js/React
│   ├── app/                   # Páginas de la aplicación
│   ├── components/            # Componentes React
│   ├── lib/                   # Utilidades y configuración
│   └── types/                 # Tipos TypeScript
├── public/                    # Archivos estáticos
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
├── frontend_server.py         # Servidor Flask (legacy)
├── templates/                 # Plantillas Flask (legacy)
├── package.json               # Dependencias Node.js
├── requirements.txt           # Dependencias Python
└── setup_collections.sh       # Script de configuración
```

## Requisitos

### Backend
- Python 3.10+
- PocketBase
- Flask
- requests
- python-dotenv
- pocketbase-sdk

### Frontend
- Node.js 18+
- Next.js 15+
- React 19+
- TypeScript
- Tailwind CSS

## Instalación

1. **Clona el repositorio:**
```bash
git clone https://github.com/arojas43/mx-32.git
cd mx-32
```

2. **Configura el Backend (Python):**
```bash
cd worker_python
python -m venv venv
source venv/bin/activate  # En Linux/Mac
# o
venv\Scripts\activate     # En Windows

pip install -r ../requirements.txt
```

3. **Configura el Frontend (Node.js):**
```bash
npm install
# o
yarn install
```

4. **Configura PocketBase:**
```bash
./setup_collections.sh
```

## Uso

1. **Inicia PocketBase:**
```bash
./pocketbase serve
```

2. **Ejecuta el worker de extracción:**
```bash
cd worker_python
source venv/bin/activate  # Activa el entorno virtual
python main_worker.py
```

3. **Inicia el servidor API:**
```bash
cd worker_python
source venv/bin/activate  # Activa el entorno virtual
python api_server.py
```

4. **Inicia el Frontend Next.js:**
```bash
npm run dev
# o
yarn dev
```

5. **Frontend Legacy (Flask) - Opcional:**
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
