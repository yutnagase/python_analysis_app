from fastapi import FastAPI, HTTPException
from src.services.data_service import DataService
from src.models.schemas import AnalysisResponse
import logging

# ログ設定
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="SSDSE Analysis API", version="1.0.0")

try:
    data_service = DataService()
except Exception as e:
    logger.error(f"Failed to initialize DataService: {e}")
    data_service = None

@app.get("/data", response_model=dict)
def get_analysis_data():
    """都道府県別の分析データを取得"""
    if data_service is None:
        raise HTTPException(status_code=500, detail="Data service not available")
    
    try:
        return data_service.load_and_process_data()
    except Exception as e:
        logger.error(f"Error loading data: {e}")
        raise HTTPException(status_code=500, detail="Failed to load data")

@app.get("/health")
def health_check():
    """ヘルスチェック"""
    return {"status": "healthy", "data_service": data_service is not None}