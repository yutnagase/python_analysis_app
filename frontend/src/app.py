import streamlit as st
import matplotlib.pyplot as plt
from pages.analysis import show_analysis_page
from pages.aging_gdp_analysis import show_aging_gdp_analysis
from pages.birth_migration_analysis import show_birth_migration_analysis
from pages.birth_migration_analysis_excluding_tokyo import show_birth_migration_analysis_excluding_tokyo
from pages.birth_rate_multiple_regression import show_birth_rate_multiple_regression
from pages.labor_environment_regression import show_labor_environment_regression

# フォント設定
plt.rcParams['font.family'] = 'sans-serif'

def main():
    st.set_page_config(
        page_title="SSDSE Analysis App",
        page_icon=":bar_chart:",
        layout="wide",
        menu_items={
            'Get Help': None,
            'Report a bug': None,
            'About': None
        }
    )
    
    # サイドバーでページ選択
    st.sidebar.title("分析メニュー")
    page = st.sidebar.selectbox(
        "分析を選択してください",
        ["1人当たり所得と大型小売店数の相関", "高齢化率とGDPの関係", "出生率と社会増減率の関連性", "出生率と社会増減率の関連性（東京除外）", "出生率の重回帰分析（社会増減・所得要因）", "出生率の重回帰分析（労働環境要因）"]
    )
    
    if page == "1人当たり所得と大型小売店数の相関":
        show_analysis_page()
    elif page == "高齢化率とGDPの関係":
        show_aging_gdp_analysis()
    elif page == "出生率と社会増減率の関連性":
        show_birth_migration_analysis()
    elif page == "出生率と社会増減率の関連性（東京除外）":
        show_birth_migration_analysis_excluding_tokyo()
    elif page == "出生率の重回帰分析（社会増減・所得要因）":
        show_birth_rate_multiple_regression()
    elif page == "出生率の重回帰分析（労働環境要因）":
        show_labor_environment_regression()

if __name__ == "__main__":
    main()