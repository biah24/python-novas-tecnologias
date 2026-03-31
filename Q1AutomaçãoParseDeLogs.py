# Lista de logs.
# Cada item da lista é uma string com:
# data, hora, tipo do log e mensagem.
logs = [
    "2023-10-01 10:00:00 INFO User 105 logged in",
    "2023-10-01 10:05:23 ERROR Database connection failed",
    "2023-10-01 10:07:00 INFO User 105 requested /home",
    "2023-10-01 10:15:00 WARNING Memory usage above 80%",
    "2023-10-01 10:20:00 ERROR Timeout on API gateway",
    "2023-10-01 10:22:00 INFO User 202 logged in"
]

# --------------------------------------------------
# PARTE 1: PEGAR APENAS OS TIPOS DE LOG
# --------------------------------------------------

# Para cada linha dentro de logs:
# 1. usamos split() para quebrar a string em partes
# 2. pegamos a posição [2], que é o tipo do log
# Exemplo:
# "2023-10-01 10:00:00 INFO User 105 logged in".split()
# vira:
# ['2023-10-01', '10:00:00', 'INFO', 'User', '105', 'logged', 'in']
# posição [2] = 'INFO'
tipos_de_log = []  # cria uma lista vazia

for linha in logs:
    partes = linha.split()     # divide a linha em pedaços
    tipo = partes[2]           # pega o terceiro elemento (INFO, ERROR, etc.)
    tipos_de_log.append(tipo)  # adiciona na lista

print(tipos_de_log)

# Remove valores duplicados transformando em set
# e depois volta para lista
sem_duplicar = list(set(tipos_de_log))     

print("Tipos encontrados sem repetir:")
print(sem_duplicar)

# --------------------------------------------------
# PARTE 2: CONTAR QUANTAS VEZES CADA TIPO APARECE
# --------------------------------------------------

# Cria um dicionário vazio.
# Aqui vamos guardar:
# chave = tipo do log
# valor = quantidade de vezes que apareceu
contagem = {}

# O for vai percorrer uma linha por vez da lista logs
for linha in logs:

    # Mostra a linha atual que está sendo analisada
    print("\nAnalisando a linha:")
    print(linha)

    # split() divide a string em pedaços, separados por espaço
    partes = linha.split()

    # Mostra como a linha ficou depois do split
    print("Linha separada em partes:")
    print(partes)

    # A posição 2 guarda o tipo do log:
    # [0] = data
    # [1] = hora
    # [2] = INFO / ERROR / WARNING
    tipo = partes[2]

    # Mostra o tipo encontrado nessa linha
    print("Tipo encontrado:", tipo)

    # Verifica se esse tipo já existe no dicionário contagem
    if tipo in contagem:
        # Se já existe, soma 1 ao valor atual
        contagem[tipo] = contagem[tipo] + 1
        print(f"O tipo {tipo} já existia. Somando 1.")
    else:
        # Se ainda não existe, cria a chave com valor 1
        contagem[tipo] = 1
        print(f"O tipo {tipo} apareceu pela primeira vez. Criando com valor 1.")

    # Mostra como o dicionário está ficando após cada volta do for
    print("Dicionário contagem até agora:")
    print(contagem)

# Mostra o resultado final
print("\nContagem final dos tipos de log:")
print(contagem)