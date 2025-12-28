import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

class ChartComponents:
    @staticmethod
    def create_scatter_plot(df: pd.DataFrame, x_col: str, y_col: str, 
                           x_label: str, y_label: str, title: str):
        """散布図と回帰線を作成"""
        fig, ax = plt.subplots(figsize=(12, 8))
        
        # 散布図
        sns.scatterplot(data=df, x=x_col, y=y_col, ax=ax, s=60)
        
        # 回帰線
        sns.regplot(data=df, x=x_col, y=y_col, ax=ax, scatter=False)
        
        # 各点に都道府県名を表示
        for i, row in df.iterrows():
            ax.annotate(row['prefecture'], 
                       (row[x_col], row[y_col]),
                       xytext=(5, 5), textcoords='offset points',
                       fontsize=8, alpha=0.7)
        
        ax.set_xlabel(x_label)
        ax.set_ylabel(y_label)
        ax.set_title(title)
        
        return fig