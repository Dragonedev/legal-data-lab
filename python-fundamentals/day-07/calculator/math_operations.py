def sum_numbers (a,b):
    return a + b

def multiply_numbers (a,b):
    return a * b

def sub_numbers (a,b):
    return a - b

# Quando o arquivo é executado diretamente ele é considerado __main__, 
# mas caso ele for importado é considerado o nome do módulo
if __name__ == "__main__": # True
    print(sum_numbers(10, 20))
    print(multiply_numbers(10, 20))