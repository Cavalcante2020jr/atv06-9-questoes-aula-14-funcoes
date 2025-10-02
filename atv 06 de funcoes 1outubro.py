def mostrar_dobro(numero):
    resultado = numero * 2
    print("Dentro da função, o dobro é:", resultado)

# Chamando a função
mostrar_dobro(5)

# Tentando acessar a variável resultado fora da função
print("Fora da função, o resultado é:", resultado)  # Isso vai dar erro!
