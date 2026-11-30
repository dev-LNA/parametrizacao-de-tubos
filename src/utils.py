import os
import sys
from pathlib import Path

# =============================================================================
# --- Define Caminhos de Arquivo ---
# Obtém o caminho absoluto do diretório onde este script está localizado

# Define os caminhos completos para seus arquivos de imagem
LOGO_PATH = Path.cwd() / "src" / "imagens" / "logo.png"
# =============================================================================

LINK_URL = "https://www.linkedin.com/in/eron-pontes-795b32311/"

ARQUIVO_CSV = Path("src/csv/materiais.csv")


def obter_caminho_recurso() -> Path:
    """Retorna o caminho absoluto para o recurso, tanto em desenvolvimento quanto no .exe"""
    try:
        base_path = sys._MEIPASS  # type: ignore
    except AttributeError:
        base_path = os.path.abspath(".")

    return Path(base_path)
