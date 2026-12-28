#!/usr/bin/env python3

from mcp_skills.config.settings import ServerConfig
from mcp_skills.server.mcp_server import SkillsMCPServer


def main() -> None:
    servidor = SkillsMCPServer(ServerConfig.desde_entorno())
    servidor.iniciar()


if __name__ == "__main__":
    main()
