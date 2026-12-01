def validar_campo(valor, nome_campo):
    if not valor.strip():
       raise ValueError(f"{nome_campo} do processo não pode estar vazio")
   
    return True