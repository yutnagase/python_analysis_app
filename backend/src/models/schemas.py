from pydantic import BaseModel
from typing import List

class PrefectureData(BaseModel):
    prefecture: str
    income_per_capita: float
    large_retail_stores: int
    aging_rate: float
    gdp: float
    birth_rate: float
    social_change_rate: float

class AnalysisResponse(BaseModel):
    data: List[PrefectureData]