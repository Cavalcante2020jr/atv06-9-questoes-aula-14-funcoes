# Variável global
contador = 0

def incrementar():
    global contador  # informa que queremos usar a variável global
    contador += 1
    print("Valor do contador:", contador)

# Chamando a função várias vezes
incrementar()  # Saída: Valor do contador: 1
incrementar()  # Saída: Valor do contador: 2
incrementar()  # Saída: Valor do contador: 3
