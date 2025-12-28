import pytest
import pandas as pd

from src.services.data_service import DataService

class TestDataService:
    
    def test_load_and_process_data(self):
        """データ読み込みテスト"""
        service = DataService()
        data = service.load_and_process_data()
        
        assert isinstance(data, dict)
        assert "prefecture" in data
        assert "birth_rate" in data
        assert len(data["prefecture"]) > 0
    
    def test_data_types(self):
        """データ型テスト"""
        service = DataService()
        data = service.load_and_process_data()
        
        assert isinstance(data["prefecture"], list)
        assert isinstance(data["birth_rate"], list)
        assert isinstance(data["income_per_capita"], list)
    
    def test_data_completeness(self):
        """データ完全性テスト"""
        service = DataService()
        data = service.load_and_process_data()
        
        # 47都道府県のデータが存在することを確認
        assert len(data["prefecture"]) == 47
        
        # 欠損値がないことを確認
        for key, values in data.items():
            assert len(values) == 47
            for value in values:
                assert value is not None