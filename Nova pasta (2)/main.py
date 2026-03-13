print("---------------------")
print("Bem vindo a somatória arredondada")
print("---------------------")

numero1 = float(input("Digite o primeiro número decimal: "))
numero2 = float(input("Digite o segundo número decimal: "))

soma = sum([numero1, numero2])

arredondado = round(soma)

print(f"Primeiro número: {numero1}")
print(f"Segundo número: {numero2}")
print(f"Valor da soma: {soma}")
print(f"Soma arredondada: {arredondado}")