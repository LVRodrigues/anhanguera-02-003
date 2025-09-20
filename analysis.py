import database as db
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def show_dataframe(data):
    print('')
    print('Apresentando todos os dados...')
    print(data)

def show_venda_eqgt_1000(data):
    print('')
    print('Valores de venda maior ou igual à 1000')
    items = data[data['valor_venda'] >= 1000]
    print(items)

def categorias(data):
    print('')
    print('Listar as categorias...')
    categories = data['categoria'].unique()
    print(categories)

def summary(data):
    print('')
    print('Resumo dos dados...')
    print(data.describe())

def vendas_produtos(data):
    print('')
    print('Gráfico de vendas por produtos (Pyplot)...')
    data.plot(kind='bar', x='produto', y='valor_venda', legend=False)
    plt.title('Vendas por Produto')
    plt.xlabel('Produtos')
    plt.ylabel('Vendas')
    plt.grid(axis='y', linestyle='--')
    plt.tight_layout()
    plt.show()

def vendas_categorias(data):
    print('')
    print('Gráfico de vendas por categorias (Seaborn)...')
    sns.barplot(x='categoria', y='valor_venda', data=data, estimator=sum, ci=None)
    plt.title('Vendas por Categorias')
    plt.xlabel('Categorias')
    plt.ylabel('Vendas')
    plt.grid(axis='y', linestyle='--')
    plt.tight_layout()
    plt.show()