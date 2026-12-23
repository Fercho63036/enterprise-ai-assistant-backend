# Enterprise AI Assistant Backend

Estructura inicial del backend de Enterprise AI Assistant. La aplicación utiliza FastAPI y una organización de monolito modular. En esta fase solo está implementado el endpoint de salud.

## Ejecución local

Se requiere Python 3.13. `requirements.txt` contiene las dependencias existentes del proyecto.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload --reload-dir app
```

Swagger UI está disponible en `http://127.0.0.1:8000/docs` y el esquema OpenAPI en `http://127.0.0.1:8000/openapi.json`. `GET /api/v1/health` responde `{"status":"ok"}`. No se necesitan bases de datos, caché, LLM ni servicios cloud para iniciar la aplicación.

Para cambiar el título de la aplicación o la etiqueta del entorno, copia `.env.example` a `.env` y edita `APP_NAME` o `APP_ENVIRONMENT`. No incluyas `.env` en Git.

## Arquitectura

`app/main.py` crea la aplicación. `app/api/v1/router.py` registra las rutas versionadas. `app/core/` contiene la configuración compartida. `app/modules/` reserva los límites para auth, users, documents, RAG, chat, agents, audit y monitoring. `app/infrastructure/` alojará adaptadores compartidos y `app/workers/` queda reservado para trabajos en segundo plano. Los directorios vacíos no representan funcionalidades implementadas.

Cuando un módulo complejo lo necesite, puede organizarse en `domain/` (reglas y contratos), `application/` (casos de uso), `infrastructure/` (adaptadores específicos) y `presentation/` (HTTP). Los módulos sencillos solo incorporarán las capas necesarias. La decisión se documenta en [ADR 0001](docs/decisions/0001-modular-monolith.md).

`migrations/`, `scripts/`, `tests/` y `docs/` quedan preparados para etapas posteriores. Aún no se implementan migraciones, CI, autenticación, gestión documental, RAG ni agentes de IA.

## Verificación

```bash
source .venv/bin/activate
python -m unittest discover -s tests/integration -p 'test_*.py'
```

Estas pruebas usan los paquetes FastAPI y HTTPX ya instalados; no requieren instalar dependencias adicionales.

## Herramientas de desarrollo

Instalar las dependencias de desarrollo:

```bash
python -m pip install -r requirements-dev.txt
```

Ejecutar las verificaciones de calidad:

```bash
python -m ruff check app tests
python -m ruff format --check app tests
python -m mypy app tests
```
