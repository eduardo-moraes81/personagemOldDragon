
# ATUALIZAÇÃO: Imports relativos para funcionar dentro do pacote 'model'
from .atributos import Atributos
from .racas import Raca
from .classes_personagem import Classe

class Personagem:
    """
    Representa o personagem final, composto por objetos de
    Atributos, Raca e Classe.
    """
    def __init__(self, nome: str, raca: Raca, classe: Classe, atributos: Atributos):
        self.nome = nome
        self.raca = raca
        self.classe = classe
        self.atributos = atributos
        
        # Atributos secundários
        self.pontos_de_vida = 0
        self.classe_de_armadura = 0
        self.base_ataque_corpo_a_corpo = 0
        self.base_ataque_distancia = 0
        self.jogada_de_protecao = 0

        self._calcular_stats_secundarios()

    def _calcular_stats_secundarios(self):
        """Calcula os stats secundários usando os dados dos objetos."""
        mod_con = self.atributos.get_modificador(self.atributos.constituicao)
        mod_for = self.atributos.get_modificador(self.atributos.forca)
        mod_des = self.atributos.get_modificador(self.atributos.destreza)
        
        self.pontos_de_vida = self.classe.pv_inicial + mod_con
        self.classe_de_armadura = 10 + mod_des
        
        ba_base = self.classe.ba_inicial
        self.base_ataque_corpo_a_corpo = ba_base + mod_for
        self.base_ataque_distancia = ba_base + mod_des
        
        self.jogada_de_protecao = 5