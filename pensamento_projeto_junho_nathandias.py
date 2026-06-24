'''
Um bloco de Comentarios
Para explicar o que o código faz, ou para deixar anotações para o programador.
>>projeto barbearia:

>PO (Como dono do negocio: Quero um sistema de agendamento de horários para cortar o cabelo, fazer a barba e
sombrancelha de meus clientes, diferenciando cada um dos pedidos e armazenando seus dados.)

>QA (Como cliente: Quero um sistema de agendamento de horários, para que eu possa agendar meus horários
disponíveis de forma rápida e fácil)
 
 >Tech (Como programador: Quero um sistema de agendamento de horários para minha barbearia, para que eu possa
 desenvolver um software eficiente e funcional para o negócio.)
 
 >Dev (Como programador: Quero um sistema de agendamento de horários para minha barbearia, para que eu possa
 implementar as funcionalidades necessárias para atender as necessidades do negócio e dos clientes.)

 >UX (Como designer de experiência do usuário: Quero um sistema de agendamento de horários para minha barbearia,
 para que eu possa criar uma interface intuitiva e agradável para os usuários, garantindo uma experiência de
 agendamento satisfatório.)

 >IA (Como analista de dados: Quero um sistema de agendamento de horários para minha barbearia, para que eu possa
 coletar e analisar os dados armazenados, ajudando a identificar um padrão de cada cliente e otimizar as estratégias de marketing.)

 Ciclo de vida do projeto:
1. Planejamento: Definir os requisitos do sistema, identificar as necessidades do negócio e dos clientes, 
e criar um plano de desenvolvimento.
2. Análise: Analisar os requisitos e criar um modelo de dados e um design de sistema.
3. Desenvolvimento: Escrever o código para implementar as funcionalidades do sistema.
4. Testes: Testar o sistema para garantir que ele funcione corretamente e atenda aos requisitos.
5. Implantação: Implantar o sistema em um ambiente de produção e garantir que ele esteja funcionando 
corretamente.
6. Manutenção: Realizar manutenção contínua para corrigir bugs, adicionar novas funcionalidades e garantir 
que o sistema continue atendendo às necessidades do negócio e dos clientes.

>>Criar um aplicativo, sistema em CLI - Command Line Interface, ou seja, um sistema que funcione no terminal, sem interface gráfica.
>>Complementar e implementar o app / sistema em GUI - Graphical User Interface, ou seja, um sistema com interface gráfica, 
para que os usuários possam interagir de forma mais intuitiva e agradável.

'''

# Inicializando as variáveis para o Serviço 1 (vazio)
p1_nome = "corte de cabelo"
p1_preco = "45.00"
p1_descricao = "Corte de cabelo, para mudar seu visual e te deixar bem consigo mesmo"
p1_nomebarbeiro = "Nathan"
p1_produto = "Tesouras, Maquininhas, Lâminas, Pentes"

# Inicializando as  variáveis para o Serviço 2 (vazio)
p2_nome = "progressiva"
p2_preco = "130.00"
p2_descricao = "É um procedimento químico que altera a estrutura capilar para deixar os fios mais lisos, soltos e sem frizz."
p2_nomebarbeiro = "Clara"
p2_produto = "Shampo antirresíduo, Ativo alisante, Secador, Chapinha, Máscara de tratamento pós-química"

# Inicializando as variáveis para o Serviço 3 (vazio)
p3_nome = "Pintura"
p3_preco = "100.00"
p3_descricao = "Envolve um processo completo de pigmentação capilar."
p3_nomebarbeiro = "Lúcia"
p3_produto = "Tintas permanentes e Tonalizantes, Água Oxigenada, Pó Descolorante, Cumbuca e Pincel, Escovinha de Disfarce"

# Inicializando as variáveis para o Serviço 4 (vazio)
p4_nome = "Barba"
p4_preco = "30.00"
p4_descricao = "Barba, para mudar seu visual e te deixar bem consigo mesmo"
p4_nomebarbeiro = "Pedro"
p4_produto = "Tesouras, Maquininhas, Lâminas, Pentes"

# Inicializando as variáveis para o Serviço 5 (vazio)
p5_nome = "sobrancelha"
p5_preco = "15.00"
p5_descricao = "Sobrancelha, para mudar seu visual e te deixar bem consigo mesmo"
p5_nomebarbeiro = "Bianca"
p5_produto = "Lâminas, Mini pentes, Maquininha"

# Isso é um comentário de linha única.


elif opcao == '3':
        print('Realizando venda...')

        if p1_nome == "" and p2_nome == "" and p3_nome == "":
            print(f'Não há produtos cadastrados para realizar vendas.')
        else:
            nome_venda = input('Digite o nome do produto que deseja vender: ')
            
            # Testamos o nome digitado contra o Produto 1
            if nome_venda.lower() == p1_nome.lower() and p1_nome != "":
                qtd_venda = int(input(f"Quantas unidades de '{p1_nome}' deseja vender? "))
                if qtd_venda <= p1_estoque:
                    p1_estoque -= qtd_venda
                    total = qtd_venda * p1_preco
                    print(f'\n✅ Venda realizada! Total: R$ {total:.2f}')
                    print(f'Estoque atual de {p1_nome}: {p1_estoque} unidades.')
                else:
                    print(f'❌ Estoque insuficiente! Temos apenas {p1_estoque}.')
            
            # Testamos contra o Produto 2
            elif nome_venda.lower() == p2_nome.lower() and p2_nome != "":
                qtd_venda = int(input(f"Quantas unidades de '{p2_nome}' deseja vender? "))
                if qtd_venda <= p2_estoque:
                    p2_estoque -= qtd_venda
                    total = qtd_venda * p2_preco
                    print(f'\n✅ Venda realizada! Total: R$ {total:.2f}')
                    print(f'Estoque atual de {p2_nome}: {p2_estoque} unidades.')
                else:
                    print(f'❌ Estoque insuficiente! Temos apenas {p2_estoque}.')
                    
            # Testamos contra o Produto 3
            elif nome_venda.lower() == p3_nome.lower() and p3_nome != "":
                qtd_venda = int(input(f"Quantas unidades de '{p3_nome}' deseja vender? "))
                if qtd_venda <= p3_estoque:
                    p3_estoque -= qtd_venda
                    total = qtd_venda * p3_preco
                    print(f'\n✅ Venda realizada! Total: R$ {total:.2f}')
                    print(f'Estoque atual de {p3_nome}: {p3_estoque} unidades.')
                else:
                    print(f'❌ Estoque insuficiente! Temos apenas {p3_estoque}.')
            
            else:
                print('🔥 Erro: Produto não encontrado!')

    elif opcao == '0':
        print('Saindo...')
        break
    else:
        print('Opção inválida!')





print('\n----------------------------------\n')
print('Bem-vindo ao projeto de desenvolvimento de um sistema de agendamentos de horários para uma barbearia!\n')
print('1 - Selecionar sua necessidade')
print('2 - Escolher seu melhor horário')
print('3 - Realizar agendamento')
print('0 - sair')
print('\n--------------------------------------------------\n')

opcao = input('Digite a opção desejada:')

~print('\n----------------------------------\n')
if opcao == '1':
    print('Opção 1 - Selecionar sua necessidade')
elif opcao == '2':
    print('Opção 2 - Escolher seu melhor horário')
elif opcao == '3':
    print('Opção 3 - Realizar agendamento')
elif opcao == '0':
    print ('Opção 0 - sair')
    # break

else:
    print('Opção inválida')