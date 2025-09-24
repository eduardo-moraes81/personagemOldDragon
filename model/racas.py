
class Raca:
    """Classe base para todas as raças. Define a estrutura comum."""
    def __init__(self, nome: str, movimento: int, infravisao: int, alinhamento_base: str):
        self.nome = nome
        self.movimento = movimento
        self.infravisao = infravisao
        self.alinhamento_base = alinhamento_base

    def get_habilidades_especiais(self) -> str:
        return "Nenhuma habilidade especial."

    def __str__(self) -> str:
        return self.nome

class Humano(Raca):
    def __init__(self):
        super().__init__(nome="Humano", movimento=12, infravisao=0, alinhamento_base="Qualquer")
    
    def get_habilidades_especiais(self) -> str:
        return "+1 em um atributo à escolha do jogador.\n+10% em pontos de experiência recebidos."

class Anao(Raca):
    def __init__(self):
        super().__init__(nome="Anão", movimento=9, infravisao=18, alinhamento_base="Leal")

    def get_habilidades_especiais(self) -> str:
        return "Infravisão 18m.\nBônus em testes de resistência contra venenos e magias."

class Elfo(Raca):
    def __init__(self):
        super().__init__(nome="Elfo", movimento=12, infravisao=18, alinhamento_base="Neutro")

    def get_habilidades_especiais(self) -> str:
        return "Infravisão 18m.\nImunidade a paralisia de carniçais.\nSurpresa dificultada (1 em 6 chances)."