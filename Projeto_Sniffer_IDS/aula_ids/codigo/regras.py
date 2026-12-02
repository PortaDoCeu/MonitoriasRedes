from collections import Counter

# Versão da branch da prova: as regras da aula foram retiradas.
# Uma regra recebe um Evento e devolve True quando ele deve gerar alerta.
# (código, nível, texto, função)
REGRAS = []


def avaliar(ev):
    alertas = []
    for codigo, nivel, texto, regra in REGRAS:
        if regra(ev):
            alertas.append((codigo, nivel, texto))
    return alertas


class Janela:
    """Conta eventos por (origem, destino, protocolo, operação)."""

    def __init__(self, segundos=10):
        self.segundos = segundos
        self.inicio = None
        self.contagem = Counter()

    def adicionar(self, ev):
        resumo = None
        if self.inicio is None:
            self.inicio = ev.ts
        elif ev.ts - self.inicio >= self.segundos:
            resumo = self.contagem          # a janela acabou
            self.inicio, self.contagem = ev.ts, Counter()
        chave = (ev.origem, ev.destino, ev.protocolo, ev.operacao)
        self.contagem[chave] += 1
        return resumo


def comparar(resumo):
    """Compara uma janela que acabou com a linha de base. Devolve [(código, nível, texto, fluxo)]."""
    return []


if __name__ == "__main__":
    from captura import ler_arquivo
    from protocolos import decodificar
    for seg in ler_arquivo("exemplo.pcap"):
        ev = decodificar(seg)
        if ev:
            for alerta in avaliar(ev):
                print(alerta, ev)
