
class Classe:
    def __init__(self, nome: str, pv_inicial: int, ba_inicial: int):
        self.nome = nome
        self.pv_inicial = pv_inicial
        self.ba_inicial = ba_inicial

    def get_habilidades_especiais(self) -> str:
        return "Nenhuma habilidade especial."

    def __str__(self) -> str:
        return self.nome

class Guerreiro(Classe):
    def __init__(self):
        super().__init__(nome="Guerreiro", pv_inicial=10, ba_inicial=1)
    
    def get_habilidades_especiais(self) -> str:
        return "Pode usar qualquer arma e armadura.\nA cada 3 níveis, recebe +1 em suas jogadas de ataque e dano."

class Ladrao(Classe):
    def __init__(self):
        super().__init__(nome="Ladrão", pv_inicial=6, ba_inicial=1)
    
    def get_habilidades_especiais(self) -> str:
        return "Ataque Furtivo (dano dobrado ao atacar de surpresa).\nPungar, Abrir Fechaduras, Desarmar Armadilhas."

class Mago(Classe):
    def __init__(self):
        super().__init__(nome="Mago", pv_inicial=4, ba_inicial=0)
    
    def get_habilidades_especiais(self) -> str:
        return "Uso de magias arcanas.\nNão pode usar armaduras e usa apenas armas pequenas."