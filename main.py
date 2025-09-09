


import os
from biblioteca import *

# Instânciação de dados simulados ==============================================================

contatos_emergencia = ["Mãe", "Pai", "Vizinho Silva"]
guias = [
    {"titulo": "Como agir durante um alagamento", "conteudo": "Evite áreas alagadas, desligue a energia elétrica e procure abrigo em locais elevados. Mantenha documentos e objetos importantes em sacos plásticos"},
    {"titulo": "Prevenção contra incêndios residenciais", "conteudo": "Não sobrecarregue tomadas, mantenha velas longe de objetos inflamáveis e tenha um extintor de incêndio por perto. Em caso de fumaça, mantenha-se próximo ao chão"},
    {"titulo": "O que fazer após um terremoto", "conteudo": "Após o tremor, verifique danos estruturais. Evite elevadores, desligue o gás e saia para um local aberto. Sintonize rádios locais para atualizações"}
]
areas_risco_simuladas = ["Marginal Tietê – enchente deixa carros submersos", "Parque Ibirapuera – árvores caídas após tempestade", "Estação da Luz – trem descarrila após tremor", "Rodovia dos Imigrantes – deslizamento de terra bloqueia pista", "Faria Lima – alagamento invade escritórios"]
pedidos_ajuda = ["Ajuda com comidas", "Precisa lugar para dormir"]
ofertas_ajuda = ["Posso doar alimentos", "Ofereço local seguro"]

contatos = list(contatos_emergencia) 
guias_disp = list(guias)
areas_risco = list(areas_risco_simuladas)
pedidos_atuais = list(pedidos_ajuda)
ofertas_atuais = list(ofertas_ajuda)

#  para armazenar a localização do usuário
localizacao_usuario = None

# Menu Principal ===============================================================================

while True:
    os.system("cls" if os.name == 'nt' else 'clear')
    print("==================================================================")
    print(" Bem-vindo ao Sistema de Apoio Comunitário e Pessoal!")
    print("==================================================================\n")
    print("Escolha uma opção:")
    print("  1. Compartilhar Localização")
    print("  2. Mapear Rota Segura")
    print("  3. Apoio Psicológico")
    print("  4. Verificar Riscos na Área")
    print("  5. Monitorar Saúde (Simulado)")
    print("  6. Guias Educativos")
    print("  7. Ajuda Comunitária")
    print("  0. Sair")
    print("\n==================================================================")

    
    escolha = validar_entrada_numerica("Digite o número da opção desejada (0-7): ", 0, 7)

    
    if escolha in [1, 4] and localizacao_usuario is None:
        while True:
            print("\n------------------------------------------------------------------")
            local_input = input("Por favor, informe sua localização atual (ex: Rua, Número, Bairro): ")
            if local_input.strip():
                localizacao_usuario = local_input.strip()
                print("Localização salva!")
                print("------------------------------------------------------------------")
                input("Pressione Enter para continuar...") 
                break
            else:
                print("Localização não pode ser vazia. Por favor, tente novamente.")
    
    
    pausar_antes_de_voltar = True

    if escolha == 1:
        os.system("cls" if os.name == 'nt' else 'clear')
        
        resultado = compartilhar_localizacao(contatos, localizacao_usuario)
        if resultado and resultado.get("voltar"): 
            pausar_antes_de_voltar = False 
            continue 
        

    elif escolha == 2:
        os.system("cls" if os.name == 'nt' else 'clear')
        resultado = mapear_rota(areas_risco) 
        if resultado and resultado.get("voltar"): 
            pausar_antes_de_voltar = False
            continue
       

    elif escolha == 3:
        os.system("cls" if os.name == 'nt' else 'clear')
        resultado = apoio_psicologico()
        if resultado and resultado.get("voltar"):
            pausar_antes_de_voltar = False
            continue
        

    elif escolha == 4:
        os.system("cls" if os.name == 'nt' else 'clear')
        
        avaliacao_risco = prever_risco_ia(localizacao_usuario, areas_risco)
        

    elif escolha == 5:
        os.system("cls" if os.name == 'nt' else 'clear')
        
        dados_saude = monitorar_saude_camera()
        

    elif escolha == 6:
        os.system("cls" if os.name == 'nt' else 'clear')
        resultado = guias_educativos(guias_disp)
        if resultado and resultado.get("voltar"):
            pausar_antes_de_voltar = False
            continue
        

    elif escolha == 7:
        os.system("cls" if os.name == 'nt' else 'clear')
        
        
        resultado_comunidade = ajuda_comunitaria(pedidos_atuais, ofertas_atuais)
        
        pedidos_atuais = resultado_comunidade.get("pedidos_atualizados", pedidos_atuais)
        ofertas_atuais = resultado_comunidade.get("ofertas_atualizadas", ofertas_atuais)
       
        pausar_antes_de_voltar = False 
        continue 

    elif escolha == 0:
        print("\nSaindo do sistema. Até logo!")
        break 

    
    if pausar_antes_de_voltar:
        print("\n==================================================================")
        input("Pressione Enter para voltar ao menu principal...")


