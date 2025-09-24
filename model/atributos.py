
class Atributos:
    """Armazena os seis atributos e calcula seus modificadores."""
    
    def __init__(self):
        self.forca: int = 0
        self.destreza: int = 0
        self.constituicao: int = 0
        self.inteligencia: int = 0
        self.sabedoria: int = 0
        self.carisma: int = 0

    def get_modificador(self, valor_atributo: int) -> int:
        """Calcula o modificador de um atributo."""
        if 2 <= valor_atributo <= 3: return -3
        elif 4 <= valor_atributo <= 5: return -2
        elif 6 <= valor_atributo <= 8: return -1
        elif 13 <= valor_atributo <= 14: return 1
        elif 15 <= valor_atributo <= 16: return 2
        elif 17 <= valor_atributo <= 18: return 3
        else: return 0