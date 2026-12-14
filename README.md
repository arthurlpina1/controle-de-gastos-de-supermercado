# controle-de-gastos-de-supermercado
Organizador de Compras de Supermercado

Programa de terminal em Python para montar uma lista de compras e conferir se ela cabe no gasto máximo que você definiu. Se o total passar do limite, o programa ajuda a retirar itens até a compra ficar dentro do orçamento.

Projeto de estudo de lógica de programação e programação estruturada: sem classes, só funções, listas, dicionários, laços e tratamento de erros.

Funcionalidades
Define um gasto máximo no início (aceita vírgula ou ponto, como 150,50).
Adiciona produtos com nome, quantidade e preço.
Mostra a lista numerada com o gasto atual.
Finaliza a compra comparando o total com o gasto máximo.
Controle de gastos: se o total passar do limite, mostra os itens e permite retirar uma quantidade de um produto.
Validação de entrada: letras no lugar de números não quebram o programa.
Como executar

Requisito: Python 3.12 ou mais novo (o código usa aspas duplas dentro de f-strings, como f"{produto["nome"]}", que só funcionam a partir da 3.12).

bash
python projetoferias.py
Como usar
Digite o gasto máximo da compra.
Escolha uma opção do menu:
Opção	O que faz
1	Adicionar produto
2	Mostrar lista de compras
3	Finalizar compra
0	Sair
Na opção 3, o programa mostra se a compra está dentro do limite. Se passou, abre o controle de gastos para você retirar itens.
Exemplo
DIGITE O GASTO MAXIMO: 100

 1 - ADICIONAR PRODUTO
 2 - MOSTRAR LISTA DE COMPRAS
 3 - FINALIZAR COMPRA
 0 - SAIR

DIGITE A OPÇAO DESEJADA: 1
nome do item: arroz
quantidade: 2
preço: 25,50
Estrutura do código

Os dados ficam em uma única lista, criada no main. Cada item é um dicionário:

python
{"produto": "arroz", "quantidade": 2, "preco": 25.5}
Função	Responsabilidade
adiconar_produto(lista)	Lê nome, quantidade e preço e adiciona à lista
mostrar_lista(lista)	Imprime os itens e o gasto atual
calcular_total(lista)	Soma quantidade × preço de cada item e retorna o total
controle_gastos(lista)	Mostra os itens e retira uma quantidade de um produto
finalizar_compra(lista, limite)	Compara o total com o limite e chama o controle de gastos se passou

O bloco main pede o gasto máximo, exibe o menu em laço e chama a função de cada opção, passando a lista (e o limite) como parâmetro.

Conceitos praticados
Funções com parâmetros e retorno
Listas e dicionários
Laços while e for (com enumerate)
try/except para validar entradas
Recursão (o controle de gastos se chama de novo em caso de entrada inválida)
Separação entre calcular (calcular_total) e imprimir
Limitações e próximos passos
A lista não é salva: ao fechar o programa, os dados se perdem.
Quantidade zero ou negativa ainda é aceita ao adicionar produto.
Depois de retirar um item, o programa volta ao menu sem conferir de novo o limite.
Ideias: salvar em arquivo (JSON), remover e editar itens, marcar como comprado, histórico de compras e relatórios por mês.
Versão com interface

Existe também uma versão visual em um único arquivo compras.html (HTML, CSS e JavaScript), com a mesma lógica do programa e uma barra que mostra quanto do orçamento já foi usado. Basta abrir o arquivo no navegador.
