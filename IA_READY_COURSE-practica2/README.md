# HR Copilot API

## Descripción

API REST para el Copiloto de Recursos Humanos, un asistente inteligente diseñado para responder preguntas relacionadas con políticas de RRHH, vacaciones, nóminas y otros temas laborales.

Este proyecto constituye la base del servicio web que alojará el copiloto. En esta fase inicial, la API funciona con respuestas predefinidas (sin IA integrada aún), preparada para conectar un LLM (Large Language Model) en futuras iteraciones.

### Características actuales

- ✅ API REST con FastAPI
- ✅ Endpoint `/ask` para recibir preguntas en formato JSON
- ✅ Validación de estructura de datos con Pydantic
- ✅ Autenticación mediante API Keys (header `X-API-Key`)
- ✅ Gestión de credenciales con `.env (o .env.example)` (python-dotenv)
- ✅ Persistencia de historial de preguntas en SQLite
- ✅ Control de concurrencia con semáforos (máximo 3 requests simultáneos cada 10 segundos)
- ✅ Tracking de tokens y tiempo de ejecución
- ✅ Endpoint `/questions` para consultar historial

## Requisitos previos

- Python 3.10 o superior
- Poetry (gestor de dependencias)

### Instalar Poetry

```bash
curl -sSL https://install.python-poetry.org | python3 -
```

## Instalación

1. **Clonar el repositorio** (si aplica):
   ```bash
   git clone https://github.com/JLLloretDiverger/IA_READY_COURSE
   cd IA_ready_course
   ```

2. **Instalar dependencias con Poetry**:
   ```bash
   poetry install
   ```

3. **Configurar las API Keys**:
   
   Copia el archivo de ejemplo:
   ```bash
   cp .env.example .env
   ```
   
   Edita el archivo `.env` y configura tus API keys:
   ```bash
   API_KEYS=tu-api-key-aqui
   ```

## Ejecución

### Levantar el servidor

```bash
poetry run uvicorn ia_ready_course.app:app --reload --host 0.0.0.0 --port 8000
```

El servidor estará disponible en: [http://localhost:8000](http://localhost:8000)

### Documentación interactiva

FastAPI genera documentación automática:
- Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
- ReDoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## Uso de la API

### Endpoint: POST /ask

Envía una pregunta al copiloto de RRHH.

**Request:**
```bash
curl -X POST http://localhost:8000/ask \
  -H "X-API-Key: test-key-123" \
  -H "Content-Type: application/json" \
  -d '{"question": "¿Cuántos días de vacaciones tengo?"}'
```

**Response:**
```json
{
  "response": "Soy el Copiloto de RRHH, pronto podré ayudarte.",
  "tokens_used": "Se han utilizado: 1 tokens. Cuando se alcance el límite de 10 tokens, no se podrá hacer más preguntas.",
  "execution_time_ms": 3005.23
}
```

### Endpoint: GET /questions

Consulta el historial de preguntas realizadas con tu API key.

**Request:**
```bash
curl -X GET http://localhost:8000/questions \
  -H "X-API-Key: test-key-123"
```

## Estructura del proyecto

```
IA_ready_course/
├── src/
│   └── ia_ready_course/
│       ├── __init__.py
│       ├── app.py              # Aplicación principal FastAPI
│       ├── auth.py             # Autenticación con API Keys
│       ├── database/
│       │   └── sqlalchemy.py   # Configuración SQLAlchemy
│       └── models/
│           └── question.py     # Modelos de datos
├── tests/
│   └── __init__.py
├── .env                        # Configuración (no versionado)
├── .env.example                # Plantilla de configuración
├── pyproject.toml              # Dependencias del proyecto
├── questions.db                # Base de datos SQLite
└── README.md
```

## Testing de concurrencia

Para probar el límite de 3 requests simultáneos:

### Opción 1: Curl en bash
```bash
for i in {1..6}; do
  curl -X POST http://localhost:8000/ask \
    -H "X-API-Key: test-key-123" \
    -H "Content-Type: application/json" \
    -d "{\"question\": \"Pregunta $i\"}" &
done
wait
```

## Consultar base de datos

Ver el historial de preguntas almacenadas:

```bash
sqlite3 questions.db -column -header "SELECT * FROM questions;"
```

## Configuración avanzada

### Cambiar límite de concurrencia

Edita [app.py](src/ia_ready_course/app.py):
```python
MAX_CONCURRENT_REQUESTS = 5  # Cambiar de 3 a 5
```

### Activar/Desactivar simulación de LLM lento

En [app.py](src/ia_ready_course/app.py), línea ~52:
```python
# Comentar para desactivar
await asyncio.sleep(3)  # Simula 3 segundos de procesamiento
```