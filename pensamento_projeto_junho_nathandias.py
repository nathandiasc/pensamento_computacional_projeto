"""
Um Bloco de Comentários.
Para explicar o que o código faz ou deixar anotações para o programador.

>> Projeto Barbearia

> PO (Product Owner)
Como dono da barbearia: Quero um sistema de vendas para minha barbearia,
para que eu possa controlar os serviços e produtos vendidos.

> QA
Como cliente: Quero um sistema de vendas para minha barbearia,
para que eu possa adquirir serviços e produtos de forma rápida e fácil.

> Tech
Como programador: Quero desenvolver um sistema de vendas para minha barbearia,
para que o software seja eficiente e funcional.

> Dev
Como desenvolvedor: Quero implementar todas as funcionalidades necessárias
para atender as necessidades da barbearia e dos clientes.

> UX
Como designer: Quero criar uma interface simples e intuitiva,
facilitando o uso do sistema.

> IA
Como analista de dados: Quero coletar informações sobre vendas,
serviços e produtos para gerar relatórios e melhorar as estratégias da empresa.


Ciclo de vida do projeto

1. Planejamento
Definir os requisitos do sistema e as necessidades da barbearia.

2. Análise
Analisar os requisitos e criar o modelo do sistema.

3. Desenvolvimento
Implementar todas as funcionalidades.

4. Testes
Garantir que o sistema funcione corretamente.

5. Implantação
Disponibilizar o sistema para uso.

6. Manutenção
Corrigir erros e adicionar melhorias.


>> Criar um aplicativo em CLI (Command Line Interface).

>> Futuramente criar uma GUI (Graphical User Interface).
"""

# ==========================
# Cadastro inicial dos produtos
# ==========================

# Produto 1
p1_nome = "Pomada Modeladora"
p1_estoque = 50
p1_preco = 29.90
p1_validade = "10/12/2027"
p1_descricao = "Pomada para modelar cabelos com efeito fosco."

# Produto 2
p2_nome = "Óleo para Barba"
p2_estoque = 30
p2_preco = 39.90
p2_validade = "15/11/2027"
p2_descricao = "Óleo hidratante para barba."

# Produto 3
p3_nome = "Shampoo Masculino"
p3_estoque = 40
p3_preco = 24.90
p3_validade = "20/10/2027"
p3_descricao = "Shampoo masculino para limpeza profunda."

# ==========================
# Sistema
# ==========================

while True:

    print("-" * 50)
    print("Bem-vindo ao Sistema de Vendas - Barbearia!\n")

    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Realizar venda")
    print("0 - Sair")

    print("\n----------------------------------------\n")

    opcao = input("Digite a opção desejada: ")

    # ==========================
    # Cadastro
    # ==========================

    if opcao == "1":

        print("\nCadastrando produto...\n")

        if p1_nome == "":
            p1_nome = input("Digite o nome do produto: ")
            p1_estoque = int(input("Digite o estoque: "))
            p1_preco = float(input("Digite o preço: "))
            p1_validade = input("Digite a validade: ")
            p1_descricao = input("Digite a descrição: ")

            print(f'\n🎉 Produto "{p1_nome}" cadastrado na vaga 1!')

        elif p2_nome == "":
            p2_nome = input("Digite o nome do produto: ")
            p2_estoque = int(input("Digite o estoque: "))
            p2_preco = float(input("Digite o preço: "))
            p2_validade = input("Digite a validade: ")
            p2_descricao = input("Digite a descrição: ")

            print(f'\n🎉 Produto "{p2_nome}" cadastrado na vaga 2!')

        elif p3_nome == "":
            p3_nome = input("Digite o nome do produto: ")
            p3_estoque = int(input("Digite o estoque: "))
            p3_preco = float(input("Digite o preço: "))
            p3_validade = input("Digite a validade: ")
            p3_descricao = input("Digite a descrição: ")

            print(f'\n🎉 Produto "{p3_nome}" cadastrado na vaga 3!')

        else:
            print("❌ Sistema cheio! Limite de 3 produtos atingido.")

    # ==========================
    # Listagem
    # ==========================

    elif opcao == "2":

        print("\nListando produtos...\n")

        if p1_nome == "" and p2_nome == "" and p3_nome == "":
            print("Nenhum produto cadastrado.")

        else:

            if p1_nome != "":
                print(f"Nome: {p1_nome}")
                print(f"Preço: R$ {p1_preco:.2f}")
                print(f"Estoque: {p1_estoque}")
                print(f"Validade: {p1_validade}")
                print(f"Descrição: {p1_descricao}")
                print("✂️" * 30)

            if p2_nome != "":
                print(f"Nome: {p2_nome}")
                print(f"Preço: R$ {p2_preco:.2f}")
                print(f"Estoque: {p2_estoque}")
                print(f"Validade: {p2_validade}")
                print(f"Descrição: {p2_descricao}")
                print("✂️" * 30)

            if p3_nome != "":
                print(f"Nome: {p3_nome}")
                print(f"Preço: R$ {p3_preco:.2f}")
                print(f"Estoque: {p3_estoque}")
                print(f"Validade: {p3_validade}")
                print(f"Descrição: {p3_descricao}")
                print("✂️" * 30)

    # ==========================
    # Venda
    # ==========================

    elif opcao == "3":

        print("\nRealizando venda...\n")

        if p1_nome == "" and p2_nome == "" and p3_nome == "":
            print("Não há produtos cadastrados.")

        else:

            nome_venda = input("Digite o nome do produto: ")

            if nome_venda.lower() == p1_nome.lower() and p1_nome != "":

                qtd = int(input("Quantidade: "))

                if qtd <= p1_estoque:

                    p1_estoque -= qtd

                    total = qtd * p1_preco

                    print(f"\n✅ Venda realizada!")
                    print(f"Total: R$ {total:.2f}")
                    print(f"Estoque atual: {p1_estoque}")

                else:
                    print("❌ Estoque insuficiente!")

            elif nome_venda.lower() == p2_nome.lower() and p2_nome != "":

                qtd = int(input("Quantidade: "))

                if qtd <= p2_estoque:

                    p2_estoque -= qtd

                    total = qtd * p2_preco

                    print(f"\n✅ Venda realizada!")
                    print(f"Total: R$ {total:.2f}")
                    print(f"Estoque atual: {p2_estoque}")

                else:
                    print("❌ Estoque insuficiente!")

            elif nome_venda.lower() == p3_nome.lower() and p3_nome != "":

                qtd = int(input("Quantidade: "))

                if qtd <= p3_estoque:

                    p3_estoque -= qtd

                    total = qtd * p3_preco

                    print(f"\n✅ Venda realizada!")
                    print(f"Total: R$ {total:.2f}")
                    print(f"Estoque atual: {p3_estoque}")

                else:
                    print("❌ Estoque insuficiente!")

            else:
                print("❌ Produto não encontrado!")

    # ==========================
    # Sair
    # ==========================

    elif opcao == "0":

        print("Encerrando o sistema...")
        break

    else:

        print("❌ Opção inválida!")