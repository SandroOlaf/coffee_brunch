# Ter uma coleção com produtos da cafeteria
# Precificação e comandos para comprar, adicionar produtos.

#ESTRUTURAÇÃO DO CÓDIGO

menu = { #Estoque inicial
    "Cappucino": 12.50,
    "Cappucino com Nutella": 22.45,
    "Pão de Queijo":5.90,
    "Pão com queijo": 9.90
}

carrinho = {}

def adicionar(): #Adicionando Produtos
    produto = input('Digite o produto: ')
    valor = float(input("Digite o valor do produto: "))
    novo_produto = menu[produto] = valor
    return novo_produto

def retirar_produto():#Retirar Produto
    excluir = input('Digite o produto: ')
    del menu[excluir]
    return excluir

def listar_produtos(): #Listar Estoque completo
    print(menu)

def modificar(): #Modificando Produtos
    produto_modificar = input('Digite o produto: ')
    valor_modificar = float(input("Digite o valor do produto: "))
    modificacao = menu[produto_modificar] = valor_modificar
    return modificacao

#LOGÍCA PARA MANTER O CÓDIGO EM FUNCIONAMENTO ABAIXO:

try:
    while True: #Laço para funcionadade ativa
        print("Bem-Vindo a Coffee_Brunch!")
        print("1-Adicionar")
        print("2-Retirar")
        print("3-Listar ")
        print("4-Modificar ")
        print("5-Exit")

        escolha = int(input('Digite a opção desejada: '))
        
        if escolha == 1:
                print(adicionar()) #ADICIONAR OS PRODUTOS NO ESTOQUE DA CAFETERIA
        elif escolha == 2: 
                print(retirar_produto()) 
        elif escolha == 3:
                print(listar_produtos())
        elif escolha == 4:
                print(modificar())
        elif escolha == 5:
                print("Sistema sendo Desligado")

except(TypeError, IndentationError):
    print("ERROR, FAVOR VERIFICAR!")

else:
    ...

finally:
    ... # Mensagem final do sistema