import os

# ==========================================
# FUNÇÕES DE GERENCIAMENTO DE ARQUIVOS
# ==========================================

def carregar_usuarios(nome_arquivo):
    """
    Lê o arquivo de usuários e carrega em um dicionário.
    Entrada: nome_arquivo (str) - Caminho do arquivo.
    Saída: dict - Dicionário de usuários {username: (senha, papel)}.
    """
    usuarios = {}
    if os.path.exists(nome_arquivo):
        with open(nome_arquivo, 'r', encoding='utf-8') as f:
            for linha in f:
                linha = linha.strip()
                if linha:
                    partes = linha.split(',')
                    # Usa uma Tupla para armazenar as credenciais (imutável)
                    usuarios[partes[0]] = (partes[1], partes[2]) 
    return usuarios

def salvar_usuarios(nome_arquivo, usuarios):
    """
    Salva o dicionário de usuários de volta no arquivo de texto.
    Entrada: nome_arquivo (str), usuarios (dict).
    Saída: Nenhuma.
    """
    with open(nome_arquivo, 'w', encoding='utf-8') as f:
        for username, dados in usuarios.items():
            # Manipulação de string com f-strings
            f.write(f"{username},{dados[0]},{dados[1]}\n")

def carregar_produtos(nome_arquivo):
    """
    Lê o arquivo de produtos e carrega em um dicionário.
    Entrada: nome_arquivo (str) - Caminho do arquivo.
    Saída: dict - Dicionário de produtos aninhado.
    """
    produtos = {}
    if os.path.exists(nome_arquivo):
        with open(nome_arquivo, 'r', encoding='utf-8') as f:
            for linha in f:
                linha = linha.strip()
                if linha:
                    cod, nome, cat, preco, qtd = linha.split(',')
                    produtos[cod] = {
                        'nome': nome,
                        'categoria': cat,
                        'preco': float(preco),
                        'quantidade': int(qtd)
                    }
    return produtos

def salvar_produtos(nome_arquivo, produtos):
    """
    Salva o dicionário de produtos no arquivo de texto.
    Entrada: nome_arquivo (str), produtos (dict).
    Saída: Nenhuma.
    """
    with open(nome_arquivo, 'w', encoding='utf-8') as f:
        for cod, p in produtos.items():
            f.write(f"{cod},{p['nome']},{p['categoria']},{p['preco']},{p['quantidade']}\n")

# ==========================================
# CRUD DE USUÁRIOS (Gerente apenas)
# ==========================================

def criar_usuario(usuarios):
    """
    Adiciona um novo usuário ao sistema. (CREATE)
    Entrada: usuarios (dict)
    Saída: Nenhuma (modifica o dicionário in-place)
    """
    user = input("Novo username: ").strip().lower()
    if user in usuarios:
        print("Erro: Usuário já existe!")
        return
    senha = input("Senha: ").strip()
    papel = input("Papel (gerente/vendedor): ").strip().lower()
    usuarios[user] = (senha, papel)
    print("Usuário criado com sucesso!")

def listar_usuarios(usuarios):
    """
    Lista todos os usuários do sistema. (READ)
    Entrada: usuarios (dict)
    Saída: Nenhuma (imprime na tela)
    """
    print("\n--- LISTA DE USUÁRIOS ---")
    for user, dados in usuarios.items():
        # Uso de formatação de strings
        print(f"User: {user:<15} | Nível: {dados[1].upper()}")
    print("-------------------------\n")

def atualizar_usuario(usuarios):
    """
    Atualiza a senha ou papel de um usuário. (UPDATE)
    Entrada: usuarios (dict)
    Saída: Nenhuma.
    """
    user = input("Digite o username a ser atualizado: ").strip().lower()
    if user not in usuarios:
        print("Erro: Usuário não encontrado.")
        return
    
    nova_senha = input("Nova senha: ").strip()
    novo_papel = input("Novo papel (gerente/vendedor): ").strip().lower()
    usuarios[user] = (nova_senha, novo_papel)
    print("Usuário atualizado com sucesso!")

def deletar_usuario(usuarios):
    """
    Remove um usuário do sistema. (DELETE)
    Entrada: usuarios (dict)
    Saída: Nenhuma.
    """
    user = input("Digite o username a ser deletado: ").strip().lower()
    if user not in usuarios:
        print("Erro: Usuário não encontrado.")
        return
    
    del usuarios[user]
    print("Usuário removido com sucesso!")

# ==========================================
# CRUD DE PRODUTOS
# ==========================================

def cadastrar_produto(produtos):
    """
    Adiciona um novo produto ao catálogo. (CREATE)
    Entrada: produtos (dict)
    Saída: Nenhuma.
    """
    cod = input("Código do produto: ").strip()
    if cod in produtos:
        print("Erro: Código já cadastrado.")
        return
    
    nome = input("Nome do produto: ").strip()
    cat = input("Categoria: ").strip()
    preco = float(input("Preço (ex: 45.90): "))
    qtd = int(input("Quantidade em estoque: "))
    
    produtos[cod] = {'nome': nome, 'categoria': cat, 'preco': preco, 'quantidade': qtd}
    print("Produto cadastrado com sucesso!")

def buscar_produto(produtos):
    """
    Busca um produto por código ou nome. (READ)
    Entrada: produtos (dict)
    Saída: Nenhuma.
    """
    termo = input("Digite o código ou nome do produto: ").strip().lower()
    encontrou = False
    
    for cod, p in produtos.items():
        # Manipulação de strings (.lower()) para busca case-insensitive
        if termo == cod.lower() or termo in p['nome'].lower():
            print(f"[{cod}] {p['nome']} | Categoria: {p['categoria']} | R$ {p['preco']:.2f} | Estoque: {p['quantidade']}")
            encontrou = True
            
    if not encontrou:
        print("Nenhum produto encontrado com esse termo.")

def listar_categorias(produtos):
    """
    Utiliza a estrutura Set para listar categorias únicas disponíveis.
    Entrada: produtos (dict)
    Saída: Nenhuma.
    """
    # Compreensão de conjunto (SET) para evitar categorias duplicadas
    categorias = {p['categoria'] for p in produtos.values()}
    print("\nCategorias disponíveis na Sempre Viva Flores:")
    for c in categorias:
        print(f"- {c}")
    print()

def imprimir_ordenado_nome(produtos):
    """
    Imprime os produtos ordenados alfabeticamente pelo nome. (READ)
    Entrada: produtos (dict)
    Saída: Nenhuma.
    """
    # Transformando valores do dicionário em uma LISTA para ordenar
    lista_produtos = list(produtos.items())
    
    # Função lambda para ordenar pelo nome (índice 1 é o dict do produto, acessamos 'nome')
    lista_produtos.sort(key=lambda item: item[1]['nome'].lower())
    
    print("\n--- PRODUTOS ORDENADOS POR NOME ---")
    for cod, p in lista_produtos:
        print(f"{p['nome']:<30} | Cód: {cod:<5} | R$ {p['preco']:.2f}")
    print("-" * 50)

def imprimir_ordenado_preco(produtos):
    """
    Imprime os produtos ordenados do mais barato ao mais caro. (READ)
    Entrada: produtos (dict)
    Saída: Nenhuma.
    """
    lista_produtos = list(produtos.items())
    lista_produtos.sort(key=lambda item: item[1]['preco'])
    
    print("\n--- PRODUTOS ORDENADOS POR PREÇO ---")
    for cod, p in lista_produtos:
        print(f"R$ {p['preco']:<7.2f} | {p['nome']:<30} | Cód: {cod}")
    print("-" * 50)

def atualizar_produto(produtos):
    """
    Atualiza preço e estoque de um produto existente. (UPDATE)
    Entrada: produtos (dict)
    Saída: Nenhuma.
    """
    cod = input("Digite o código do produto a atualizar: ").strip()
    if cod not in produtos:
        print("Erro: Produto não encontrado.")
        return
    
    novo_preco = float(input("Novo preço: "))
    nova_qtd = int(input("Nova quantidade em estoque: "))
    
    produtos[cod]['preco'] = novo_preco
    produtos[cod]['quantidade'] = nova_qtd
    print("Produto atualizado com sucesso!")

def deletar_produto(produtos):
    """
    Remove um produto do catálogo. (DELETE)
    Entrada: produtos (dict)
    Saída: Nenhuma.
    """
    cod = input("Digite o código do produto a ser deletado: ").strip()
    if cod not in produtos:
        print("Erro: Produto não encontrado.")
        return
    
    del produtos[cod]
    print("Produto deletado com sucesso!")

# ==========================================
# FLUXO PRINCIPAL E MENUS
# ==========================================

def fazer_login(usuarios):
    """
    Solicita credenciais e valida o login.
    Entrada: usuarios (dict)
    Saída: string representando o papel do usuário ou None se falhar.
    """
    print("\nBem-vindo ao Sistema Sempre Viva Flores!")
    tentativas = 0
    # Estrutura de repetição (while)
    while tentativas < 3:
        user = input("Username: ").strip().lower()
        senha = input("Senha: ").strip()
        
        # Estrutura condicional (if/elif/else)
        if user in usuarios and usuarios[user][0] == senha:
            print(f"\nLogin bem sucedido! Bem-vindo(a), {user.capitalize()}.")
            return usuarios[user][1]  # Retorna o papel (gerente/vendedor)
        else:
            print("Usuário ou senha incorretos.\n")
            tentativas += 1
            
    print("Número máximo de tentativas atingido. Encerrando.")
    return None

def menu_principal():
    """
    Função principal que orquestra a execução do programa.
    """
    ARQ_USERS = 'usuarios.txt'
    ARQ_PRODS = 'produtos.txt'
    
    # Carregando dados para as estruturas de memória
    usuarios = carregar_usuarios(ARQ_USERS)
    produtos = carregar_produtos(ARQ_PRODS)
    
    papel_logado = fazer_login(usuarios)
    if not papel_logado:
        return

    rodando = True
    while rodando:
        print("\n" + "="*30)
        print("MENU PRINCIPAL - Sempre Viva Flores")
        print("="*30)
        
        # O Gerente vê todas as opções, Vendedor vê um menu reduzido
        if papel_logado == 'gerente':
            print("1. Gerenciar Usuários (CRUD)")
            print("2. Gerenciar Produtos (CRUD Completo)")
            print("3. Buscar Produto")
            print("4. Relatórios (Listar por Nome/Preço/Categorias)")
            print("0. Sair")
            
            opcao = input("Escolha uma opção: ").strip()
            
            if opcao == '1':
                print("\n-- Menu Usuários --")
                print("a. Criar | b. Listar | c. Atualizar | d. Deletar")
                sub = input("Opção: ").strip().lower()
                if sub == 'a': criar_usuario(usuarios)
                elif sub == 'b': listar_usuarios(usuarios)
                elif sub == 'c': atualizar_usuario(usuarios)
                elif sub == 'd': deletar_usuario(usuarios)
                salvar_usuarios(ARQ_USERS, usuarios)
                
            elif opcao == '2':
                print("\n-- Menu Produtos --")
                print("a. Cadastrar | b. Atualizar | c. Deletar")
                sub = input("Opção: ").strip().lower()
                if sub == 'a': cadastrar_produto(produtos)
                elif sub == 'b': atualizar_produto(produtos)
                elif sub == 'c': deletar_produto(produtos)
                salvar_produtos(ARQ_PRODS, produtos)
                
            elif opcao == '3':
                buscar_produto(produtos)
                
            elif opcao == '4':
                print("\n-- Relatórios --")
                print("a. Ordenado por Nome | b. Ordenado por Preço | c. Ver Categorias")
                sub = input("Opção: ").strip().lower()
                if sub == 'a': imprimir_ordenado_nome(produtos)
                elif sub == 'b': imprimir_ordenado_preco(produtos)
                elif sub == 'c': listar_categorias(produtos)
                
            elif opcao == '0':
                rodando = False
                
        elif papel_logado == 'vendedor':
            # Vendedores possuem funcionalidades restritas (Sem UPDATE/DELETE e sem acesso a Usuários)
            print("1. Buscar Produto")
            print("2. Listar Produtos (Por Nome)")
            print("3. Listar Produtos (Por Preço)")
            print("4. Ver Categorias Disponíveis")
            print("0. Sair")
            
            opcao = input("Escolha uma opção: ").strip()
            
            if opcao == '1':
                buscar_produto(produtos)
            elif opcao == '2':
                imprimir_ordenado_nome(produtos)
            elif opcao == '3':
                imprimir_ordenado_preco(produtos)
            elif opcao == '4':
                listar_categorias(produtos)
            elif opcao == '0':
                rodando = False

    print("\nSalvando dados...")
    salvar_usuarios(ARQ_USERS, usuarios)
    salvar_produtos(ARQ_PRODS, produtos)
    print("Sistema encerrado. Até logo!")

# Ponto de entrada do script
if __name__ == "__main__":
    menu_principal()