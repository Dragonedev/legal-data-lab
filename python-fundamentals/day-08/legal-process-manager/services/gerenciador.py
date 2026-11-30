processos = []

def cadastrar_processo(processo):
    processos.append(processo)
    
def listar_processos():
    for p in processos:
        p.exibir_dados()
        
def buscar_processo(numero):
    for p in processos:
        if numero == p.numero:
            return p