transacoes = [ 
    (1, "Infraestrutura", 1500.50), 
    (2, "Licenças", 450.00), 
    (3, "Infraestrutura", 3200.00), 
    (4, "Marketing", 800.00), 
    (5, "Licenças", 150.00) 
] 
# Criando uma lista de dicionários para dar nome aos campos 
transacoes_estruturadas = [] 

for t in transacoes: 
    item = { 
        "ID_transacao": t[0], 
        "Categoria": t[1], 
        "Valor": t[2] 
    } 

    transacoes_estruturadas.append(item) 

# Extrai a categoria (índice 1) de cada tupla 't' dentro da lista 'transacoes' 
categorias_unicas = set(t[1] for t in transacoes) 

print(categorias_unicas) 
# Saída: {'Marketing', 'Infraestrutura', 'Licenças'} 

calculoTotal = {} #criando dicionario vazio para guradar resultado do calculo total 

for t in transacoes: 
    categoria = t[1] 
    valor = t[2] 
    # Se a categoria já existe no dicionário, soma o valor.  
    # Se não existe, cria com o valor atual. 
    if categoria in calculoTotal: 
        calculoTotal[categoria] += valor 
    else: 
        calculoTotal[categoria] = valor 


print(calculoTotal) 

# Saída: {'Infraestrutura': 4700.5, 'Licenças': 600.0, 'Marketing': 800.0} 

 