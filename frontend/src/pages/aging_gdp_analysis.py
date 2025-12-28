import streamlit as st
import requests
import pandas as pd
from components.charts import ChartComponents

def show_aging_gdp_analysis():
    st.title("高齢化率とGDPの関係分析")
    st.write("地域ごとの高齢化進行が経済生産性へどのように影響しているかを分析します。")
    
    try:
        # APIからデータを取得
        response = requests.get("http://localhost:8000/data", timeout=10)
        
        if response.status_code == 200:
            res_data = response.json()
            df = pd.DataFrame(res_data)
            
            # データの表示
            st.subheader("分析対象データ")
            analysis_df = df[['prefecture', 'aging_rate', 'gdp']].copy()
            analysis_df.columns = ['都道府県', '高齢化率(%)', 'GDP(億円)']
            st.dataframe(analysis_df)
            
            # 散布図の作成
            st.subheader("高齢化率とGDPの相関")
            fig = ChartComponents.create_scatter_plot(
                df=df,
                x_col="aging_rate",
                y_col="gdp",
                x_label="Aging Rate (%)",
                y_label="GDP (100 million yen)",
                title="Aging Rate vs GDP"
            )
            st.pyplot(fig)
            
            # 相関係数の計算と表示
            correlation = df['aging_rate'].corr(df['gdp'])
            st.subheader("分析結果")
            st.write(f"**相関係数**: {correlation:.3f}")
            
            if correlation > 0.3:
                st.write("🔴 **正の相関**: 高齢化率が高い県ほどGDPが高い傾向")
            elif correlation < -0.3:
                st.write("🔵 **負の相関**: 高齢化率が高い県ほどGDPが低い傾向")
            else:
                st.write("⚪ **弱い相関**: 高齢化率とGDPに明確な関係は見られない")
            
            # 上位・下位の表示
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("高齢化率 上位5県")
                top_aging = df.nlargest(5, 'aging_rate')[['prefecture', 'aging_rate', 'gdp']]
                st.dataframe(top_aging)
            
            with col2:
                st.subheader("GDP 上位5県")
                top_gdp = df.nlargest(5, 'gdp')[['prefecture', 'aging_rate', 'gdp']]
                st.dataframe(top_gdp)
            
        else:
            st.error(f"APIサーバーエラー: {response.status_code} - {response.text}")
            
    except Exception as e:
        st.error(f"APIサーバーに接続できません。バックエンドを起動してください。: {e}")