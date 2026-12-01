from models.processo import Processo
from services import gerenciador

try:
    n = int(input("Digite quantos processos serão cadastrados: "))
except ValueError as error:
    print("Entrada inválida")
    
for i in range (0,n):
    print(" ")
    print(f"Processo #{(i+1)}")
    print("--------------")
    numero = input("Digite o número do Processo: ")
    autor = input("Digite o autor do Processo: ")
    reu = input("Digite o réu do Processo: ")
    area = input("Digite a área do Processo: ")
    status = input("Digite o status do Processo: ")

    p = Processo(numero, autor, reu, area, status)

    try:
        gerenciador.cadastrar_processo(p)

    except ValueError as error:
        print(error)
    
gerenciador.listar_processos()