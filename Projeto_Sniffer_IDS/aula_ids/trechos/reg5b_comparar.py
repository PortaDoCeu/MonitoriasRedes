def comparar(resumo):
    """Compara uma janela que acabou com a linha de base."""
    vistos = set(resumo)
    alertas = []
    for fluxo in sorted(LINHA_DE_BASE - vistos):
        alertas.append(("R05", "MEDIA",
                        "fluxo da linha de base sumiu", fluxo))
    for fluxo in sorted(vistos - LINHA_DE_BASE):
        alertas.append(("R06", "BAIXA",
                        "fluxo fora da linha de base", fluxo))
    return alertas
