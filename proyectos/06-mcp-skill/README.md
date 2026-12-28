# Servidor MCP de Skills en modo de solo lectura

Servidor MCP para consultar skills personalizadas desde tu LLM o agente de IA.

## Requisitos e instalación

Se recomienda Python 3.10 o superior. Desde esta carpeta, instala las dependencias:

```bash
python -m pip install -r requirements.txt
```

## Configuración

Copia `.env.example` a `.env` y ajusta las variables según tu entorno:

```bash
cp .env.example .env
```

Las cuatro variables son obligatorias; el servidor no usa valores por defecto:

| Variable | Ejemplo en `.env.example` | Descripción |
| --- | --- | --- |
| `MCP_SERVER_NAME` | `Skills MCP Server` | Nombre del servidor MCP |
| `HOST` | `localhost` | Dirección donde escucha el servidor |
| `PORT` | `8000` | Puerto HTTP |
| `MCP_SKILLS_DIR` | `./skills` | Directorio que contiene las carpetas de skills |

Cada skill debe estar en una carpeta propia y tener un archivo `SKILL.md`, por
ejemplo `skills/ejemplo-skill/SKILL.md`.

## Organización del código

- `mcp_skills/config/settings.py`: valida la configuración del servidor desde `.env`.
- `mcp_skills/server/mcp_server.py`: configura e inicia el servidor MCP.
- `mcp_skills/services/skills_service.py`: implementa la lectura y listado de skills.
- `mcp_skills/tools/skills_tools.py`: registra las herramientas MCP de consulta.

## Ejecución

```bash
python main.py
```

El endpoint MCP HTTP estará disponible en `http://<HOST>:<PORT>/mcp/`, usando los
valores configurados en `.env`.

## Herramientas disponibles

- `listar_skills`: devuelve los nombres y descripciones de las skills disponibles.
- `leer_skill`: devuelve el contenido completo de una skill.
