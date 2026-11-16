# 1 - Abrindo arquivos
# open("arquivo.txt", "modo")

# Modo - r [read] - w [write] - a [add] - x [create]

# 2 - Primeiro Exemplo escrevendo arquivos

file = open("products.txt", "w") # Abre o arquivo "w" permite escrever substituindo o conteúdo anterior

file.write("Notebook\n") # Escreve as informações e "\n" pula linha
file.write("Mouse\n")
file.write("Teclado\n")
file.write("Mousepad\n")

file.close() # Fecha o arquivo

# 3 Uma maneira melhor

with open("products.txt", "w") as file:
    file.write("Mouse\n")
    file.write("Teclado\n")
    file.write("Mousepad\n")
    
# 4 Criando meu primeiro arquivo

with open("students.txt", "w") as file:
    file.write("Eduardo\n")
    file.write("Gabriel\n")
    file.write("Lucas\n")
    
# 5 Leitura de arquivos

# read() - readline() - readlines()

with open("students.txt", "r") as file:
    content = file.read()
    print(content)
    
# 6 Comparando métodos 

with open("students.txt", "r") as file:
    content = file.read()
    print(content)
    
with open("students.txt", "r") as file:
    content = file.readline()
    print(content)
    
with open("students.txt", "r") as file:
    content = file.readlines()
    names = content

for name in names:
    print(name.strip())