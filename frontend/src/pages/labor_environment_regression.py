import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from scipy import stats

def show_labor_environment_regression():
    st.title("出生率の重回帰分析（労働環境要因）")
    st.write("出生率を目的変数として、労働環境要因（有効求人倍率、男女労働時間格差、男女給与格差率）による重回帰分析を行います。")
    st.write("**分析目的**: 労働環境の男女格差が出生率にどのような影響を与えるかを探る")
    
    try:
        # 新しいデータファイルを読み込み
        df = pd.read_csv('/home/user1/dev/ssdse-analysis-app/data/FEH_00200502.csv', 
                        skiprows=12, encoding='shift_jis')
        
        # 必要な列を抽出・リネーム
        df_clean = df[['地域', '#F03103_有効求人倍率【倍】', '#F0610103_月間平均実労働時間数（男）【時間】', 
                      '#F0610104_月間平均実労働時間数（女）【時間】', '#F0620103_きまって支給する現金給与月額（男）【千円】',
                      '#F0620104_きまって支給する現金給与月額（女）【千円】']].copy()
        
        # 列名を簡潔に変更
        df_clean.columns = ['prefecture', 'job_ratio', 'work_hours_male', 'work_hours_female', 'salary_male', 'salary_female']
        
        # 全国データを除外
        df_clean = df_clean[df_clean['prefecture'] != '全国'].copy()
        
        # 数値型に変換（エラーハンドリング）
        numeric_cols = ['job_ratio', 'work_hours_male', 'work_hours_female', 'salary_male', 'salary_female']
        for col in numeric_cols:
            df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')
        
        # 欠損値を含む行を除外
        df_clean = df_clean.dropna()
        
        # 格差指標を計算
        df_clean['work_hours_gap'] = df_clean['work_hours_male'] - df_clean['work_hours_female']  # 労働時間格差
        df_clean['salary_ratio'] = df_clean['salary_female'] / df_clean['salary_male']  # 給与格差率
        
        # 既存データから出生率を取得（SSDSE-E-2025.csv）
        birth_df = pd.read_csv('/home/user1/dev/ssdse-analysis-app/data/SSDSE-E-2025.csv', skiprows=2, encoding='shift_jis')
        
        # 都道府県名をキーにマージ
        prefecture_map = {
            '北海道': 'Hokkaido', '青森県': 'Aomori', '岩手県': 'Iwate', '宮城県': 'Miyagi',
            '秋田県': 'Akita', '山形県': 'Yamagata', '福島県': 'Fukushima', '茨城県': 'Ibaraki', 
            '栃木県': 'Tochigi', '群馬県': 'Gunma', '埼玉県': 'Saitama', '千葉県': 'Chiba', 
            '東京都': 'Tokyo', '神奈川県': 'Kanagawa', '新潟県': 'Niigata', '富山県': 'Toyama', 
            '石川県': 'Ishikawa', '福井県': 'Fukui', '山梨県': 'Yamanashi', '長野県': 'Nagano', 
            '岐阜県': 'Gifu', '静岡県': 'Shizuoka', '愛知県': 'Aichi', '三重県': 'Mie',
            '滋賀県': 'Shiga', '京都府': 'Kyoto', '大阪府': 'Osaka', '兵庫県': 'Hyogo', 
            '奈良県': 'Nara', '和歌山県': 'Wakayama', '鳥取県': 'Tottori', '島根県': 'Shimane', 
            '岡山県': 'Okayama', '広島県': 'Hiroshima', '山口県': 'Yamaguchi', '徳島県': 'Tokushima', 
            '香川県': 'Kagawa', '愛媛県': 'Ehime', '高知県': 'Kochi', '福岡県': 'Fukuoka', 
            '佐賀県': 'Saga', '長崎県': 'Nagasaki', '熊本県': 'Kumamoto', '大分県': 'Oita',
            '宮崎県': 'Miyazaki', '鹿児島県': 'Kagoshima', '沖縄県': 'Okinawa'
        }
        
        birth_df['prefecture_en'] = birth_df['都道府県'].map(prefecture_map)
        birth_df = birth_df[birth_df['prefecture_en'].notna()]
        
        # データをマージ
        merged_df = df_clean.merge(birth_df[['都道府県', '合計特殊出生率']], 
                                  left_on='prefecture', right_on='都道府県', how='inner')
        merged_df['birth_rate'] = merged_df['合計特殊出生率']
        
        # 労働データにも英語名を追加
        merged_df['prefecture_en'] = merged_df['prefecture'].map(prefecture_map)
        
        if len(merged_df) == 0:
            st.error("データのマージに失敗しました。")
            st.write("労働データの都道府県名:")
            st.write(df_clean['prefecture'].unique()[:10])
            st.write("出生率データの都道府県名:")
            st.write(birth_df['都道府県'].unique()[:10])
            return
        
        # 重回帰分析: 出生率 = f(有効求人倍率, 労働時間格差, 給与格差率)
        X = merged_df[['job_ratio', 'work_hours_gap', 'salary_ratio']]
        y = merged_df['birth_rate']
        
        model = LinearRegression()
        model.fit(X, y)
        y_pred = model.predict(X)
        r2 = r2_score(y, y_pred)
        
        # 結果表示
        st.subheader("重回帰分析結果")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write(f"**決定係数 (R²)**: {r2:.3f}")
            st.write(f"**調整済み決定係数**: {1 - (1 - r2) * (len(y) - 1) / (len(y) - 3 - 1):.3f}")
            
            # 回帰係数
            st.subheader("回帰係数")
            coef_df = pd.DataFrame({
                '変数': ['有効求人倍率', '労働時間格差', '給与格差率'],
                '係数': model.coef_,
                '標準化係数': model.coef_ * np.std(X, axis=0) / np.std(y)
            })
            st.dataframe(coef_df)
            
            st.write("**回帰式**:")
            st.write(f"出生率 = {model.intercept_:.3f} + {model.coef_[0]:.3f} × 有効求人倍率 + {model.coef_[1]:.6f} × 労働時間格差 + {model.coef_[2]:.3f} × 給与格差率")
            
        with col2:
            # 実測値vs予測値
            fig, ax = plt.subplots(figsize=(8, 6))
            ax.scatter(y, y_pred, alpha=0.7)
            ax.plot([y.min(), y.max()], [y.min(), y.max()], 'r--', lw=2)
            ax.set_xlabel('Actual (Birth Rate)')
            ax.set_ylabel('Predicted (Birth Rate)')
            ax.set_title('Actual vs Predicted')
            st.pyplot(fig)
        
        # 分析結果の解釈
        st.subheader("分析結果の解釈")
        
        job_coef = model.coef_[0]
        gap_coef = model.coef_[1]
        ratio_coef = model.coef_[2]
        
        if job_coef > 0:
            st.write("🔴 **有効求人倍率の影響**: 求人倍率が高い地域ほど出生率が高い傾向（経済安定効果）")
        else:
            st.write("🔵 **有効求人倍率の影響**: 求人倍率が高い地域ほど出生率が低い傾向（労働負荷効果）")
            
        if gap_coef < 0:
            st.write("🔵 **労働時間格差の影響**: 男女の労働時間格差が大きいほど出生率が低い傾向")
        else:
            st.write("🔴 **労働時間格差の影響**: 男女の労働時間格差が大きいほど出生率が高い傾向")
            
        if ratio_coef > 0:
            st.write("🔴 **給与格差率の影響**: 男女の給与が平等な地域ほど出生率が高い傾向")
        else:
            st.write("🔵 **給与格差率の影響**: 男女の給与が平等な地域ほど出生率が低い傾向")
        
        # 個別変数の2D散布図
        st.subheader("個別変数と出生率の関係")
        
        col_scatter1, col_scatter2, col_scatter3 = st.columns(3)
        
        with col_scatter1:
            st.write("**有効求人倍率 vs 出生率**")
            fig1, ax1 = plt.subplots(figsize=(6, 5))
            ax1.scatter(merged_df['job_ratio'], merged_df['birth_rate'], alpha=0.7)
            
            # 都道府県名を表示
            for i, row in merged_df.iterrows():
                ax1.annotate(row['prefecture_en'], (row['job_ratio'], row['birth_rate']), 
                           fontsize=6, alpha=0.7, xytext=(2, 2), textcoords='offset points')
            
            # 回帰線
            from scipy import stats
            slope1, intercept1, r_value1, p_value1, std_err1 = stats.linregress(merged_df['job_ratio'], merged_df['birth_rate'])
            line1 = slope1 * merged_df['job_ratio'] + intercept1
            ax1.plot(merged_df['job_ratio'], line1, 'r', alpha=0.8)
            
            ax1.set_xlabel('Job Ratio')
            ax1.set_ylabel('Birth Rate')
            ax1.set_title(f'Correlation: {r_value1:.3f}')
            st.pyplot(fig1)
            
        with col_scatter2:
            st.write("**労働時間格差 vs 出生率**")
            fig2, ax2 = plt.subplots(figsize=(6, 5))
            ax2.scatter(merged_df['work_hours_gap'], merged_df['birth_rate'], alpha=0.7)
            
            # 都道府県名を表示
            for i, row in merged_df.iterrows():
                ax2.annotate(row['prefecture_en'], (row['work_hours_gap'], row['birth_rate']), 
                           fontsize=6, alpha=0.7, xytext=(2, 2), textcoords='offset points')
            
            # 回帰線
            slope2, intercept2, r_value2, p_value2, std_err2 = stats.linregress(merged_df['work_hours_gap'], merged_df['birth_rate'])
            line2 = slope2 * merged_df['work_hours_gap'] + intercept2
            ax2.plot(merged_df['work_hours_gap'], line2, 'r', alpha=0.8)
            
            ax2.set_xlabel('Work Hours Gap')
            ax2.set_ylabel('Birth Rate')
            ax2.set_title(f'Correlation: {r_value2:.3f}')
            st.pyplot(fig2)
            
        with col_scatter3:
            st.write("**給与格差率 vs 出生率**")
            fig3, ax3 = plt.subplots(figsize=(6, 5))
            ax3.scatter(merged_df['salary_ratio'], merged_df['birth_rate'], alpha=0.7)
            
            # 都道府県名を表示
            for i, row in merged_df.iterrows():
                ax3.annotate(row['prefecture_en'], (row['salary_ratio'], row['birth_rate']), 
                           fontsize=6, alpha=0.7, xytext=(2, 2), textcoords='offset points')
            
            # 回帰線
            slope3, intercept3, r_value3, p_value3, std_err3 = stats.linregress(merged_df['salary_ratio'], merged_df['birth_rate'])
            line3 = slope3 * merged_df['salary_ratio'] + intercept3
            ax3.plot(merged_df['salary_ratio'], line3, 'r', alpha=0.8)
            
            ax3.set_xlabel('Salary Ratio (F/M)')
            ax3.set_ylabel('Birth Rate')
            ax3.set_title(f'Correlation: {r_value3:.3f}')
            st.pyplot(fig3)
        
        # TOP5ランキング
        st.subheader("TOP5ランキング")
        
        col_top1, col_top2, col_top3 = st.columns(3)
        
        with col_top1:
            st.write("**有効求人倍率 TOP5**")
            top_job = merged_df.nlargest(5, 'job_ratio')[['prefecture', 'job_ratio']]
            st.dataframe(top_job)
            
        with col_top2:
            st.write("**労働時間格差 最小5県**")
            top_gap = merged_df.nsmallest(5, 'work_hours_gap')[['prefecture', 'work_hours_gap']]
            st.dataframe(top_gap)
            
        with col_top3:
            st.write("**給与格差率 TOP5**")
            top_ratio = merged_df.nlargest(5, 'salary_ratio')[['prefecture', 'salary_ratio']]
            st.dataframe(top_ratio)
        
        # データ表示
        st.subheader("分析対象データ")
        display_df = merged_df[['prefecture', 'birth_rate', 'job_ratio', 'work_hours_gap', 'salary_ratio']].copy()
        display_df.columns = ['都道府県', '出生率', '有効求人倍率', '労働時間格差(時間)', '給与格差率']
        st.dataframe(display_df)
        
    except Exception as e:
        st.error(f"データの読み込みまたは処理でエラーが発生しました: {e}")
        st.write("データファイルの形式を確認してください。")