import streamlit as st
import requests
import pandas as pd
from components.charts import ChartComponents

def show_birth_migration_analysis_excluding_tokyo():
    st.title("出生率と社会増減率の関連性分析（東京除外）")
    st.write("合計特殊出生率と社会増減率（人口千人当たり）の関係を分析します。（東京都を除外）")
    
    try:
        # APIからデータを取得
        response = requests.get("http://localhost:8000/data", timeout=10)
        
        if response.status_code == 200:
            res_data = response.json()
            df = pd.DataFrame(res_data)
            
            # 東京を除外
            df_filtered = df[df['prefecture'] != 'Tokyo'].copy()
            
            # データの表示
            st.subheader("分析対象データ（東京除外）")
            analysis_df = df_filtered[['prefecture', 'birth_rate', 'social_change_rate']].copy()
            analysis_df.columns = ['都道府県', '合計特殊出生率', '社会増減率(‰)']
            st.dataframe(analysis_df)
            
            # 散布図の作成
            st.subheader("出生率と社会増減率の相関（東京除外）")
            fig = ChartComponents.create_scatter_plot(
                df=df_filtered,
                x_col="birth_rate",
                y_col="social_change_rate",
                x_label="Birth Rate",
                y_label="Social Change Rate (per 1000)",
                title="Birth Rate vs Social Change Rate (Excluding Tokyo)"
            )
            st.pyplot(fig)
            
            # 相関係数の計算と表示
            correlation = df_filtered['birth_rate'].corr(df_filtered['social_change_rate'])
            st.subheader("分析結果")
            st.write(f"**相関係数**: {correlation:.3f}")
            
            if correlation > 0.3:
                st.write("🔴 **正の相関**: 出生率が高い県ほど社会増加の傾向")
            elif correlation < -0.3:
                st.write("🔵 **負の相関**: 出生率が高い県ほど社会減少の傾向")
            else:
                st.write("⚪ **弱い相関**: 出生率と社会増減率に明確な関係は見られない")
            
            # 上位・下位の表示
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("出生率 上位5県")
                top_birth = df_filtered.nlargest(5, 'birth_rate')[['prefecture', 'birth_rate', 'social_change_rate']]
                st.dataframe(top_birth)
            
            with col2:
                st.subheader("社会増加 上位5県")
                top_migration = df_filtered.nlargest(5, 'social_change_rate')[['prefecture', 'birth_rate', 'social_change_rate']]
                st.dataframe(top_migration)
            
        else:
            st.error(f"APIサーバーエラー: {response.status_code} - {response.text}")
            
    except Exception as e:
        st.error(f"APIサーバーに接続できません。バックエンドを起動してください。: {e}")