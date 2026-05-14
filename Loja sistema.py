import os #uso de biblioteca para limpar a tela
import time #uso de biblioteca para criar pausas 

# Cores para terminal
verde = '\033[92m'
azul = '\033[94m'
amarelo = '\033[93m'
cinza = '\033[90m'
ciano = '\033[96m'
reset = '\033[0m'
negrito = '\033[1m'

#Dicionário para o estoque inicial da loja
estoque = {
    "Refrigerante Lata": [6.00, 50],
    "Refrigerante 600ml": [10.50, 25],
    "Salgadinho": [7.00, 40],
    "Cerveja lata": [4.50, 50],
    "Chocolate Barra": [5.00, 30],
    "Chiclete": [2.00, 105],
}

#Variável para controlar o caixa da loja
caixa = 0.0

#Função para limpar a tela do terminal
def limpar():
    os.system('cls' if os.name == 'nt' else 'clear')

#Função principal do sistema, exibe o menu e chama as funções correspondentes às opções escolhidas
def menu():
    while True:
        limpar()
        #Exibição do menu com formatação de cores e estilo
        print(rf"""{amarelo} 

   _____ __         ____   ______                          
  / ___// /_  ___  / / /  / ____/___  ____ _   _____  ____(_)___  ____  ________ 
  \__ \/ __ \/ _ \/ / /  / /   / __ \/ __ \ | / / _ \/ __/ / __ \/ __ \/ ___/ _ \\
 ___/ / / / /  __/ / /  / /___/ /_/ / / / / |/ /  __/ /_/ / /_/ / / / / /__/  __/
 /____/_/ /_/\___/_/_/   \____/\____/_/ /_/|___/\___/\__/_/\____/_/ /_/\___/\___/

{reset}""") 
            
        print(f"{amarelo}{negrito}               Sistema de Controle de Estoque{reset}\n")
        #Exibição das opções do menu com formatação de cores
        print(f"{azul}1.{reset} Listar Produtos")
        print(f"{azul}2.{reset} Registrar Venda")
        print(f"{azul}3.{reset} Adicionar Produto")
        print(f"{azul}4.{reset} Ver Caixa")
        print(f"{azul}5.{reset} Sair")
        #Solicitação de escolha de opção 
        opcao = input(f"\n{cinza}Escolha uma opção:{reset} ")

        #Chamada das funções correspondentes às opções escolhidas no menu
        if opcao == "1":
            listar_produtos()

        elif opcao == "2":
            registrar_venda()

        elif opcao == "3":
            adicionar_produto()

        elif opcao == "4":
            ver_caixa()

        elif opcao == "5":
            limpar()
            print(f"{cinza}Encerrando sistema...{reset}")
            time.sleep(1.5)
            break

        #Tratamento para opção inválida, exibe mensagem de erro e aguarda antes de limpar a tela
        else:
            print(f"\n{amarelo}Opção inválida.{reset}")
            time.sleep(1)


#Dicionário para a visibilidade do estoque inicial da loja
def listar_produtos():
    limpar()

    #Exibição do título da seção de produtos em estoque com formatação de cores e estilo
    print(f"{negrito}Produtos em estoque{reset}")
    print(f"{cinza}{'-' * 42}{reset}")

    #Exibição do cabeçalho da tabela de produtos com formatação de cores e estilo
    print(f"{negrito}PRODUTO{' ' * 20}PREÇO{' ' * 5}QTD{reset}")
    print(f"{cinza}{'-' * 42}{reset}")

    for produto, dados in estoque.items(): #Iteração sobre o dicionário de estoque para exibir os produtos, preços e quantidades
        preco, qtd = dados 
        print(f"{produto:<22} R$ {preco:>6.2f}   {qtd:>3}")

    #Aguarda o usuário pressionar ENTER antes de voltar ao menu principal
    input(f"\n{cinza}Pressione ENTER para voltar...{reset}")


#Função para registrar uma venda, atualiza o estoque e o caixa da loja
def registrar_venda():
    global caixa #Permite modificar a variável global caixa dentro da função

    limpar()

    print(f"{negrito}Registrar Venda{reset}\n")

    #Usuário digita parte do nome do produto para buscar
    nome = input("Digite o nome do produto: ").lower()

    #LISTA para guardar TODOS os produtos encontrados na busca
    encontrados = []

    #Busca todos os produtos que contenham o texto digitado
    for produto in estoque:
        if nome in produto.lower():
            encontrados.append(produto)

    #Se não encontrou nenhum produto
    if not encontrados:
        print(f"\n{amarelo}Produto não encontrado.{reset}")
        input("\nPressione ENTER para voltar...")
        return

    #Mostra todos os produtos encontrados
    print("\nProdutos encontrados:\n")

    for i, produto in enumerate(encontrados, start=1): #Enumera os produtos encontrados
        preco, qtd = estoque[produto]
        print(f"{i}. {produto} - R$ {preco:.2f} - {qtd} unidades")

    try:
        #Usuário escolhe qual produto quer vender
        escolha = int(input("\nEscolha o número do produto: "))

        #Seleciona o produto escolhido na lista
        produto_encontrado = encontrados[escolha - 1]

        preco, qtd_estoque = estoque[produto_encontrado]

        qtd_venda = int(input(f"Quantidade de {produto_encontrado} (Disponível: {qtd_estoque}): "))

        if qtd_venda <= qtd_estoque:

            #Atualiza estoque
            estoque[produto_encontrado][1] -= qtd_venda

            #Calcula valor total da venda
            total = preco * qtd_venda

            #Atualiza caixa da loja
            caixa += total

            print(f"\n{verde}Venda realizada com sucesso.{reset}")
            print(f"Produto: {produto_encontrado}")
            print(f"Total: R$ {total:.2f}")

        else:
            print(f"\n{amarelo}Estoque insuficiente.{reset}")

    except (ValueError, IndexError):
        print(f"\n{amarelo}Opção inválida.{reset}")

    input(f"\n{cinza}Pressione ENTER para voltar...{reset}")


#Função para adicionar um novo produto ao estoque, solicita nome, preço e quantidade, e atualiza o dicionário de estoque
def adicionar_produto():
    limpar()

    print(f"{negrito}Adicionar Produto{reset}\n")

    nome = input("Nome do novo produto: ")

    try:
        preco = float(input("Preço: "))
        qtd = int(input("Quantidade: "))

        #Adiciona novo produto ao estoque
        estoque[nome] = [preco, qtd]

        print(f"\n{verde}Produto adicionado com sucesso.{reset}")

    except ValueError:
        print(f"\n{amarelo}Erro: valores inválidos.{reset}")

    input(f"\n{cinza}Pressione ENTER para voltar...{reset}")


#Função para exibir o caixa da loja, mostrando o saldo atual
def ver_caixa():
    limpar()

    print(f"{negrito}Caixa da Loja{reset}")
    print(f"{cinza}{'-' * 20}{reset}")

    print(f"\nSaldo atual: {verde}R$ {caixa:.2f}{reset}")

    input(f"\n{cinza}Pressione ENTER para voltar...{reset}")


#Chamada da função principal para iniciar o sistema
menu()