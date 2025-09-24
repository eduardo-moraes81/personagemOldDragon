
import random
from typing import List

class RoladorDeDados:
    """Responsável por toda a lógica de rolagem de dados."""
    def rolar(self, numero_de_dados: int, lados: int) -> List[int]:
        return [random.randint(1, lados) for _ in range(numero_de_dados)]

    def rolar_soma(self, numero_de_dados: int, lados: int) -> int:
        return sum(self.rolar(numero_de_dados, lados))

    def rolar_4d6_remove_menor(self) -> int:
        rolagens = self.rolar(4, 6)
        rolagens.remove(min(rolagens))
        return sum(rolagens)