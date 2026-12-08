import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from pandas.plotting import register_matplotlib_converters

register_matplotlib_converters()


# 1. Importar el conjunto de datos
df = pd.read_csv(
    'fcc-forum-pageviews.csv',
    parse_dates=['date'],
    index_col='date'
)


# 2. Limpiar los datos mediante percentiles
df = df[
    (df['value'] >= df['value'].quantile(0.025)) &
    (df['value'] <= df['value'].quantile(0.975))
]


# 3. Grafico de lineas
def draw_line_plot():

    # Crear una copia de los datos
    df_line = df.copy()

    # Crear la figura
    fig, ax = plt.subplots(figsize=(15, 5))

    # Dibujar las visitas diarias
    ax.plot(
        df_line.index,
        df_line['value'],
        color='red',
        linewidth=1
    )

    # Configurar titulo y etiquetas
    ax.set_title(
        'Daily freeCodeCamp Forum Page Views 5/2016-12/2019'
    )
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    fig.tight_layout()

    # Guardar y devolver la figura
    fig.savefig('line_plot.png')
    return fig


# 4. Grafico de barras
def draw_bar_plot():

    # Crear una copia de los datos
    df_bar = df.copy()

    # Extraer el anio y el mes
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month

    # Agrupar y calcular los promedios mensuales
    df_bar = (
        df_bar
        .groupby(['year', 'month'])['value']
        .mean()
        .unstack()
    )

    # Definir los nombres de los meses
    months = [
        'January', 'February', 'March',
        'April', 'May', 'June',
        'July', 'August', 'September',
        'October', 'November', 'December'
    ]

    # Ordenar y renombrar las columnas
    df_bar = df_bar.reindex(columns=range(1, 13))
    df_bar.columns = months

    # Crear la figura
    fig, ax = plt.subplots(figsize=(12, 8))

    # Dibujar el grafico de barras
    df_bar.plot(
        kind='bar',
        ax=ax
    )

    # Configurar etiquetas y leyenda
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.legend(title='Months')
    ax.tick_params(axis='x', rotation=0)

    fig.tight_layout()

    # Guardar y devolver la figura
    fig.savefig('bar_plot.png')
    return fig


# 5. Diagramas de cajas
def draw_box_plot():

    # Preparar los datos
    df_box = df.copy()
    df_box.reset_index(inplace=True)

    df_box['year'] = [
        d.year for d in df_box.date
    ]

    df_box['month'] = [
        d.strftime('%b') for d in df_box.date
    ]

    # Establecer el orden cronologico de los meses
    month_order = [
        'Jan', 'Feb', 'Mar', 'Apr',
        'May', 'Jun', 'Jul', 'Aug',
        'Sep', 'Oct', 'Nov', 'Dec'
    ]

    # Crear dos graficos adyacentes
    fig, axes = plt.subplots(
        1, 2,
        figsize=(18, 6)
    )

    # Grafico anual: tendencia
    sns.boxplot(
        data=df_box,
        x='year',
        y='value',
        ax=axes[0]
    )

    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')

    # Grafico mensual: estacionalidad
    sns.boxplot(
        data=df_box,
        x='month',
        y='value',
        order=month_order,
        ax=axes[1]
    )

    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')

    # Configurar las escalas verticales
    axes[0].set_yticks(range(0, 200001, 20000))
    axes[0].set_ylim(0, 200000)

    axes[1].set_yticks(range(0, 200001, 20000))
    axes[1].set_ylim(0, 200000)

    fig.tight_layout()

    # Guardar y devolver la figura
    fig.savefig('box_plot.png')
    return fig

