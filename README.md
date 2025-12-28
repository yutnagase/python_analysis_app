# SSDSE 地方自治体分析アプリ

地方自治体の人口動態・経済指標の多角的分析を行う Web アプリケーションです。

## 機能

### **基本分析**: 一人当たり所得と大型小売店数の相関分析

![基本分析](docs/images/basic_analysis.png)

### **高齢化・GDP 分析**: 高齢化率と 1 人当たり GDP の関係分析

![高齢化・GDP分析](docs/images/aging_gdp_analysis.png)

### **人口移動分析**: 出生率と社会増減率の相関（東京含む版）

![人口移動分析（東京含む）](docs/images/birth_migration_with_tokyo.png)

### **人口移動分析**: 出生率と社会増減率の相関（東京除外版）

![人口移動分析（東京除外）](docs/images/birth_migration_without_tokyo.png)

### **出生率分析**: 出生率の重回帰分析（社会増減率・所得要因）

![出生率重回帰分析](docs/images/birth_rate_regression.png)

### **労働環境分析**: 出生率の重回帰分析（労働環境要因）

![労働環境回帰分析](docs/images/labor_environment_regression.png)

## 技術スタック

- **Backend**: FastAPI
- **Frontend**: Streamlit
- **Data Analysis**: pandas, scikit-learn, matplotlib, plotly, seaborn

## プロジェクト構成

```
python_analysis_app/
├── backend/
│   ├── src/
│   │   ├── api/
│   │   │   └── main.py                    # FastAPI エンドポイント
│   │   ├── services/
│   │   │   └── data_service.py            # データ処理ロジック
│   │   └── models/
│   │       └── schemas.py                 # データモデル定義
│   ├── tests/
│   │   ├── test_api.py                    # API テスト
│   │   └── test_data_service.py           # データサービステスト
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── analysis.py                # 基本分析ページ
│   │   │   ├── birth_rate_multiple_regression.py  # 出生率重回帰分析
│   │   │   ├── labor_environment_regression.py    # 労働環境回帰分析
│   │   │   ├── aging_gdp_analysis.py      # 高齢化・GDP分析
│   │   │   ├── birth_migration_analysis.py        # 出生率・人口移動分析
│   │   │   └── birth_migration_no_tokyo.py  # 東京除外版
│   │   ├── components/
│   │   │   └── charts.py                  # グラフコンポーネント
│   │   └── app.py                        # メインアプリ
│   ├── tests/
│   │   ├── test_charts.py                 # チャートコンポーネントテスト
│   │   └── test_pages.py                  # ページテスト
│   └── requirements.txt
├── data/
│   ├── SSDSE-E-2025.csv                  # 統計データ
│   └── FEH_00200502.csv                  # 人口動態データ
├── docs/
│   └── images/                           # README用画像
└── README.md
```

## 商用利用について

**重要**: 商用利用時は各データ提供元の利用規約を確認してください。

- **SSDSE-E-2025.csv**: 統計数理研究所の教育用データセット（教育・研究目的での利用許可）
- **FEH_00200502.csv**: 政府統計データ（適切な出典明記により利用可能）

## データソース

### SSDSE-E-2025.csv

- **データ名**: 教育用標準データセット SSDSE-E-2025
- **提供元**: 統計数理研究所
- **URL**: https://www.ism.ac.jp/editsec/toukei/
- **内容**: 都道府県別の社会・経済統計データ（人口、所得、産業等）
- **ライセンス**: 教育・研究目的での利用可能

### FEH_00200502.csv

- **データ名**: 人口動態統計
- **提供元**: 厚生労働省 e-Stat（政府統計の総合窓口）
- **URL**: https://www.e-stat.go.jp/
- **内容**: 社会・人口統計体系 都道府県データ 社会生活統計指標(調査年: 2022 年)
- **ライセンス**: 政府統計データ（CC BY 4.0 相当）

### 著作権・利用条件

- 統計数理研究所のデータは教育・研究目的での利用
- 政府統計データは適切な出典明記により利用可能
- 商用利用時は各データ提供元の利用規約を確認してください

## セットアップ

### 1. リポジトリのクローン

```bash
git clone <repository-url>
cd python_analysis_app
```

### 2. バックエンドのセットアップ

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate  # Windows
pip install --upgrade pip
pip install -r requirements.txt
```

### 3. フロントエンドのセットアップ

```bash
cd ../frontend
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

## 使用方法

### 1. バックエンド API サーバーの起動

```bash
cd backend
source .venv/bin/activate
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
```

### 2. フロントエンドアプリの起動（別ターミナル）

```bash
cd frontend
source .venv/bin/activate
streamlit run src/app.py
```

### 3. ブラウザでアクセス

- Streamlit アプリ: http://localhost:8501
- FastAPI: http://localhost:8000
- API ドキュメント: http://localhost:8000/docs

## テスト実行

### バックエンドテスト

```bash
cd backend
source .venv/bin/activate
pytest tests/ -v
```

### フロントエンドテスト

```bash
cd frontend
source .venv/bin/activate
pytest tests/ -v
```

## セキュリティチェック

### 脆弱性スキャン

**safety**: 依存ライブラリの既知の脆弱性をチェック
**bandit**: Python コードのセキュリティ問題（SQL インジェクション、ハードコードされた認証情報等）を検出

```bash
# バックエンド
cd backend
safety check
bandit -r src/

# フロントエンド
cd frontend
safety check
bandit -r src/
```

## 改善点

- **責任分離**: API とフロントエンドを分離
- **モジュール化**: 各機能をコンポーネント化
- **保守性**: テストしやすい構造
- **スケーラビリティ**: 独立したデプロイが可能
