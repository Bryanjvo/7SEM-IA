import numpy as np

#Parte 1

# Gerando os dados
# Fator E: Tempo investido nos livros (0 a 20)
fator_E = np.random.randint(0, 21, 10)

# Fator F: Dias ausentes (0 a 15)
fator_F = np.random.randint(0, 16, 10)

alunos = []

for i in range(10):
    aluno = {
        "nome": f"Aluno {i+1}",
        "Fator E": int(fator_E[i]),
        "Fator F": int(fator_F[i])
    }
    alunos.append(aluno)

# Exibindo
for aluno in alunos:
    print(aluno)

# Exibindo os dados gerados
print("Tempo investido nos livros (Fator E):", fator_E)
print("Dias ausentes (Fator F):", fator_F)

# Calculando média e desvio padrão do tempo de estudo
media_tempo = np.mean(fator_E)
desvio_padrao_tempo = np.std(fator_E)

print("\nMédia de tempo investido:", media_tempo)
print("Desvio padrão do tempo de estudo:", desvio_padrao_tempo)

#Parte 2

for i in range(10):
    alunos[i]["IAp"] = (alunos[i]["Fator E"] * 0.6) - (alunos[i]["Fator F"] * 0.4)

for aluno in alunos:
    print(aluno)

print ("-----------------------------")
print ("Parte 3")
#Parte 3
for i in range(10):
    if (alunos[i]["IAp"] >= 7):
        alunos[i]["Diagnostico"] = "Alta Chance de Aprovação"
    elif (alunos[i]["IAp"] < 7 or alunos[i]["IAp"] >= 5):
        alunos[i]["Diagnostico"] = "Risco Moderado de Reprovação"
    elif (alunos[i]["IAp"] < 5):
        alunos[i]["Diagnostico"] = "Intervenção Imediata"

for aluno in alunos:
    print(aluno)
    



