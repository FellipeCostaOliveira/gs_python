

import os

#Valida se a entrada do usuario é um número dentro de um intervalo ============
def validar_entrada_numerica_com_voltar(prompt: str, min_val: int, max_val: int) -> int:
    
    while True:
        entrada = input(prompt)
        if entrada == '0':
            return 0
        if entrada.isdigit():
            numero = int(entrada)
            if min_val <= numero <= max_val:
                return numero
            else:
                print(f"Opção inválida. Por favor, insira um número entre {min_val} e {max_val}, ou 0 para voltar.")
        else:
            print(f"Entrada inválida. Por favor, insira um número entre {min_val} e {max_val}, ou 0 para voltar.")


def validar_entrada_numerica(prompt: str, min_val: int, max_val: int) -> int:
    while True:
        entrada = input(prompt)
        if entrada.isdigit():
            numero = int(entrada)
            if min_val <= numero <= max_val:
                return numero
            else:
                print(f"Opção inválida. Por favor, insira um número entre {min_val} e {max_val}")
        else:
            print("Entrada inválida. Por favor, insira um número")

# Formata lista ================================================================

def formatar_lista_opcoes(lista: list, adicionar_voltar: bool = False) -> str:
    """Formata uma lista para exibição numerada, opcionalmente adicionando '0. Voltar'."""
    texto_opcoes = ""
    for i, item in enumerate(lista):
        if isinstance(item, dict) and 'titulo' in item:
            texto_opcoes += f"{i + 1}. {item['titulo']}\n"
        else:
            texto_opcoes += f"{i + 1}. {item}\n"
    if adicionar_voltar:
        texto_opcoes += "0. Voltar\n" 
    return texto_opcoes.strip()

# Simula o compartilhamento de localização

def compartilhar_localizacao(contatos: list, localizacao_usuario: str) -> dict:
    """Permite compartilhar a localização informada com contatos ou voltar."""
    print("=================== Compartilhamento de Localização ===================\n")
    
    print(f"Sua localização atual informada: {localizacao_usuario}") 
    print("\nContatos de emergência disponíveis:")
    
    print(formatar_lista_opcoes(contatos))
    print(f"{len(contatos) + 1}. Compartilhar com TODOS")
    print("0. Voltar") 

   
    escolha = validar_entrada_numerica_com_voltar(
        f"----------------------------------------------------------------\nEscolha o número do contato (1-{len(contatos)}), {len(contatos) + 1} para TODOS, ou 0 para Voltar: ",
        1, len(contatos) + 1 
    )

    if escolha == 0:
        print("Voltando ao menu principal...")
        return {"voltar": True} 

    if escolha <= len(contatos):
        contato_escolhido = contatos[escolha - 1]
        
        resultado = f"Localização '{localizacao_usuario}' compartilhada com {contato_escolhido}"
    else: 
        resultado = f"Localização '{localizacao_usuario}' compartilhada com TODOS ({len(contatos)} contatos)"

    print("================================================================")
    print(resultado)
    return {"voltar": False, "resultado": resultado} 

# Simula o mapeamento de rotas, recebendo destino e áreas de risco =============
def mapear_rota(areas_risco: list) -> dict:
    """Pede destino e mapeia rota, permitindo voltar."""
    print("=================== Mapeamento de Rotas ===================\n")
    destino = input("Digite o destino desejado (ou '0' para voltar): ")

    if destino == '0':
        print("Voltando ao menu principal...")
        return {"voltar": True}

    if not destino:
        print("----------------------------------------------------------------")
        print("Destino não pode ser vazio.")
        return {"voltar": False, "resultado": "Destino vazio."} 

    print(f"Calculando a rota mais segura para {destino}...")
    
    rota_simulada = f"Rota para {destino}:\n1. Siga pela Rua Principal;\n2. Vire à direita na Avenida Central."

    # Simula verificação de risco na rota========================================
    risco_encontrado = False
    for area in areas_risco:
        
        if area.split(' – ')[0].lower() in destino.lower() or "marginal tietê" in destino.lower():
            risco_encontrado = True
            rota_simulada += f"\n\nAtenção: Rota pode passar perto de '{area}'. \nRecalculando para desviar..."
            rota_simulada += "\nNova rota sugerida: Use a Rua Segura como alternativa."
            break

    if not risco_encontrado:
        rota_simulada += "\n----------------------------------------------------------------"
        rota_simulada += "\nAnálise preliminar: Rota parece segura."

    print("================================================================")
    print(rota_simulada)
    return {"voltar": False, "resultado": rota_simulada}

# Simula o acesso a apoio psicológico, retornando o recurso acessado ===========
def apoio_psicologico() -> dict:
    """Oferece opções de apoio psicológico ou permite voltar."""
    recursos = [
        "Conversar com um voluntário treinado (simulado)",
        "Acessar artigos sobre bem-estar emocional",
        "Exercícios de respiração guiada (texto)"
    ]
    print("=================== Apoio Psicológico ===================\n")
    print("Lembre-se, você não está sozinho(a). Recursos disponíveis:")
   
    print(formatar_lista_opcoes(recursos, adicionar_voltar=True))

   
    opcao_apoio = validar_entrada_numerica_com_voltar(
        f"----------------------------------------------------------------\nEscolha uma opção (1-{len(recursos)}), ou 0 para Voltar: ",
        1, len(recursos)
    )

    if opcao_apoio == 0:
        print("Voltando ao menu principal...")
        return {"voltar": True}

    resultado = ""
    if opcao_apoio == 1:
        resultado = "Conectando com um voluntário... Olá! Como posso ajudar hoje?"
    elif opcao_apoio == 2:
        resultado = "Artigo: '5 dicas para gerenciar a ansiedade no dia a dia'."
    elif opcao_apoio == 3:
        resultado = "Exercício: Inspire profundamente contando até 4, segure por 4, expire por 6. Repita."

    print("================================================================")
    print(resultado)
    return {"voltar": False, "resultado": resultado}

# Simula a previsão de áreas de risco com IA, recebendo local e lista de riscos =

def prever_risco_ia(local_usuario: str, areas_risco: list) -> str:
    """Analisa riscos na localização informada pelo usuário."""
    print("=================== Verificar Riscos na Área ===================\n")
    print(f"Analisando riscos na área próxima a '{local_usuario}'...")

    risco_imediato = False
    resultado = f"Análise para '{local_usuario}':\n"
    
    local_usuario_lower = local_usuario.lower()
    for area in areas_risco:
        nome_area_risco = area.split(' – ')[0].lower()
        if nome_area_risco in local_usuario_lower:
            risco_imediato = True
            resultado += f"\n>> Atenção: Sua localização informada está em ou muito próxima de uma área com histórico de incidentes ('{area.split(' – ')[0]}'). Recomenda-se cautela extra."
        
    if not risco_imediato:
        resultado += "\n>> Análise preliminar: Nenhuma área de risco conhecida coincide diretamente com sua localização informada."

    print(resultado)
    print(f"\nÁreas com alertas conhecidos na cidade (para referência):")
    for area in areas_risco:
        print(f"- {area}")
    print("----------------------------------------------------------------")
    
    return resultado 

# Simula o monitoramento de saúde pela câmera ===================================

def monitorar_saude_camera() -> dict:
    print("=================== Monitoramento de Saúde ===================\n")
    print("Esta função simula a análise de sinais vitais pela câmera.")
    print("Posicione o rosto na câmera (simulação)...")

    batimentos = 77
    nivel_estresse = "Baixo"
    resultado_msg = f"Analisando... \n+ Batimentos cardíacos simulados: {batimentos} bpm.\n+ Nível de estresse simulado: {nivel_estresse}."
    print(resultado_msg)
    print("\nLembre-se: Esta é uma simulação e não substitui um diagnóstico médico.")
    print("----------------------------------------------------------------")

    return {"batimentos_bpm": batimentos, "nivel_estresse": nivel_estresse, "mensagem": resultado_msg}

# Simula o acesso a guias educativos ============================================

def guias_educativos(lista_guias: list) -> dict:
    """Mostra guias educativos e permite voltar."""
    print("=================== Guias Educativos ===================\n")
    print("Tópicos disponíveis:")
    
    print(formatar_lista_opcoes(lista_guias, adicionar_voltar=True))
    print("----------------------------------------------------------------")

    
    topico_escolhido = validar_entrada_numerica_com_voltar(
        f"Escolha um tópico (1-{len(lista_guias)}), ou 0 para Voltar: ",
        1, len(lista_guias)
    )

    if topico_escolhido == 0:
        print("Voltando ao menu principal...")
        return {"voltar": True}

    os.system("cls" if os.name == "nt" else "clear")
    guia_selecionado = lista_guias[topico_escolhido - 1]
    print(f"\n=================== {guia_selecionado["titulo"]} ===================")
    print(guia_selecionado["conteudo"])
    print("-----------------------------------------------------------------------")
    
    return {"voltar": False, "resultado": guia_selecionado}

# Função auxiliar para verificar e remover matches em ajuda comunitária ======

def verificar_e_remover_match(item_novo, lista_pedidos, lista_ofertas, tipo_item):
    item_novo_lower = item_novo.lower().strip()
    match_encontrado = False
    if tipo_item == "pedido":
        
        oferta_para_remover_idx = -1
        for i, oferta_existente in enumerate(lista_ofertas):
            if oferta_existente.lower().strip() == item_novo_lower:
                print(f"\n--- Pedido Encontrado! ---")
                print(f"Seu pedido '{item_novo}' corresponde ao pedido existente existente '{oferta_existente}'.")
                print("Logo o pedido chegara em sua localização")
                oferta_para_remover_idx = i
                match_encontrado = True
                break
        if oferta_para_remover_idx != -1:
            lista_ofertas.pop(oferta_para_remover_idx)
            return f"Pedido '{item_novo}' correspondido e removido com oferta."
        else:
            lista_pedidos.append(item_novo)
            print(f"Seu pedido '{item_novo}' foi postado para a comunidade próxima.")
            return f"Pedido '{item_novo}' postado."

    elif tipo_item == "oferta":
        
        pedido_para_remover_idx = -1
        for i, pedido_existente in enumerate(lista_pedidos):
            if pedido_existente.lower().strip() == item_novo_lower:
                print(f"\n--- Match Encontrado! ---")
                print(f"Sua oferta '{item_novo}' corresponde ao pedido existente '{pedido_existente}'.")
                print("Ambos foram removidos do painel.")
                pedido_para_remover_idx = i
                match_encontrado = True
                break
        if pedido_para_remover_idx != -1:
            lista_pedidos.pop(pedido_para_remover_idx)
            return f"Oferta {item_novo} correspondida e removida com pedido."
        else:
            lista_ofertas.append(item_novo)
            print(f"Sua oferta '{item_novo}' foi postada para a comunidade próxima.")
            return f"Oferta '{item_novo}' postada."

    return "Erro interno: Tipo de item inválido." 

# Simula a ajuda comunitária ====================================================

def ajuda_comunitaria(pedidos: list, ofertas: list) -> dict:
    """Gerencia pedidos e ofertas de ajuda, permitindo voltar."""
    while True: 
        os.system("cls" if os.name == 'nt' else 'clear')
        print("=================== Ajuda Comunitária ===================\n")
        print("Conectando pessoas na sua vizinhança")
        print("1. Pedir ajuda")
        print("2. Oferecer ajuda")
        print("3. Ver pedidos/ofertas próximos")
        print("0. Voltar ao Menu Principal") 
        print("----------------------------------------------------------------")

        opcao_comunidade = validar_entrada_numerica_com_voltar("Escolha uma opção (0-3): ", 1, 3)

        status_msg = ""

        if opcao_comunidade == 0:
            status_msg = "Voltando ao menu principal."
            print(status_msg)
            print("----------------------------------------------------------------")
            
            return {"status": status_msg, "pedidos_atualizados": pedidos, "ofertas_atualizadas": ofertas, "voltar_principal": True}

        elif opcao_comunidade == 1:
            os.system("cls" if os.name == 'nt' else 'clear')
            print("=================== Pedir Ajuda ===================\n")
            pedido = input("Descreva seu pedido de ajuda (ou digite '0' para voltar ao menu anterior): ")
            if pedido == '0':
                continue 
            elif pedido:
                status_msg = verificar_e_remover_match(pedido, pedidos, ofertas, 'pedido')
            else:
                print("Pedido não pode ser vazio.")
                status_msg = "Pedido vazio."
            print("----------------------------------------------------------------")
            input("Pressione Enter para continuar...") 

        elif opcao_comunidade == 2:
            os.system("cls" if os.name == 'nt' else 'clear')
            print("=================== Oferecer Ajuda ===================\n")
            oferta = input("Descreva a ajuda que você oferece (ou digite '0' para voltar ao menu anterior): ")
            if oferta == '0':
                continue 
            elif oferta:
                status_msg = verificar_e_remover_match(oferta, pedidos, ofertas, 'oferta')
            else:
                print("Oferta não pode ser vazia.")
                status_msg = "Oferta vazia"
            print("----------------------------------------------------------------")
            input("Pressione Enter para continuar...") 

        elif opcao_comunidade == 3:
            os.system("cls" if os.name == 'nt' else 'clear')
            print("=================== Painel Comunitário ===================")
            print("\n--- Pedidos Próximos ---")
            if pedidos:
                print(formatar_lista_opcoes(pedidos))
            else:
                print("Nenhum pedido de ajuda no momento")
            print("\n--- Ofertas Próximas ---")
            if ofertas:
                print(formatar_lista_opcoes(ofertas))
            else:
                print("Nenhuma oferta de ajuda no momento.")
            status_msg = "Listas de pedidos e ofertas exibida."
            print("----------------------------------------------------------------")
            input("Pressione Enter para voltar ao menu de Ajuda Comunitária...")
            continue 

