import json
comando = input("Digite o que você deseja fazer: ")
estoque = []
try:
    with open("estoque.json", "r") as arquivo:
        estoque = json.load(arquivo)
        print("Estoque carregado com sucesso!")
except FileNotFoundError:
    print("Não foi possível carregar o estoque. Iniciando um novo estoque.")
    
def mostrar_relatorio(estoque):
    print("Produtos registrados: ")
    for produto in estoque:
        print(produto)
    
    print(f"total de produtos : {len(estoque)}")

def registrar_produto(estoque):
    nome_produto = ""
    categoria = ""   
    while True :
        nome_produto = input("Registre o produto: ")
        if nome_produto == "sair":
            break
        categoria = input("Qual a categoria do produto? ")
        if categoria == "sair":
            break
        try:
            quantidade = int(input("Qual a quantidade em estoque?"))
        except:
            print("Digite um número válido.")
            quantidade = int(input("Qual a quantidade em estoque?"))
        save_produto = {"nome":nome_produto,"categoria":categoria,"quantidade": quantidade}
        estoque.append(save_produto)
                
def remover_produto(estoque):
        print(estoque)
        excluir = input("Qual produto você deseja remover? ")
        encontrado = False
        for produto in estoque:
            produto_nome = produto["nome"]
            
            
            if produto_nome == excluir:
                    estoque.remove(produto)
                    print(f"{excluir} removido com sucesso!")
                    encontrado = True
                    print(estoque)
                    break
        
        if not encontrado:
            print("Produto não encontrado.")
        
while comando != "finalizar" :

    if (comando == "registrar" or (comando == "relatorio")) or comando == "remover" :

        if comando == "registrar" :
            registrar_produto(estoque)
        
        elif comando == "relatorio" :    
            mostrar_relatorio(estoque)
                
        elif comando == "remover" :
           remover_produto(estoque)
                
    else :
        print("Comando inválido.")
    comando = input("Digite o que você deseja fazer: ")
    
print("Programa finalizado.")
print("Salvando o programa...")

with open("estoque.json", "w") as arquivo:
        json.dump(estoque, arquivo, indent=4)
        
print(("Estoque salvo com sucesso!"))