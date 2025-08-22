import random
from typing import List, Dict

# essa classe serve como um "molde" para o bloco de atributos de um personagem.
class RoladorDeDados:
    def rolar(self, numero_de_dados: int, lados: int) -> List[int]:
        return [random.randint(1, lados) for _ in range(numero_de_dados)]

    def rolar_soma(self, numero_de_dados: int, lados: int) -> int:
        return sum(self.rolar(numero_de_dados, lados))

    def rolar_4d6_remove_menor(self) -> int:
        rolagens = self.rolar(4, 6)
        rolagens.remove(min(rolagens))
        return sum(rolagens)


class Atributos:

    #aqui vai inicializar o construtor dos atributos
    def __init__(self):
        self.forca = 0
        self.destreza = 0
        self.constituicao = 0
        self.inteligencia = 0
        self.sabedoria = 0
        self.carisma = 0
    #o -> int, significa que o retorno dessa função é um INT
    def get_modificador(self, valor_tributo: int) -> int:
        if 2 <= valor_tributo <= 3:
            return -3
        if 4 <= valor_tributo <= 5:
            return -2
        if 6 <= valor_tributo <= 8:
            return -1
        if 13 <= valor_tributo <= 14:
            return 1
        if 15 <= valor_tributo <= 16:
            return 2
        if 17 <= valor_tributo <=18:
            return 3

    def exibir(self):
        print("\n--- ATRIBUTOS ---")
        print(f"Força (FOR):        {self.forca:2} (Mod: {self.get_modificador(self.forca):+})")
        print(f"Destreza (DES):     {self.destreza:2} (Mod: {self.get_modificador(self.destreza):+})")
        print(f"Constituição (CON): {self.constituicao:2} (Mod: {self.get_modificador(self.constituicao)})")
        print(f"Inteligência (INT): {self.inteligencia} (Mod: {self.get_modificador(self.inteligencia)})")
        print(f"Sabedoria (SAB):    {self.sabedoria} (Mod: {self.get_modificador(self.sabedoria)})")
        print(f"Carisma (CAR):      {self.carisma} (Mod: {self.get_modificador(self.carisma)})")

class Personagem:
    
    def __init__(self, nome: str, raca: str, classe: str, atributos: Atributos):
        #Atributos primarios
        self.nome = nome
        self.raca = raca
        self.classe = classe
        self.atributos = atributos
        #Atributos secundarios
        self.pontos_de_vida = 0 
        self.classe_de_armadura = 0 #inicializa a classe de armadura
        self.base_ataque_corpo_a_corpo = 0 #base de ataque corpo a corpo
        self.base_ataque_distancia = 0 #base de ataque a distancia 
        self.jogada_de_protecao = 0 #inicializa jogada de proteção

        #chama o método interno para fazer os cálculos dos stats secundários assim que o personagem é criado.
        self._calcular_stats_secundarios(self)

    def _calcular_stats_secundarios(self):
        mod_con = self.atributos.get_modificador(self.atributos.constituicao) #aqui ele puxa a classe atributos e utiliza o 
        mod_for = self.atributos.get_modificador(self.atributos.forca)
        mod_des = self.atributos.get_modificador(self.atributos.destreza)
        
        pv_base_por_classe = {"Guerreiro": 10, "Clérigo": 8, "Ladrão": 6, "Mago": 4}
        self.pontos_de_vida = pv_base_por_classe.get(self.classe, 0) + mod_con

        self.classe_de_armadura = 10 + mod_des

        ba_por_classe = {"Guerreiro": 1, "Clérigo": 1, "Ladrão": 1, "Mago": 0}
        ba_base = ba_por_classe.get(self.classe, 0)
        self.base_ataque_corpo_a_corpo = ba_base + mod_for
        self.base_ataque_distancia = ba_base + mod_des

        self.jogada_de_protecao = 5


class CriadorDeAtributos:
    def __init__(self):
        self.rolador = RoladorDeDados()

    def criar_estilo_classico(self) -> Atributos:
        print("\nGerando atributos no Estilo Clássico (3d6, em ordem)...")
        atributos = Atributos()
        atributos.forca = self.rolador.rolar_soma(3, 6)
        atributos.destreza = self.rolador.rolar_soma(3, 6)
        atributos.constituicao = self.rolador.rolar_soma(3, 6)
        atributos.inteligencia = self.rolador.rolar_soma(3, 6)
        atributos.sabedoria = self.rolador.rolar_soma(3, 6)
        atributos.carisma = self.rolador.rolar_soma(3, 6)
        return atributos

    def criar_estilo_aventureiro(self) -> Atributos:
        print("\nGerando atributos no Estilo Aventureiro (3d6, distribua como quiser)...")
        rolagens = [self.rolador.rolar_soma(3, 6) for _ in range(6)]
        return self._distribuir_rolagens(rolagens)

    def criar_estilo_heroico(self) -> Atributos:
        print("\nGerando atributos no Estilo Heroico (4d6 remove menor, distribua como quiser)...")
        rolagens = [self.rolador.rolar_4d6_remove_menor() for _ in range(6)]
        return self._distribuir_rolagens(rolagens)

    def _distribuir_rolagens(self, rolagens: List[int]) -> Atributos:
        atributos = Atributos()
        nomes_atributos = [
            "forca", "destreza", "constituicao", 
            "inteligencia", "sabedoria", "carisma"
        ]
        
        print(f"\nSuas rolagens foram: {rolagens}")
        
        for nome_attr in nomes_atributos:
            while True:
                print(f"\nRolagens disponíveis: {rolagens}")
                try:
                    escolha = int(input(f"Escolha um valor para {nome_attr.capitalize()}: "))
                    if escolha in rolagens:
                        setattr(atributos, nome_attr, escolha)
                        rolagens.remove(escolha)
                        break
                    else:
                        print("Valor inválido. Por favor, escolha um da lista de rolagens disponíveis.")
                except ValueError:
                    print("Entrada inválida. Por favor, digite um número.")
        return atributos
    


def main():
    criador = CriadorDeAtributos()
    
    print("--- Bem-vindo ao Criador de Personagens de Old Dragon! ---")
    
    while True:
        print("\nEscolha um método para gerar os atributos:")
        print("1. Estilo Clássico (Personagens desafiadores)")
        print("2. Estilo Aventureiro (Um pouco mais maleável)")
        print("3. Estilo Heroico (Personagens levemente superiores)")
        print("4. Sair")
        
        escolha = input("Opção: ")
        
        atributos_gerados = None
        
        if escolha == '1':
            atributos_gerados = criador.criar_estilo_classico()
        elif escolha == '2':
            atributos_gerados = criador.criar_estilo_aventureiro()
        elif escolha == '3':
            atributos_gerados = criador.criar_estilo_heroico()
        elif escolha == '4':
            print("Até a próxima aventura!")
            break
        else:
            print("Opção inválida. Tente novamente.")
            continue
            
        if atributos_gerados:
            print("\n--- Informações Básicas do Personagem ---")
            nome = input("Nome do Personagem: ")
            raca = input("Raça (Humano, Elfo, Anão, Halfling): ")
            classe = input("Classe (Guerreiro, Clérigo, Ladrão, Mago): ")
            
            personagem = Personagem(nome, raca, classe, atributos_gerados)
            personagem.exibir_ficha()

if __name__ == "__main__":
    main()