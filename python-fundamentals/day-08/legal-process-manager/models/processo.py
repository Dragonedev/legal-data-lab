class Processo:
    def __init__(self, numero, autor, reu, area, status):
        self.numero = numero
        self.autor = autor
        self.reu = reu
        self.area = area
        self.status = status
        
    def exibir_dados(self):
        print(f"Número: {self.numero} | Autor: {self.autor} | Réu: {self.reu} | Área: {self.area} | Status: {self.status}")
        
    def atualizar_dados(self, status):
        self.status = status