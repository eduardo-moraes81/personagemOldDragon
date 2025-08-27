import random
from typing import List, Dict, Optional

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

# essa classe serve como um "molde" para o bloco de atributos de um personagem.
class Atributos:
    """Armazena os seis atributos e calcula seus modificadores."""
    
    # aqui vai inicializar o construtor dos atributos
    def __init__(self):
        self.forca: int = 0
        self.destreza: int = 0
        self.constituicao: int = 0
        self.inteligencia: int = 0
        self.sabedoria: int = 0
        self.carisma: int = 0

    # o -> int, significa que o retorno dessa função é um INT
    def get_modificador(self, valor_atributo: int) -> int:
        """Calcula o modificador de um atributo. Corrigido para incluir o retorno 0."""
        if 2 <= valor_atributo <= 3: return -3
        elif 4 <= valor_atributo <= 5: return -2
        elif 6 <= valor_atributo <= 8: return -1
        elif 13 <= valor_atributo <= 14: return 1
        elif 15 <= valor_atributo <= 16: return 2
        elif 17 <= valor_atributo <= 18: return 3
        else: return 0 # Faixa de 9 a 12

    def exibir(self):
        """Exibe os atributos formatados."""
        print("\n--- ATRIBUTOS ---")
        print(f"Força (FOR):         {self.forca:>2} (Mod: {self.get_modificador(self.forca):+})")
        print(f"Destreza (DES):      {self.destreza:>2} (Mod: {self.get_modificador(self.destreza):+})")
        print(f"Constituição (CON):  {self.constituicao:>2} (Mod: {self.get_modificador(self.constituicao):+})")
        print(f"Inteligência (INT):  {self.inteligencia:>2} (Mod: {self.get_modificador(self.inteligencia):+})")
        print(f"Sabedoria (SAB):     {self.sabedoria:>2} (Mod: {self.get_modificador(self.sabedoria):+})")
        print(f"Carisma (CAR):       {self.carisma:>2} (Mod: {self.get_modificador(self.carisma):+})")


# ARQUITETURA DE RAÇAS (Herança)

class Raca:
    """Classe base para todas as raças. Define a estrutura comum."""
    def __init__(self, nome: str, movimento: int, infravisao: int, alinhamento_base: str):
        self.nome = nome
        self.movimento = movimento
        self.infravisao = infravisao
        self.alinhamento_base = alinhamento_base

    def get_habilidades_especiais(self) -> str:
        """Retorna uma string com as habilidades especiais da raça."""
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

# CLASSES DE PERSONAGEM (Herança)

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


#CLASSE PRINCIPAL DO PERSONAGEM (Composição)


class Personagem:
    """
    Representa o personagem final. Agora, em vez de strings, ele é COMPOSTO
    por objetos de Atributos, Raca e Classe.
    """
    def __init__(self, nome: str, raca: Raca, classe: Classe, atributos: Atributos):
        # Atributos primarios
        self.nome = nome
        self.raca = raca
        self.classe = classe
        self.atributos = atributos
        
        # Atributos secundarios
        self.pontos_de_vida = 0
        self.classe_de_armadura = 0 # inicializa a classe de armadura
        self.base_ataque_corpo_a_corpo = 0 # base de ataque corpo a corpo
        self.base_ataque_distancia = 0 # base de ataque a distancia 
        self.jogada_de_protecao = 0 # inicializa jogada de proteção

        # chama o método interno para fazer os cálculos dos stats secundários assim que o personagem é criado.
        self._calcular_stats_secundarios()

    def _calcular_stats_secundarios(self):
        """
        Calcula os stats secundários usando os dados dos OBJETOS raca e classe,
        em vez de usar dicionários ou ifs.
        """
        # aqui ele puxa a classe atributos e utiliza o método get_modificador
        mod_con = self.atributos.get_modificador(self.atributos.constituicao)
        mod_for = self.atributos.get_modificador(self.atributos.forca)
        mod_des = self.atributos.get_modificador(self.atributos.destreza)
        
        # Pega os valores diretamente dos objetos, sem "if classe == 'Guerreiro'"
        self.pontos_de_vida = self.classe.pv_inicial + mod_con
        self.classe_de_armadura = 10 + mod_des
        
        ba_base = self.classe.ba_inicial
        self.base_ataque_corpo_a_corpo = ba_base + mod_for
        self.base_ataque_distancia = ba_base + mod_des
        
        self.jogada_de_protecao = 5 # JP base para nível 1

    def exibir_ficha(self):
        """Exibe uma ficha formatada do personagem no console."""
        print("\n========================================")
        print("    FICHA DE PERSONAGEM OLD DRAGON")
        print("========================================")
        print(f"Nome: {self.nome}")
        # Usa os objetos para exibir nome da raça e classe
        print(f"Raça: {self.raca} | Classe: {self.classe}")
        print(f"Alinhamento Base: {self.raca.alinhamento_base}")

        self.atributos.exibir()

        print("\n--- STATS DE COMBATE ---")
        print(f"Pontos de Vida (PV): {self.pontos_de_vida}")
        print(f"Classe de Armadura (CA): {self.classe_de_armadura}")
        print(f"Ataque Corpo a Corpo (BAC): {self.base_ataque_corpo_a_corpo:+}")
        print(f"Ataque à Distância (BAD): {self.base_ataque_distancia:+}")
        print(f"Jogada de Proteção (JP): {self.jogada_de_protecao}")
        print(f"Movimento: {self.raca.movimento}m")

        print("\n--- HABILIDADES ESPECIAIS ---")
        print(f"Habilidades de Raça ({self.raca}):")
        print(f"- {self.raca.get_habilidades_especiais().replace(chr(10), chr(10) + '- ')}")
        print(f"\nHabilidades de Classe ({self.classe}):")
        print(f"- {self.classe.get_habilidades_especiais().replace(chr(10), chr(10) + '- ')}")
        print("========================================")

# LÓGICA DA APLICAÇÃO (Criação e Menu Principal)

class CriadorDeAtributos:
    """Orquestra a criação dos atributos."""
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
        print("\nGerando atributos no Estilo Aventureiro (3d6, distribua)...")
        rolagens = [self.rolador.rolar_soma(3, 6) for _ in range(6)]
        return self._distribuir_rolagens(rolagens)

    def criar_estilo_heroico(self) -> Atributos:
        print("\nGerando atributos no Estilo Heroico (4d6 remove menor, distribua)...")
        rolagens = [self.rolador.rolar_4d6_remove_menor() for _ in range(6)]
        return self._distribuir_rolagens(rolagens)

    def _distribuir_rolagens(self, rolagens: List[int]) -> Atributos:
        atributos = Atributos()
        nomes_atributos = ["forca", "destreza", "constituicao", "inteligencia", "sabedoria", "carisma"]
        rolagens_disponiveis = rolagens[:]
        
        print(f"\nSuas rolagens foram: {rolagens_disponiveis}")
        
        for nome_attr in nomes_atributos:
            while True:
                print(f"\nRolagens disponíveis: {rolagens_disponiveis}")
                try:
                    escolha = int(input(f"Escolha um valor para {nome_attr.capitalize()}: "))
                    if escolha in rolagens_disponiveis:
                        setattr(atributos, nome_attr, escolha)
                        rolagens_disponiveis.remove(escolha)
                        break
                    else:
                        print("Valor inválido. Por favor, escolha um da lista.")
                except ValueError:
                    print("Entrada inválida. Por favor, digite um número.")
        return atributos

def main():
    """Função principal que executa o menu interativo."""
    # instanciando objetos que estarão disponíveis para o jogador escolher
    RACAS_DISPONIVEIS = [Humano(), Anao(), Elfo()]
    CLASSES_DISPONIVEIS = [Guerreiro(), Ladrao(), Mago()]
    
    criador_atributos = CriadorDeAtributos()
    
    print("--- Bem-vindo ao Criador de Personagens de Old Dragon! ---")
    
    while True:
        # MENU DE ATRIBUTOS
        print("\nEscolha um método para gerar os atributos:")
        print("1. Estilo Clássico (Personagens desafiadores)")
        print("2. Estilo Aventureiro (Um pouco mais maleável)")
        print("3. Estilo Heroico (Personagens levemente superiores)")
        print("4. Sair")
        
        escolha = input("Opção: ")
        
        atributos_gerados = None
        if escolha == '1': atributos_gerados = criador_atributos.criar_estilo_classico()
        elif escolha == '2': atributos_gerados = criador_atributos.criar_estilo_aventureiro()
        elif escolha == '3': atributos_gerados = criador_atributos.criar_estilo_heroico()
        elif escolha == '4':
            print("Até a próxima aventura!")
            break
        else:
            print("Opção inválida. Tente novamente.")
            continue
            
        if atributos_gerados:
            print("\n--- Informações Básicas do Personagem ---")
            nome = input("Nome do Personagem: ")

            # MENU DE RAÇA
            print("\nEscolha sua Raça:")
            for i, raca in enumerate(RACAS_DISPONIVEIS):
                print(f"{i + 1}. {raca.nome}")
            
            raca_escolhida = None
            while not raca_escolhida:
                try:
                    escolha_raca = int(input("Opção: ")) - 1
                    if 0 <= escolha_raca < len(RACAS_DISPONIVEIS):
                        raca_escolhida = RACAS_DISPONIVEIS[escolha_raca]
                    else:
                        print("Opção inválida.")
                except ValueError:
                    print("Entrada inválida. Digite um número.")

            # MENU DE CLASSE
            print("\nEscolha sua Classe:")
            for i, classe in enumerate(CLASSES_DISPONIVEIS):
                print(f"{i + 1}. {classe.nome}")

            classe_escolhida = None
            while not classe_escolhida:
                try:
                    escolha_classe = int(input("Opção: ")) - 1
                    if 0 <= escolha_classe < len(CLASSES_DISPONIVEIS):
                        classe_escolhida = CLASSES_DISPONIVEIS[escolha_classe]
                    else:
                        print("Opção inválida.")
                except ValueError:
                    print("Entrada inválida. Digite um número.")
            
            # Cria a instância final do personagem com os OBJETOS escolhidos
            personagem = Personagem(nome, raca_escolhida, classe_escolhida, atributos_gerados)
            personagem.exibir_ficha()

if __name__ == "__main__":
    main()