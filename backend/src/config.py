import os
from pathlib import Path

# プロジェクトルートディレクトリ
PROJECT_ROOT = Path(__file__).parent.parent.parent

# データファイルパス
DATA_DIR = PROJECT_ROOT / "data"
SSDSE_CSV_PATH = DATA_DIR / "SSDSE-E-2025.csv"
FEH_CSV_PATH = DATA_DIR / "FEH_00200502.csv"

# API設定
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8000"))

# ログレベル
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")