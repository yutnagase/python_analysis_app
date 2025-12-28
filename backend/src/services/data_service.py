import pandas as pd
from typing import Dict, List
from pathlib import Path
from src.config import SSDSE_CSV_PATH

class DataService:
    def __init__(self, csv_path: Path = SSDSE_CSV_PATH):
        self.csv_path = csv_path
        if not self.csv_path.exists():
            raise FileNotFoundError(f"Data file not found: {self.csv_path}")
        
        self.prefecture_map = {
            '全国': 'Japan', '北海道': 'Hokkaido', '青森県': 'Aomori', '岩手県': 'Iwate', '宮城県': 'Miyagi',
            '秋田県': 'Akita', '山形県': 'Yamagata', '福島県': 'Fukushima', '茨城県': 'Ibaraki', '栃木県': 'Tochigi',
            '群馬県': 'Gunma', '埼玉県': 'Saitama', '千葉県': 'Chiba', '東京都': 'Tokyo', '神奈川県': 'Kanagawa',
            '新潟県': 'Niigata', '富山県': 'Toyama', '石川県': 'Ishikawa', '福井県': 'Fukui', '山梨県': 'Yamanashi',
            '長野県': 'Nagano', '岐阜県': 'Gifu', '静岡県': 'Shizuoka', '愛知県': 'Aichi', '三重県': 'Mie',
            '滋賀県': 'Shiga', '京都府': 'Kyoto', '大阪府': 'Osaka', '兵庫県': 'Hyogo', '奈良県': 'Nara',
            '和歌山県': 'Wakayama', '鳥取県': 'Tottori', '島根県': 'Shimane', '岡山県': 'Okayama', '広島県': 'Hiroshima',
            '山口県': 'Yamaguchi', '徳島県': 'Tokushima', '香川県': 'Kagawa', '愛媛県': 'Ehime', '高知県': 'Kochi',
            '福岡県': 'Fukuoka', '佐賀県': 'Saga', '長崎県': 'Nagasaki', '熊本県': 'Kumamoto', '大分県': 'Oita',
            '宮崎県': 'Miyazaki', '鹿児島県': 'Kagoshima', '沖縄県': 'Okinawa'
        }
    
    def load_and_process_data(self) -> Dict:
        try:
            # エンコーディングを自動検出して読み込み
            try:
                df = pd.read_csv(self.csv_path, skiprows=2, encoding='shift_jis')
            except UnicodeDecodeError:
                df = pd.read_csv(self.csv_path, skiprows=2, encoding='utf-8')
            
            # 都道府県名を英語に変換
            df['prefecture_en'] = df['都道府県'].map(self.prefecture_map)
            
            # 全国データを除外
            df = df[df['prefecture_en'] != 'Japan']
            
            # 高齢化率を計算（65歳以上人口 / 総人口 * 100）
            df['aging_rate'] = (df['65歳以上人口'] / df['総人口'] * 100).round(2)
            
            # 社会増減率を計算（（転入者数 - 転出者数）/ 総人口 * 1000）
            df['social_change_rate'] = ((df['転入者数（日本人移動者）'] - df['転出者数（日本人移動者）']) / df['総人口'] * 1000).round(2)
            
            return {
                "prefecture": df['prefecture_en'].tolist(),
                "income_per_capita": df['1人当たり県民所得（平成27年基準）'].tolist(),
                "large_retail_stores": df['大型小売店数'].tolist(),
                "aging_rate": df['aging_rate'].tolist(),
                "gdp": df['県内総生産額（平成27年基準）'].tolist(),
                "birth_rate": df['合計特殊出生率'].tolist(),
                "social_change_rate": df['social_change_rate'].tolist()
            }
        except Exception as e:
            raise RuntimeError(f"Failed to load and process data: {str(e)}")