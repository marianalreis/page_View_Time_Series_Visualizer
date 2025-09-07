import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# importei os dados 
df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates=['date'], index_col='date')

# limpei os dados removendo valores muito altos ou muito baixos
df = df[(df['value'] >= df['value'].quantile(0.025)) & (df['value'] <= df['value'].quantile(0.975))]


def draw_line_plot():
    # função para desenhar o gráfico de linha
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # plota a linha: x = datas (indice) e y = valores
    ax.plot(df.index, df['value'], color='red')
    
    # usei para configurar título e rótulos
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    # salvar a imagem e retornar a figura
    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    # copiar e modificar os dados para o gráfico de barras mensal
    df_bar = df.copy()
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month_name()

    # função para desenhar o gráfico de barras
    df_grouped = df_bar.groupby(['year', 'month'])['value'].mean().unstack()
    
    # reordenar as colunas para ficar na ordem correta dos meses
    month_order = ['January', 'February', 'March', 'April', 'May', 'June', 
                   'July', 'August', 'September', 'October', 'November', 'December']
    df_grouped = df_grouped.reindex(columns=month_order)
    
    # criar o gráfico de barras
    fig = df_grouped.plot(kind='bar', figsize=(12, 6)).get_figure()
    plt.xlabel('Years')
    plt.ylabel('Average Page Views')
    plt.legend(title='Months')

    # salvar a imagem e retornar a figura 
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    # preparar os dados para os gráficos de caixa
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    # desenhar os gráficos de caixa usando Seaborn
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    
    # criação do gráfico de caixa por ano
    sns.boxplot(x='year', y='value', data=df_box, ax=axes[0])
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')
    
    # criação do gráfico de caixa por mês
    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    sns.boxplot(x='month', y='value', data=df_box, order=month_order, ax=axes[1])
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')

    # salvar a imagem e retornar a figura 
    fig.savefig('box_plot.png')
    return fig