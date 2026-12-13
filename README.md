# 🚢 Batalha Naval (Terminal Edition)

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependências](https://img.shields.io/badge/Dependências-Zero-2EA44F?style=for-the-badge)
![Plataforma](https://img.shields.io/badge/Terminal-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey?style=for-the-badge)

Um clássico jogo de **Batalha Naval** em Python para jogar diretamente no terminal, com cores ANSI, posicionamento manual ou automático e um Bot com lógica de "modo caça" que não dispara só à sorte.

---

## ✨ Funcionalidades

* **Interface colorida no terminal:** Tabuleiros lado a lado (*Oceano Inimigo* vs. *Seu Porto*) com cores ANSI para distinguir água, navios, acertos e erros.
* **Setup flexível:** Escolhe posicionar cada navio manualmente ou deixa o jogo gerar a tua frota automaticamente.
* **Bot inteligente (Modo Caça):** Quando o Bot acerta num navio, passa automaticamente a priorizar as coordenadas vizinhas até afundar o alvo — e nunca repete tiros.
* **Zero dependências externas:** Feito 100% com a biblioteca padrão do Python (`random`, `os`, `time`).
* **Multiplataforma:** Limpeza automática de ecrã compatível com Windows, Linux e macOS.

---

## 🛳️ A Frota

Cada jogador começa com 5 navios num tabuleiro **10×10** (coordenadas de `0` a `9`):

| Navio | Tamanho (casas) |
| :--- | :---: |
| **Porta-Aviões** | 5 |
| **Encouraçado** | 4 |
| **Cruzador** | 3 |
| **Submarino** | 3 |
| **Destroyer** | 2 |

---

## 🚀 Como Executar

Só precisas de ter o **Python 3** instalado.

1. Clona o repositório:
   ```bash
   git clone [https://github.com/teu-utilizador/batalha-naval.git](https://github.com/teu-utilizador/batalha-naval.git)
   cd batalha-naval
   ```

2. Executa o jogo:
   ```bash
   python batalha_naval.py
   ```
   *(Em Linux ou macOS poderá ser necessário usar `python3 batalha_naval.py`.)*

---

## 🎮 Como Jogar

1. Escolhe se queres posicionar os navios **manualmente** ou **automaticamente**.
   * No modo manual, indica a coordenada inicial (`Linha Coluna`, ex: `0 5`) e a orientação (`H` para horizontal ou `V` para vertical).
2. No teu turno, escreve as coordenadas do ataque separadas por espaço (ex: `2 4`).
3. Ganha quem destruir primeiro todos os navios do adversário.
4. Para sair a meio de uma partida, escreve `terminar jogo` quando o jogo pedir para carregar em *Enter*.

### Legenda do Tabuleiro

| Símbolo | Significado |
| :---: | :--- |
| `~` | Água por explorar |
| `#` | Navio intacto (apenas visível no teu porto) |
| `O` | Tiro na água (erro) |
| `X` | Fogo! Acerto num navio |

---

## 🧠 Como funciona a IA do Bot

Em vez de escolher casas puramente aleatórias o jogo todo, o Bot funciona em dois estados:

1. **Exploração:** Dispara para coordenadas aleatórias que ainda não estejam no seu histórico (`bot_tiros_realizados`).
2. **Caça:** Assim que acerta num navio (`#`), adiciona as 4 casas adjacentes válidas (cima, baixo, esquerda, direita) por ordem baralhada a uma fila prioritária (`bot_acertos_pendentes`) para tentar terminar de afundar o barco.

---

## 👨‍💻 Desenvolvimento

Projeto desenvolvido na **Escola Secundária João Gonçalves Zarco (Matosinhos)** por:

* **José Castro**
