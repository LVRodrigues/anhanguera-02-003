import database as db
import analysis as an
import sys

def menu():
    print('')
    print('---------------------')
    print('1 - Mostrar DataFrame')
    print('2 - Produtos de valor_venda >= 1000')
    print('3 - Categorias')
    print('4 - Resumo dos Dados')
    print('5 - Pyplot - Vendas por Produtos')
    print('6 - Seaborn - Vendas por Categoria')
    print('0 - Sair')
    try:
        option = int(input('Informe a opção: '))
    except ValueError:
        option = -1
    return option

def main():
    db.setup()
    data = db.select_all()

    while True:
        option = menu()
        match option:
            case 1:
                an.show_dataframe(data)
            case 2:
                an.show_venda_eqgt_1000(data)
            case 3:
                an.categorias(data)
            case 4:
                an.summary(data)
            case 5:
                an.vendas_produtos(data)
            case 6:
                an.vendas_categorias(data)
            case 0:
                break
    return 0

if __name__ == '__main__':
    sys.exit(main())