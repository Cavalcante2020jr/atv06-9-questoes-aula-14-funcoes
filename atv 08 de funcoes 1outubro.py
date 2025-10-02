def analisar_lista(numeros):
    soma = sum(numeros)          # calcula a soma dos números
    maior = max(numeros)         # encontra o maior número
    return (soma, maior)         # retorna como tupla

# Exemplo de uso:
lista = [3, 7, 2, 9, 5]
resultado = analisar_lista(lista)

print("Soma e maior número:", resultado)
