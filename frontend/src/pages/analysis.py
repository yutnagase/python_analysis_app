import streamlit as st
import requests
import pandas as pd
from components.charts import ChartComponents

def show_analysis_page():
    st.title("一人当たり所得と大型小売店数の相関分析")
    st.write("1人当たり所得と大型小売店数の相関を分析します。")
    
    try:
        # APIからデータを取得
        response = requests.get("http://localhost:8000/data", timeout=10)
        
        if response.status_code == 200:
            res_data = response.json()
            df = pd.DataFrame(res_data)
            
            # データの表示
            st.subheader("分析対象データ")
            analysis_df = df[['prefecture', 'income_per_capita', 'large_retail_stores']].copy()
            analysis_df.columns = ['都道府県', '1人当たり所得(千円)', '大型小売店数']
            st.dataframe(analysis_df)
            
            # 散布図の作成
            st.subheader("1人当たり所得と大型小売店数の相関")
            fig = ChartComponents.create_scatter_plot(
                df=df,
                x_col="income_per_capita",
                y_col="large_retail_stores",
                x_label="Per Capita Income (1,000 yen)",
                y_label="Number of Large Retail Stores",
                title="Income vs Large Retail Stores"
            )
            st.pyplot(fig)
            
            # 相関係数の計算と表示
            correlation = df['income_per_capita'].corr(df['large_retail_stores'])
            st.subheader("分析結果")
            st.write(f"**相関係数**: {correlation:.3f}")
            
            if correlation > 0.3:
                st.write("🔴 **正の相関**: 1人当たり所得が高い県ほど大型小売店数が多い傾向")
            elif correlation < -0.3:
                st.write("🔵 **負の相関**: 1人当たり所得が高い県ほど大型小売店数が少ない傾向")
            else:
                st.write("⚪ **弱い相関**: 1人当たり所得と大型小売店数に明確な関係は見られない")
            
            # 上位・下位の表示
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("1人当たり所得 上位5県")
                top_income = df.nlargest(5, 'income_per_capita')[['prefecture', 'income_per_capita', 'large_retail_stores']]
                st.dataframe(top_income)
            
            with col2:
                st.subheader("大型小売店数 上位5県")
                top_stores = df.nlargest(5, 'large_retail_stores')[['prefecture', 'income_per_capita', 'large_retail_stores']]
                st.dataframe(top_stores)
            
        else:
            st.error(f"APIサーバーエラー: {response.status_code} - {response.text}")
            
    except Exception as e:
        st.error(f"APIサーバーに接続できません。バックエンドを起動してください。: {e}")