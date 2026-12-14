def adiconar_produto(lista):
    produto = input("nome do item: ")
    try:
        qtd = int(input("quantidade: "))
        preco = float(input("preço: ").replace(",", "."))
    except ValueError:
        print("Digite apenas números!")
        return
    lista.append({"produto": produto, "quantidade": qtd, "preco": preco})
    

def mostrar_lista(lista):
    if len(lista) == 0:
        print("lista vazia")
        return
    for i , produto in enumerate(lista , start=1):
        print(f"{i} - {produto["produto"]} - {produto["quantidade"]} X R$ {produto["preco"]} ")

    print(f"\nGASTO ATUAL: {calcular_total(lista)} ")


def calcular_total(lista):
    soma = 0 
    for produto in lista:
        soma += (produto["quantidade"] * produto["preco"])
    return soma

def controle_gastos(lista):
    for i , produto in enumerate(lista , start=1):
        print(f"{produto["produto"]} - QUANTIDADE {produto["quantidade"]}")
    
    retirada = input("digite o nome do produto da retirada: ")
    encontrou = False

    for produto in lista:
        if produto["produto"] == retirada:
            encontrou = True
            try:
                qtd_retirada = int(input(f"quantidade de {retirada} para retirar: "))
            except ValueError:
                print("Digite apenas números!")
                return
            if qtd_retirada > produto["quantidade"]:
                print("digite um valor válido")
                controle_gastos(lista)
                
            else:
                produto["quantidade"] -= qtd_retirada

    if not encontrou:
        print("\nesse produto nao ta na lista")
        controle_gastos(lista)


def finalizar_compra(lista, limite):
    passou = False
    valor = calcular_total(lista)
    if valor <= gasto:
        print("COMPRA DENTRO DOS LIMITES!")
        print(f"VALOR COMPRA: {valor} | VALOR MÁXIMO: {limite}")
    else:
        passou = True

    if passou: 
        print("GASTOU MAIS DO QUE DEVERIA")
        controle_gastos(lista)

#main
lista_de_compras = []  
#lista de dicionarios que contem nome do produto qtd e preco por qtd
while True:
    try: 
        gasto = float(input("\nDIGITE O GASTO MAXIMO: "))
        if gasto <= 0: 
            print("Valor não aceito!")
            continue
        break
    except ValueError:
        print("\n Digite apenas números!")

while True:
    print("\n 1 - ADICIONAR PRODUTO\n 2 - MOSTRAR LISTA DE COMPRAS \n 3 - FINALIZAR COMPRA \n 0 - SAIR ")
    try:
        opcao = int(input("\nDIGITE A OPÇAO DESEJADA: "))
    except ValueError:
        print("Digite apenas números!")
        continue

    if opcao == 0:
        print("=====SAINDO DO PROGRAMA =====")
        break
    elif opcao == 1:
        adiconar_produto(lista_de_compras)
    elif opcao == 2:
        mostrar_lista(lista_de_compras)
    elif opcao == 3:
        finalizar_compra(lista_de_compras, gasto)
    else:
        print("OPCAO INVALIDA")
