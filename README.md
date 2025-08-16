# API de Registro de Usuarios con FastAPI

Este proyecto es una API simple construida con FastAPI que expone un endpoint para registrar nuevos usuarios. Incluye validación de datos para el nombre, correo electrónico y edad del usuario utilizando Pydantic.

## Características

-   **Validación de Datos**: Asegura que los datos de entrada cumplan con reglas específicas (longitud de nombre, formato de email, rango de edad).
-   **Documentación Automática**: FastAPI genera automáticamente una documentación interactiva de la API (usando Swagger UI).
-   **Servidor de Desarrollo Asíncrono**: Utiliza Uvicorn para un alto rendimiento.

## Requisitos

-   Python 3.7+

## Instalación

1.  **Clonar el repositorio (o descargar los archivos)**

2.  **Crear un entorno virtual (recomendado)**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # En Windows: venv\Scripts\activate
    ```

3.  **Instalar las dependencias**:
    El proyecto requiere `fastapi`, `uvicorn` y `pydantic` con soporte para validación de email. Puedes instalar todo con el siguiente comando:
    ```bash
    pip install "fastapi[all]" "pydantic[email]"
    ```

## Cómo Ejecutar la Aplicación

Una vez instaladas las dependencias, puedes iniciar el servidor de desarrollo con Uvicorn:

```bash
uvicorn main:app --reload
```

El servidor estará disponible en `http://127.0.0.1:8000`. La opción `--reload` hace que el servidor se reinicie automáticamente después de cada cambio en el código.

## Cómo Usar la API

Puedes interactuar con la API de dos maneras:

### 1. Usando la Documentación Interactiva

Abre tu navegador y ve a `http://127.0.0.1:8000/docs`. Encontrarás una interfaz de Swagger UI donde puedes probar el endpoint `/register/` directamente desde el navegador.

### 2. Usando cURL (o una herramienta similar)

Puedes enviar una solicitud `POST` al endpoint `/register/` desde tu terminal.

**Ejemplo de solicitud válida:**
```bash
curl -X POST "http://127.0.0.1:8000/register/" \
-H "Content-Type: application/json" \
-d '{"name": "John Doe", "email": "john.doe@example.com", "age": 28}'
```

**Ejemplo de solicitud inválida (edad fuera de rango):**
```bash
curl -X POST "http://127.0.0.1:8000/register/" \
-H "Content-Type: application/json" \
-d '{"name": "Jane Doe", "email": "jane.doe@example.com", "age": 200}'
```

El servidor responderá con un error de validación `422 Unprocessable Entity`.
