def contar_vogais(texto):
    vogais = "aeiouAEIOU"
    contador = 0
    for letra in texto:
        if letra in vogais:
            contador += 1
    return contador

# Exemplos de uso:
print(contar_vogais("Python"))        # Saída: 1
print(contar_vogais("Aprendendo"))    # Saída: 4
print(contar_vogais("OLÁ, MUNDO!"))   # Saída: 4
