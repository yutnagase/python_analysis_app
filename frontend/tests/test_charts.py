import pytest
import pandas as pd
import numpy as np
from unittest.mock import patch, MagicMock
import sys
import os

# パスを追加してsrcモジュールをインポート可能にする
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from components.charts import ChartComponents

class TestCharts:
    
    def setup_method(self):
        """テスト用データの準備"""
        self.test_data = pd.DataFrame({
            'prefecture': ['東京都', '大阪府', '愛知県'],
            'x_value': [100, 200, 150],
            'y_value': [50, 75, 60]
        })
    
    def test_create_scatter_plot(self):
        """散布図作成テスト"""
        fig = ChartComponents.create_scatter_plot(
            self.test_data, 
            'x_value', 
            'y_value',
            'X Label',
            'Y Label', 
            'Test Scatter Plot'
        )
        
        assert fig is not None
        assert len(fig.axes) == 1