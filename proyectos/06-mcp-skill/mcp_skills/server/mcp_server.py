from fastmcp import FastMCP

from mcp_skills.config.settings import ServerConfig
from mcp_skills.services.skills_service import SkillsService
from mcp_skills.tools.skills_tools import registrar_herramientas_skills


class SkillsMCPServer:
    def __init__(self, config: ServerConfig) -> None:
        self.config = config
        self.mcp = FastMCP(
            name=config.nombre,
            instructions="Consulta skills locales en modo de solo lectura.",
        )
        servicio_skills = SkillsService(config.origen_skills)
        registrar_herramientas_skills(self.mcp, servicio_skills)

    def iniciar(self) -> None:
        self.mcp.run(
            transport="http",
            host=self.config.host,
            port=self.config.puerto,
        )
