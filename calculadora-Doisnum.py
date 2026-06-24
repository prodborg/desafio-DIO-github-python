num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

print("Escolha uma operação:")
print("m = multiplicação")
print("s = subtração")
print("a = adição")
print("d = divisão")

op = input("Qual operação você quer fazer? ")

if op == "m":
    print(num1 * num2)

elif op == "s":
    print(num1 - num2)

elif op == "a":
    print(num1 + num2)

else:
    print(num1 / num2)