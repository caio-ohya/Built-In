numero = input("Digite um número decimal: ")
numero = float(numero)
arredondado = round(numero)
verdadeiro = bool(numero)

print("Número digitado:", numero)
print("Número arredondado:", arredondado)
print("O número é true ou false?", verdadeiro)