import random
import os
import time

# --- Configurações de Cores  ---
RESET = "\033[0m"
RED = "\033[31m"  # Acerto
BLUE = "\033[34m"  # Água/Erro
GREEN = "\033[32m"  # Navio do Jogador
YELLOW = "\033[33m"  # Avisos
BOLD = "\033[1m"

class BatalhaNaval:  # regras da batalha naval
    def __init__(self, tamanho=10):
        self.tamanho = tamanho # o self serve para indicar em que tabuleiro a linha está a ser usada
        # Nome do navio e quantidade de espaços que ocupa
        self.navios_info = {
            "Porta-Aviões": 5,
            "Encouraçado": 4,
            "Cruzador": 3,
            "Submarino": 3,
            "Destroyer": 2
        }

        # posição de barcos
        self.tabuleiro_jogador = []
        self.tabuleiro_bot = []  # Onde ficam os navios do bot (escondido)
        self.visao_bot = []  # Onde o jogador vê seus tiros (tabuleiro de cima)

        # Inteligência Artificial
        self.bot_acertos_pendentes = []  # conjunto de coordenadas para investigar após um acerto
        self.bot_tiros_realizados = set()  # Histórico para evitar tiros repetidos

    def inicializar_tabuleiros(self):
        # Cria matrizes vazias # metodo avancado (list comprehension) para encher a tabela de tils
        self.tabuleiro_jogador = [["~" for _ in range(self.tamanho)] for _ in range(self.tamanho)]
        self.tabuleiro_bot = [["~" for _ in range(self.tamanho)] for _ in range(self.tamanho)]
        self.visao_bot = [["~" for _ in range(self.tamanho)] for _ in range(self.tamanho)]
        #forma de escrever um loop "for" dentro de uma lista para preenchê-la automaticamente.

        self.bot_acertos_pendentes = []
        self.bot_tiros_realizados = set()

    def limpar_tela(self):  #serve para limpar o ecrã apos cada ronda
        os.system('cls' if os.name == 'nt' else 'clear')

    def imprimir_jogo(self):
        self.limpar_tela()
        print(f"{BOLD}=== BATALHA NAVAL ==={RESET}\n")

        # Cabeçalho das colunas
        header = "   " + " ".join([str(i) for i in range(self.tamanho)])
        print(
            f"{YELLOW}OCEANO INIMIGO{RESET}".center(self.tamanho * 2 + 5) + "    " + f"{GREEN}SEU PORTO{RESET}".center(
                self.tamanho * 2 + 5))
        print(f"{header}      {header}")

        for r in range(self.tamanho):
            # Linha do Inimigo cores do tabuleiro
            row_enemy = ""
            for c in range(self.tamanho):
                celula = self.visao_bot[r][c]
                if celula == "X":
                    row_enemy += f"{RED}X{RESET} "
                elif celula == "O":
                    row_enemy += f"{BLUE}O{RESET} "
                else:
                    row_enemy += f"{BLUE}~{RESET} "

            # Linha do Jogador cores do tabuleiro
            row_player = ""
            for c in range(self.tamanho):
                celula = self.tabuleiro_jogador[r][c]
                if celula == "X":
                    row_player += f"{RED}X{RESET} "
                elif celula == "O":
                    row_player += f"{BLUE}O{RESET} "  # Bot errou
                elif celula == "#":
                    row_player += f"{GREEN}#{RESET} "  # Navio intacto
                else:
                    row_player += f"{BLUE}~{RESET} "  # Água

            print(f"{r} |{row_enemy}|    {r} |{row_player}|") #espaço para a legenda
        print("\nLegenda: ~ Água | # Navio | O Erro | X Acerto | para terminar o jogo escreva : terminar jogo ")

    def validar_posicao(self, tabuleiro, r, c, tamanho_navio, orientacao): #verifica a posição dos barcos no tabuleiro
        if orientacao == 'H':                                              #para não ficarem barcos de fora (manual)
            if c + tamanho_navio > self.tamanho: return False
            # Verifica colisão e espaço ao redor (opcional, aqui verifica apenas colisão direta)
            return all(tabuleiro[r][c + i] == "~" for i in range(tamanho_navio))
        else:  # Vertical
            if r + tamanho_navio > self.tamanho: return False
            return all(tabuleiro[r + i][c] == "~" for i in range(tamanho_navio))

    def posicionar_navios_auto(self, tabuleiro):
        for nome, tam in self.navios_info.items():
            colocado = False
            while not colocado:
                r = random.randint(0, self.tamanho - 1)
                c = random.randint(0, self.tamanho - 1)
                orientacao = random.choice(['H', 'V'])

                if self.validar_posicao(tabuleiro, r, c, tam, orientacao):
                    for i in range(tam):
                        if orientacao == 'H':
                            tabuleiro[r][c + i] = "#"
                        else: # vertical
                            tabuleiro[r + i][c] = "#"
                    colocado = True

    def setup_jogador(self):
        print("\n1. Posicionar Manualmente")
        print("2. Posicionar Automaticamente")
        print("3. Acabar o Jogo")
        escolha = str("o")
        while escolha !=1 or escolha !=2 or escolha !=3:
            if escolha != 1 or escolha != 2 or escolha != 3:
                escolha = input("Escolha: ")
            if escolha == '2':
                self.posicionar_navios_auto(self.tabuleiro_jogador)
            elif escolha == "3":
                sesc = input("tem a certeza? (s/n): ").lower.split()
                if sesc == "s":
                    print("Obrigado por jogar!")
                    time.sleep(5)
                    exit()

            elif escolha == "1":
                self.imprimir_jogo()
                for nome, tam in self.navios_info.items():
                    colocado = False
                    while not colocado:
                        print(f"\nPosicionando: {BOLD}{nome}{RESET} (Tamanho: {tam})")
                        try:
                            coords = input("Coordenada inicial (Linha Coluna, ex: 0 5): ").split()
                            r, c = int(coords[0]), int(coords[1])
                            orient = input("Orientação (H para horizontal, V para vertical): ").upper()

                            if self.validar_posicao(self.tabuleiro_jogador, r, c, tam, orient):
                                for i in range(tam):
                                    if orient == 'H':
                                        self.tabuleiro_jogador[r][c + i] = "#"
                                    else:
                                        self.tabuleiro_jogador[r + i][c] = "#"
                                colocado = True
                                self.imprimir_jogo()
                            else:
                                print(f"{RED}Posição inválida ou colisão! Tente novamente.{RESET}")
                        except (ValueError, IndexError):
                            print(f"{RED}Entrada inválida.{RESET}")
            else:
                print("Escreva algo válido")

    def turno_jogador(self):
        while True:
            try:
                tiro = input(f"\n{BOLD}Sua vez!{RESET} Digite Linha e Coluna (ex: 2 4): ").split()
                if not tiro: continue
                r, c = int(tiro[0]), int(tiro[1])

                if not (0 <= r < self.tamanho and 0 <= c < self.tamanho):
                    print("Fora do tabuleiro!")
                    continue
                if self.visao_bot[r][c] != "~":
                    print("Você já atirou aí!")
                    continue

                # Processar tiro
                if self.tabuleiro_bot[r][c] == "#":
                    print(f"{GREEN}FOGO! Você acertou um navio!{RESET}")
                    self.visao_bot[r][c] = "X"
                    self.tabuleiro_bot[r][c] = "X"
                    return True  # Acertou
                else:
                    print(f"{BLUE}Água...{RESET}")
                    self.visao_bot[r][c] = "O"
                    return False  # Errou
            except (ValueError, IndexError):
                print("Entrada inválida.")

    def turno_bot_inteligente(self):
        print(f"\n{YELLOW}Turno do Bot...{RESET}")
        time.sleep(1)  # Drama

        r, c = -1, -1

        # --- LÓGICA DA IA ---
        # 1. Se temos alvos pendentes (modo caça), atira neles
        if self.bot_acertos_pendentes:
            # Pega o último alvo adicionado (LIFO) ou o primeiro, aqui usamos pop(0) para explorar em ordem
            alvo = self.bot_acertos_pendentes.pop(0)
            r, c = alvo

        # 2. Se a coordenada já foi usada ou não temos alvos, gera aleatório
        while (r, c) in self.bot_tiros_realizados or r == -1:
            if not self.bot_acertos_pendentes:
                # Modo Aleatório Puro
                r = random.randint(0, self.tamanho - 1)
                c = random.randint(0, self.tamanho - 1)
            else:
                # Se a sugestão da IA já foi usada, descarta e tenta a próxima da lista
                if self.bot_acertos_pendentes:
                    r, c = self.bot_acertos_pendentes.pop(0)
                else:
                    r, c = -1, -1  # Força aleatório na próxima iteração

        self.bot_tiros_realizados.add((r, c)) #adicionar a memoria do bot o que acabou de fazer

        # Processar tiro do Bot
        print(f"Bot atirou em: {r} {c}")
        if self.tabuleiro_jogador[r][c] == "#":
            print(f"{RED}O BOT ACERTOU SEU NAVIO!{RESET}")
            self.tabuleiro_jogador[r][c] = "X"

            # --- INTELIGÊNCIA: ADICIONAR VIZINHOS ---
            # Se acertou, adiciona vizinhos válidos à lista de prioridade
            vizinhos = [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]
            random.shuffle(vizinhos)  # Mistura para não ficar previsível demais

            for vr, vc in vizinhos:
                if 0 <= vr < self.tamanho and 0 <= vc < self.tamanho:
                    if (vr, vc) not in self.bot_tiros_realizados:
                        self.bot_acertos_pendentes.insert(0, (vr, vc))  # Prioridade máxima
            return True
        elif self.tabuleiro_jogador[r][c] == "X":
            print("O Bot atirou em destroços...")  # Raro com essa lógica
            return False
        else:
            print("O Bot atingiu a água.")
            self.tabuleiro_jogador[r][c] = "O"
            return False

    def verificar_vitoria(self, tabuleiro):
        # Se não houver mais "#" no tabuleiro, todos afundaram
        for r in range(self.tamanho):
            for c in range(self.tamanho):
                if tabuleiro[r][c] == "#":
                    return False
        return True

    def jogar(self):
        self.inicializar_tabuleiros()
        # Setup do Bot
        self.posicionar_navios_auto(self.tabuleiro_bot)

        self.limpar_tela()
        print("Bem-vindo à Batalha Naval Avançada!")
        print("""
                REGRAS DO JOGO – BATALHA NAVAL

                A Batalha Naval é um jogo de estratégia entre dois jogadores.
                O objetivo é afundar todos os navios do adversário antes que os teus sejam destruídos.

                Cada jogador possui um tabuleiro onde posiciona os seus navios de forma estratégica.
                Os jogadores jogam à vez, escolhendo coordenadas para atacar o tabuleiro inimigo.
                Se o ataque atingir um navio, é considerado um acerto; caso contrário, é água.
                Um navio é considerado afundado quando todas as suas posições são atingidas.

                O jogo termina quando um dos jogadores afunda todos os navios do adversário.
                Boa Sorte Comandante!

                DESENVOLVIMENTO
                Este jogo foi desenvolvido na Escola Secundária João Gonçalves Zarco (Matosinhos) por:
                - José Castro
                """)

        print("")
        self.setup_jogador()

        game_over = False
        turno_do_jogador = True

        while not game_over:
            self.imprimir_jogo()

            if turno_do_jogador:
                acertou = self.turno_jogador()
                if self.verificar_vitoria(self.tabuleiro_bot):
                    self.imprimir_jogo()
                    print(f"\n{GREEN}{BOLD}PARABÉNS! VOCÊ DESTRUIU A FROTA INIMIGA!{RESET}")
                    game_over = True
                # Regra opcional: Se acertar, joga de novo?
                turno_do_jogador = False
            else:
                acertou = self.turno_bot_inteligente()
                if self.verificar_vitoria(self.tabuleiro_jogador):
                    self.imprimir_jogo()
                    print(f"\n{RED}{BOLD}GAME OVER! A frota inimiga venceu.{RESET}")
                    game_over = True
                turno_do_jogador = True

            if not game_over:
                turno=input("\nPressione Enter para o próximo turno.")
                if turno == ("terminar jogo"):
                    exit()


def main():
    while True:
        jogo = BatalhaNaval()
        jogo.jogar()

        resp = input("\nDeseja jogar novamente? (s/n): ").lower()
        if resp != 's':
            sresp = input("tem a certeza? (s/n): ").lower()
            if sresp == 's':
                print("Obrigado por jogar!")
                time.sleep(5)
                exit()


if __name__ == "__main__":
    main()