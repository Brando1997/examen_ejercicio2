# Propuesta para Validación de Registro de Usuarios

A continuación se detalla la propuesta para validar nuevos usuarios que se registran con nombre, correo electrónico y edad, utilizando FastAPI y Pydantic.

## 1. Modelo Pydantic con Validaciones

Se ha definido un modelo `User` utilizando Pydantic para asegurar la integridad y corrección de los datos de entrada.

```python
from pydantic import BaseModel, EmailStr, Field

class User(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, description="Nombre del usuario")
    email: EmailStr = Field(..., description="Correo electrónico del usuario")
    age: int = Field(..., gt=0, le=120, description="Edad del usuario")
```

### Detalles de las Validaciones:

*   **`name`**:
    *   Es un campo de tipo `string` y es obligatorio.
    *   Debe tener una longitud mínima de 2 caracteres y máxima de 50.
*   **`email`**:
    *   Utiliza el tipo `EmailStr` de Pydantic, que valida automáticamente que el formato del correo electrónico sea válido (ej. `nombre@dominio.com`).
    *   Es un campo obligatorio.
*   **`age`**:
    *   Es un campo de tipo `integer` y es obligatorio.
    *   Debe ser un número mayor que 0 (`gt=0`) y menor o igual a 120 (`le=120`), estableciendo un rango de edad razonable.

## 2. Endpoint Adecuado

Se ha creado un endpoint `POST /register/` que recibe un objeto JSON con la estructura del modelo `User`. FastAPI utiliza este modelo para validar automáticamente los datos de la solicitud.

```python
from fastapi import FastAPI

app = FastAPI()

@app.post("/register/")
async def register_user(user: User):
    """
    Registra un nuevo usuario si los datos son válidos.
    """
    return {"message": f"Usuario {user.name} registrado exitosamente."}
```

Si la validación es exitosa, el endpoint devuelve un mensaje de confirmación. Si falla, FastAPI devolverá automáticamente una respuesta de error HTTP `422 Unprocessable Entity` con detalles sobre los campos incorrectos.

## 3. Tipos de Errores que se Esperaría Capturar

Gracias a las validaciones definidas en el modelo Pydantic, el sistema capturará automáticamente los siguientes tipos de errores antes de que el código del endpoint sea ejecutado:

### Errores relacionados con el `name`:
*   **Campo ausente**: Si el campo `name` no se incluye en la solicitud.
*   **Tipo de dato incorrecto**: Si se envía un valor que no es una cadena de texto (ej. `123`, `null`).
*   **Longitud inválida**:
    *   Si el nombre tiene menos de 2 caracteres (ej. `"A"`).
    *   Si el nombre tiene más de 50 caracteres.

### Errores relacionados con el `email`:
*   **Campo ausente**: Si el campo `email` no se incluye.
*   **Tipo de dato incorrecto**: Si se envía un valor que no es una cadena de texto.
*   **Formato inválido**: Si el correo no cumple con el formato estándar (ej. `"usuario"`, `"usuario@dominio"`, `"usuario.com"`).

### Errores relacionados con la `age`:
*   **Campo ausente**: Si el campo `age` no se incluye.
*   **Tipo de dato incorrecto**: Si se envía un valor que no es un número entero (ej. `"veinte"`, `25.5`).
*   **Valor fuera de rango**:
    *   Si la edad es 0 o un número negativo (ej. `0`, `-5`).
    *   Si la edad es mayor a 120 (ej. `121`).

### Ejemplo de Respuesta de Error de FastAPI

Si un usuario intenta registrarse con datos inválidos, como una edad de `-5`, la respuesta de la API sería similar a esta:

```json
{
    "detail": [
        {
            "loc": [
                "body",
                "age"
            ],
            "msg": "ensure this value is greater than 0",
            "type": "value_error.number.not_gt"
        }
    ]
}
