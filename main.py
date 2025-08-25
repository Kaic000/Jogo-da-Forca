
import json, random
from pathlib import Path

PALAVRAS = [
    ("python", "Linguagem de programação"),
    ("computador", "Dispositivo eletrônico"),
    ("internet", "Rede mundial"),
    ("algoritmo", "Sequência de passos"),
]
SAVE = Path("forca_scores.json")

class Forca:
    def __init__(self, max_erros=6):
        self.max_erros = max_erros
        self.pontos = self._carregar_pontos()

    def _carregar_pontos(self):
        if SAVE.exists():
            try:
                return json.loads(SAVE.read_text(encoding="utf-8"))
            except:
                return {}
        return {}

    def _salvar_pontos(self):
        SAVE.write_text(json.dumps(self.pontos, ensure_ascii=False, indent=2), encoding="utf-8")

    def jogar(self, jogador: str):
        palavra, dica = random.choice(PALAVRAS)
        certas, usadas, erros = set(), set(), 0
        while erros < self.max_erros:
            exibida = " ".join([l if l in certas else "_" for l in palavra])
            print(f"\nPalavra: {exibida}   (Dica: {dica})   Erros: {erros}/{self.max_erros}")
            if set(palavra).issubset(certas):
                print("🎉 Você venceu!")
                self.pontos[jogador] = self.pontos.get(jogador, 0) + 10
                self._salvar_pontos()
                break
            chute = input("Letra ou '!' para arriscar a palavra: ").lower().strip()
            if not chute: 
                print("Digite algo.")
                continue
            if chute == "!":
                palpite = input("Qual a palavra? ").lower().strip()
                if palpite == palavra:
                    print("🎉 Acertou direto!")
                    self.pontos[jogador] = self.pontos.get(jogador, 0) + 15
                    self._salvar_pontos()
                    break
                else:
                    print("Errou o palpite. +2 erros.")
                    erros += 2
                    continue
            if len(chute) != 1 or not chute.isalpha():
                print("Digite apenas uma letra.")
                continue
            if chute in usadas:
                print("Você já tentou essa.")
                continue
            usadas.add(chute)
            if chute in palavra:
                certas.add(chute)
                print("Boa!")
            else:
                erros += 1
                print("Não tem essa letra.")
        else:
            print(f"💀 Você perdeu. A palavra era '{palavra}'.")
        self._mostrar_ranking()

    def _mostrar_ranking(self, top=5):
        if not self.pontos:
            print("Sem pontuações ainda.")
            return
        print("\n🏆 Ranking:")
        for i, (j, p) in enumerate(sorted(self.pontos.items(), key=lambda x: -x[1])[:top], 1):
            print(f"{i:02d}. {j} — {p} pts")

def main():
    print("=== Forca Avançado ===")
    jogador = input("Seu nome: ").strip() or "Jogador"
    jogo = Forca()
    while True:
        jogo.jogar(jogador)
        if input("Jogar novamente? (s/n) ").lower().startswith("n"):
            break

if __name__ == "__main__":
    main()
