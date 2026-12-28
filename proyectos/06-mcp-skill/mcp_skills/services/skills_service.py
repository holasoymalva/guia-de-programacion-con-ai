import re
from pathlib import Path


class SkillsService:
    def __init__(self, origen_skills: str) -> None:
        self.skills_dir = Path(origen_skills).expanduser().resolve()
        if not self.skills_dir.is_dir():
            raise FileNotFoundError(
                f"No existe el directorio de skills: {self.skills_dir}"
            )

    def listar_skills(self) -> list[dict[str, str]]:
        """Lista las skills disponibles y sus descripciones."""
        skills: list[dict[str, str]] = []

        for carpeta in sorted(self.skills_dir.iterdir(), key=lambda item: item.name):
            if not carpeta.is_dir():
                continue

            archivo = (carpeta / "SKILL.md").resolve()
            try:
                archivo.relative_to(self.skills_dir)
            except ValueError:
                continue
            if not archivo.is_file():
                continue

            contenido = archivo.read_text(encoding="utf-8")
            descripcion = self._extraer_descripcion(contenido)
            skills.append(
                {
                    "nombre": carpeta.name,
                    "descripcion": descripcion,
                }
            )

        return skills

    @staticmethod
    def _extraer_descripcion(contenido: str) -> str:
        lineas = contenido.splitlines()
        if lineas and lineas[0].strip() == "---":
            fin_metadatos = next(
                (
                    indice
                    for indice, linea in enumerate(lineas[1:], start=1)
                    if linea.strip() == "---"
                ),
                len(lineas),
            )
            for linea in lineas[1:fin_metadatos]:
                clave, separador, valor = linea.partition(":")
                if separador and clave.strip() == "description":
                    return valor.strip().strip("\"'")
            lineas = lineas[fin_metadatos + 1 :]

        return next(
            (
                linea.strip()
                for linea in lineas
                if linea.strip() and not linea.startswith("#")
            ),
            "",
        )

    def leer_skill(self, nombre: str) -> dict[str, str]:
        """Lee el contenido completo de una skill por su nombre."""
        nombre = nombre.strip().lower()
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", nombre):
            raise ValueError(
                "El nombre debe contener solo letras minúsculas, números y guiones."
            )

        archivo = (self.skills_dir / nombre / "SKILL.md").resolve()
        try:
            archivo.relative_to(self.skills_dir)
        except ValueError as error:
            raise ValueError(
                "La ruta de la skill debe estar dentro del directorio configurado."
            ) from error

        if not archivo.is_file():
            raise ValueError(f"No existe la skill '{nombre}'.")

        return {
            "nombre": nombre,
            "contenido": archivo.read_text(encoding="utf-8"),
        }
