# Try, Except e Finally
try:
    number = int(input("Digite um número: "))
    print(number)
    
except ValueError:
    print("Você precisa digitar um número inteiro!")
    
finally:
    print("Programa finalizado")
    
# Exercício 8

try:
    n1 = int(input("Digite um número: "))
    n2 = int(input("Digite outro número: "))
    
    total = n1/n2
    print(total)

except ValueError:
    print("Valor inválido")
    
except ZeroDivisionError:
    print("Divisão inválida")
    
finally:
    print("Operação encerrada")

# Exercício 9

name = input("Digite seu nome: ")
i = 0
total = 0

try:
    while i < 2:
        try:
            n = float(input(f"[{i}] Digite sua nota: "))
            total += n
            i += 1
        
        except ValueError:
            print("É necessário digitar um númerico")
        
    avg = total / 2

    if avg >= 7:
        print("Aprovado")
    else:
        print("Reprovado")

finally:
    print("Operação encerrada")