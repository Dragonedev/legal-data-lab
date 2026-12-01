from utils import validacoes

processos = []

def cadastrar_processo(processo):
    validacoes.validar_campo(processo.numero, "Número")
    validacoes.validar_campo(processo.autor, "Autor")
    validacoes.validar_campo(processo.reu, "Réu")
    validacoes.validar_campo(processo.area, "Área")
    validacoes.validar_campo(processo.status, "Status")
    processos.append(processo)
    
def listar_processos():
    for p in processos:
        p.exibir_dados()
        
def buscar_processo(numero):
    for p in processos:
        if numero == p.numero:
            return p