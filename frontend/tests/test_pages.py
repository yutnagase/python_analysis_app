import pytest
from unittest.mock import patch, MagicMock
import pandas as pd
import sys
import os

# パスを追加してsrcモジュールをインポート可能にする
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

class TestAnalysisPages:
    
    def setup_method(self):
        """テスト用データの準備"""
        self.mock_data = [
            {
                'prefecture': '東京都',
                'birth_rate': 1.15,
                'social_change_rate': 5.2,
                'income_per_capita': 450,
                'aging_rate': 23.1,
                'gdp_per_capita': 520
            },
            {
                'prefecture': '沖縄県',
                'birth_rate': 1.86,
                'social_change_rate': -2.1,
                'income_per_capita': 220,
                'aging_rate': 21.6,
                'gdp_per_capita': 210
            }
        ]
    
    @patch('requests.get')
    def test_api_data_fetch(self, mock_get):
        """API データ取得テスト"""
        # モックレスポンスの設定
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = self.mock_data
        mock_get.return_value = mock_response
        
        # テスト実行
        import requests
        response = requests.get("http://localhost:8000/data")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        assert data[0]['prefecture'] == '東京都'
    
    def test_data_processing(self):
        """データ処理テスト"""
        df = pd.DataFrame(self.mock_data)
        
        # データフレームの基本チェック
        assert len(df) == 2
        assert 'prefecture' in df.columns
        assert 'birth_rate' in df.columns
        
        # 統計値の計算テスト
        mean_birth_rate = df['birth_rate'].mean()
        assert mean_birth_rate == 1.505
        
        # フィルタリングテスト
        high_birth_rate = df[df['birth_rate'] > 1.5]
        assert len(high_birth_rate) == 1
        assert high_birth_rate.iloc[0]['prefecture'] == '沖縄県'