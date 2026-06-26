from cafeteria.menu import PRECOS

def gerar_recibo(item, quantidade):
    # 1. Busca o preço do item no dicionário
    preco_unitario = PRECOS[item]

    # 2. Calcula o valor total
    valor_total = preco_unitario * quantidade

    return f"Recibo: {quantidade} unidades de {item} custam R$ {valor_total}"







