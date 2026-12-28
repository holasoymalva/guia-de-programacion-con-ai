from fastmcp import FastMCP

from mcp_skills.services.skills_service import SkillsService


def registrar_herramientas_skills(
    mcp: FastMCP,
    servicio: SkillsService,
) -> None:
    mcp.tool()(servicio.listar_skills)
    mcp.tool()(servicio.leer_skill)
