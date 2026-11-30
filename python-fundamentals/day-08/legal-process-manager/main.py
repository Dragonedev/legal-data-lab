from models.processo import Processo
from services import gerenciador

p1 = Processo("12222", "Vitor", "Eduardo", "Criminal", "Concluído")

p2 = Processo("2222", "Lobo", "Cleiton", "Penal", "Pendente")

p1.exibir_dados()
p2.exibir_dados()

p1.atualizar_dados("Em andamento")

p1.exibir_dados()

gerenciador.cadastrar_processo(p1)
gerenciador.cadastrar_processo(p2)

gerenciador.listar_processos()

resultado = gerenciador.buscar_processo("2222")

resultado.exibir_dados()