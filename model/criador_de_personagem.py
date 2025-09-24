# model/criador_de_personagem.py

from typing import List
# ATUALIZAÇÃO: Imports relativos
from .rolador_de_dados import RoladorDeDados
from .atributos import Atributos

class CriadorDeAtributos:
    """Orquestra a criação dos atributos para a aplicação web."""
    def __init__(self):
        self.rolador = RoladorDeDados()

    def criar_estilo_classico(self) -> Atributos:
        """Gera atributos 3d6 em ordem."""
        atributos = Atributos()
        atributos.forca = self.rolador.rolar_soma(3, 6)
        atributos.destreza = self.rolador.rolar_soma(3, 6)
        atributos.constituicao = self.rolador.rolar_soma(3, 6)
        atributos.inteligencia = self.rolador.rolar_soma(3, 6)
        atributos.sabedoria = self.rolador.rolar_soma(3, 6)
        atributos.carisma = self.rolador.rolar_soma(3, 6)
        return atributos

    def gerar_rolagens_aventureiro(self) -> List[int]:
        """Gera 6 rolagens de 3d6 para o usuário distribuir."""
        return [self.rolador.rolar_soma(3, 6) for _ in range(6)]

    def gerar_rolagens_heroico(self) -> List[int]:
        """Gera 6 rolagens de 4d6 (remove menor) para o usuário distribuir."""
        return [self.rolador.rolar_4d6_remove_menor() for _ in range(6)]