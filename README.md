# Chat de terminal con Gemini

Aplicación de consola en Python que mantiene una conversación con Gemini.
Cada respuesta API tiene un identificador de interacción; ese identificador se
envía en el siguiente mensaje mediante `previous_interaction_id`, de manera que
Gemini conserve el contexto de iteraciones anteriores.

## Requisitos

- Windows 10/11
- Python 3.10 o superior
- Una clave de API de Gemini

## Levantar el proyecto por primera vez

### 1. Clonar el repositorio

```powershell
git clone <URL-DEL-REPOSITORIO>
cd chat-terminal-gemini
```

### 2. Crear el entorno virtual

Crear `.venv` dentro del proyecto evita instalaciones globales:

```powershell
py -m venv .venv
```

### 3. Activar el entorno virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

Si PowerShell bloquea la ejecución del script, permite solamente la sesión:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

La terminal debe mostrar el prefijo `(.venv)`.

### 4. Instalar las dependencias dentro de `.venv`

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Crear la configuración local

```powershell
Copy-Item .env.example .env
```

Abrir `.env` y sustituir el valor de ejemplo:

```dotenv
GEMINI_API_KEY=tu-api-key-real
GEMINI_MODEL=gemini-3.5-flash-lite
```

El archivo `.env` está excluido por `.gitignore` y no debe subirse al repositorio.

### 6. Ejecutar

```powershell
python main.py
```

## Levantar una instalación existente

```powershell
cd chat-terminal-gemini
.\.venv\Scripts\Activate.ps1
python main.py
```

Si `.venv` no existe, créalo e instala las dependencias:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Uso

Escribe un mensaje y presiona Enter:

```text
Tú: Explícame qué es una API
Gemini: Una API es...
```

Comandos:

- `/reset`: reinicia la conversación y elimina el contexto anterior.
- `/exit`: termina la aplicación.
- `/quit`: termina la aplicación.
- `Ctrl+C` o `Ctrl+Z` seguido de Enter: termina la aplicación.

## Cómo funciona la memoria

La primera iteración no incluye una interacción previa:

```python
interaction = client.interactions.create(
    model=model,
    input=user_input,
)
```

Las iteraciones siguientes hacen referencia a la respuesta anterior:

```python
interaction = client.interactions.create(
    model=model,
    input=user_input,
    previous_interaction_id=previous_interaction_id,
)
```

El identificador se conserva solamente en memoria mientras el programa está
ejecutándose. `/reset` inicia una conversación nueva.

## Seguridad

- No incluyas la clave real en `main.py`, commits, issues o mensajes.
- Conserva `.env` solamente en tu equipo.
- Nunca confirmes `.env.example` con una clave real.
- Confirma antes del primer commit:

```powershell
git status
git check-ignore -v .env
```

El segundo comando debe indicar que `.gitignore` excluye `.env`.

## Desactivar el entorno virtual

```powershell
deactivate
```
