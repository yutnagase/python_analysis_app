import streamlit as st
import requests
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go

def show_birth_rate_multiple_regression():
    st.title("出生率の重回帰分析（社会増減率・所得要因）")
    st.write("出生率を目的変数として、社会増減率と1人当たり所得による重回帰分析を行います。")
    st.write("**分析目的**: なぜ転入が多い地域で出生率が下がるのか、所得要因を含めて探る")
    
    try:
        # APIからデータを取得
        response = requests.get("http://localhost:8000/data", timeout=10)
        
        if response.status_code == 200:
            res_data = response.json()
            df = pd.DataFrame(res_data)
            
            # 重回帰分析: 出生率 = f(社会増減率, 1人当たり所得)
            X = df[['social_change_rate', 'income_per_capita']]
            y = df['birth_rate']
            
            model = LinearRegression()
            model.fit(X, y)
            y_pred = model.predict(X)
            r2 = r2_score(y, y_pred)
            
            # 結果表示
            st.subheader("重回帰分析結果")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write(f"**決定係数 (R²)**: {r2:.3f}")
                st.write(f"**調整済み決定係数**: {1 - (1 - r2) * (len(y) - 1) / (len(y) - 2 - 1):.3f}")
                
                # 回帰係数と解釈
                st.subheader("回帰係数")
                coef_df = pd.DataFrame({
                    '変数': ['社会増減率', '1人当たり所得'],
                    '係数': model.coef_,
                    '標準化係数': model.coef_ * np.std(X, axis=0) / np.std(y)
                })
                st.dataframe(coef_df)
                
                st.write("**回帰式**:")
                st.write(f"出生率 = {model.intercept_:.3f} + {model.coef_[0]:.6f} × 社会増減率 + {model.coef_[1]:.6f} × 1人当たり所得")
                
            with col2:
                # 実測値vs予測値
                fig, ax = plt.subplots(figsize=(8, 6))
                ax.scatter(y, y_pred, alpha=0.7)
                ax.plot([y.min(), y.max()], [y.min(), y.max()], 'r--', lw=2)
                ax.set_xlabel('Actual (Birth Rate)')
                ax.set_ylabel('Predicted (Birth Rate)')
                ax.set_title('Actual vs Predicted')
                st.pyplot(fig)
            
            # 3Dインタラクティブ散布図
            st.subheader("3次元インタラクティブ散布図")
            
            fig_3d = go.Figure(data=[go.Scatter3d(
                x=df['social_change_rate'],
                y=df['income_per_capita'],
                z=df['birth_rate'],
                mode='markers+text',
                marker=dict(
                    size=6,
                    color=df['birth_rate'],
                    colorscale='Viridis',
                    showscale=True,
                    colorbar=dict(title="Birth Rate")
                ),
                text=df['prefecture'],
                textposition="top center",
                textfont=dict(size=10, color='black'),
                hovertemplate='<b>%{text}</b><br>' +
                             'Social Change Rate: %{x:.2f}‰<br>' +
                             'Income per Capita: %{y} thousand yen<br>' +
                             'Birth Rate: %{z}<br>' +
                             '<extra></extra>'
            )])
            
            fig_3d.update_layout(
                title='Interactive 3D: Social Change Rate, Income, Birth Rate',
                scene=dict(
                    xaxis_title='Social Change Rate (‰)',
                    yaxis_title='Income per Capita (thousand yen)',
                    zaxis_title='Birth Rate'
                ),
                width=1000,
                height=800
            )
            
            st.plotly_chart(fig_3d, use_container_width=True)
            
            # 分析結果の解釈
            st.subheader("分析結果の解釈")
            
            social_coef = model.coef_[0]
            income_coef = model.coef_[1]
            
            if social_coef < 0:
                st.write("🔵 **社会増減率の影響**: 転入超過地域ほど出生率が低い傾向")
            else:
                st.write("🔴 **社会増減率の影響**: 転入超過地域ほど出生率が高い傾向")
                
            if income_coef < 0:
                st.write("🔵 **所得の影響**: 高所得地域ほど出生率が低い傾向")
            else:
                st.write("🔴 **所得の影響**: 高所得地域ほど出生率が高い傾向")
            
            # 特徴的な都道府県
            st.subheader("特徴的な都道府県")
            
            result_df = df[['prefecture', 'birth_rate', 'social_change_rate', 'income_per_capita']].copy()
            result_df['predicted'] = y_pred
            result_df['residual'] = y - y_pred
            
            # TOP5ランキング
            st.subheader("TOP5ランキング")
            
            col_top1, col_top2, col_top3 = st.columns(3)
            
            with col_top1:
                st.write("**出生率 TOP5**")
                top_birth_rate = df.nlargest(5, 'birth_rate')[['prefecture', 'birth_rate']]
                st.dataframe(top_birth_rate)
                
            with col_top2:
                st.write("**社会増減率 TOP5**")
                top_social_change = df.nlargest(5, 'social_change_rate')[['prefecture', 'social_change_rate']]
                st.dataframe(top_social_change)
                
            with col_top3:
                st.write("**1人当たり所得 TOP5**")
                top_income = df.nlargest(5, 'income_per_capita')[['prefecture', 'income_per_capita']]
                st.dataframe(top_income)
            
            col3, col4 = st.columns(2)
            
            with col3:
                st.write("**転入超過だが出生率が高い県**")
                # 転入超過の県の中で出生率上位を表示
                migration_positive = result_df[result_df['social_change_rate'] > 0]
                if len(migration_positive) > 0:
                    high_migration_high_birth = migration_positive.nlargest(3, 'birth_rate')[['prefecture', 'birth_rate', 'social_change_rate', 'income_per_capita']]
                else:
                    # 転入超過県がない場合は社会増減率上位3県を表示
                    high_migration_high_birth = result_df.nlargest(3, 'social_change_rate')[['prefecture', 'birth_rate', 'social_change_rate', 'income_per_capita']]
                st.dataframe(high_migration_high_birth)
                
            with col4:
                st.write("**高所得だが出生率が低い県**")
                high_income_low_birth = result_df[
                    (result_df['income_per_capita'] > result_df['income_per_capita'].median()) & 
                    (result_df['birth_rate'] < result_df['birth_rate'].median())
                ].nsmallest(3, 'birth_rate')[['prefecture', 'birth_rate', 'social_change_rate', 'income_per_capita']]
                st.dataframe(high_income_low_birth)
            
        else:
            st.error(f"APIサーバーエラー: {response.status_code} - {response.text}")
            
    except Exception as e:
        st.error(f"APIサーバーに接続できません。バックエンドを起動してください。: {e}")