# JSON (JavaScript Object Notation) é um formato utilizado para armazenar e trocar dados

# Json
"""""
{
    "name": "Notebook",
    "price": 3500.0,
    "quantity": 3
}
"""""

# Dictionary
product = {
    "name": "Notebook",
    "price": 3500.0,
    "quantity": 3
}

# Exercício 1

import json

product = {
    "name" : "Notebook",
    "price" : 3500.0,
    "quantity": 10
}

with open("product.json", "w") as file:
    json.dump(product, file)

# Exercício 2 - Lendo o JSON

with open("product.json", "r") as file:
    data = json.load(file)
    
print(data)

# Exercício 3 - Convertendo Json em String

json_string = json.dumps(product)
print(type(json_string))
print(json_string)

# Exercício 4 - Convertendo String Json em Python

product_data = json.loads(json_string)
print(type(product_data))
print(product_data)

# Exercício 5 - Atualizando dados Json

with open("product.json", "r") as file:
    data = json.load(file)
    
data["price"] = 4200.0
data["quantity"] = 15

with open("product.json", "w") as file:
    json.dump(data, file)

# Exercício 6 - Inserindo um novo campo

with open("product.json", "r") as file:
    data = json.load(file)
    
data["category"] = "Eletronics"

with open("product.json", "w") as file:
    json.dump(data, file)
    
# Exercício 7 - Removendo campo

with open("product.json", "r") as file:
    data = json.load(file)
    
del data["category"]

with open("product.json", "w") as file:
     json.dump(data, file)
     
# Desafio Integrador

product = {
    "name": "Mouse G pro",
    "price": 200.0,
    "quantity": 5
}

with open("product.json", "w") as file:
    json.dump(product, file)

try:
    
    with open("product.json", "r") as file:
        data = json.load(file)
       
    print(data["name"])
    print(data["price"])
    print(data["quantity"])

    data["price"] = 250.0
    data["quantity"] = 10 
    
    with open("product.json", "w") as file:
        json.dump(data, file)

except FileNotFoundError:
    print("File Not Found")
    
except json.JSONDecodeError:
    print("Conteúdo Json inválido")



