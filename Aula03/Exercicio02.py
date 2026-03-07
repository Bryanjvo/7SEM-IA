from collections import deque

# Configurações do problema
MONITORES = ['M1', 'M2', 'M3']
DOMINIO = [
    ('Lab1', 14), ('Lab1', 16),
    ('Lab2', 14), ('Lab2', 16)
]

def valido(atribuicao):
    # Regra 2: Não pode haver dois monitores na mesma sala no mesmo horário
    valores = list(atribuicao.values())
    if len(valores) != len(set(valores)):
        return False
    
    # Regra 3: M1 não pode atuar às 16h
    if 'M1' in atribuicao and atribuicao['M1'][1] == 16:
        return False
        
    # Regra 4: M3 só pode atuar no Lab2
    if 'M3' in atribuicao and atribuicao['M3'][0] != 'Lab2':
        return False
        
    return True
#Representação de estados e Função gerar estados
def gerar_proximos_estados(estado_atual):
    proximos = []
    # Identifica qual o próximo monitor a ser alocado
    proximo_monitor_idx = len(estado_atual)
    
    if proximo_monitor_idx < len(MONITORES):
        monitor = MONITORES[proximo_monitor_idx]
        for opcao in DOMINIO:
            novo_estado = estado_atual.copy()
            novo_estado[monitor] = opcao
            #Função valido
            # Só adiciona se o estado parcial for válido (Poda)
            if valido(novo_estado):
                proximos.append(novo_estado)
    return proximos

#Função de busca bfs
def busca_bfs():
    fila = deque([{}]) # Começa com atribuição vazia
    
    while fila:
        estado = fila.popleft()
        
        # Objetivo: Todos os monitores alocados
        if len(estado) == len(MONITORES):
            return estado
            
        for proximo in gerar_proximos_estados(estado):
            fila.append(proximo)
    return None

# Execução e Impressão
solucao = busca_bfs()

if solucao:
    print("--- Solução Encontrada ---")
    for monitor, local in solucao.items():
        print(f"{monitor}: {local[0]} às {local[1]}h")
else:
    print("Nenhuma solução encontrada.")