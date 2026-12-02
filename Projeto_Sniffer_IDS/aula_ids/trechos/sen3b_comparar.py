    if resumo:                      # a janela acabou: compara
        for codigo, nivel, texto, fluxo in comparar(resumo):
            contadores["alertas"] += 1
            print(f"  !!! {codigo} {nivel}: {texto}")
            print("     ", *fluxo)
