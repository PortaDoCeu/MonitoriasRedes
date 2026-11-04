"""Junta os trechos no sensor da aula de diagnóstico: o da aula 1 mais a linha de base (R05, R06).

    python montar_codigo.py      -> gera aula_ids/codigo/*.py e copia o exemplo.pcap

Os trechos novos ou alterados ficam em aula_ids/trechos/; o resto vem de aula/trechos/,
que não é tocado. Um trecho com o mesmo nome nas duas pastas: vale o de aula_ids/.
"""

import shutil
from pathlib import Path

AULA = Path(__file__).resolve().parent
PROJETO = AULA.parent
PASTAS = [AULA / "trechos", PROJETO / "aula" / "trechos"]   # nessa ordem de preferência
DESTINO = AULA / "codigo"

ORDEM = {
    "captura.py": ["cap1_segmento", "cap2_para_segmento", "cap3_ler_capturar", "cap4_teste"],
    "protocolos.py": ["pro1_evento", "pro2a_str", "pro2b_apoio", "pro3_modbus_cabecalho",
                      "pro4a_modbus_pergunta", "pro4b_modbus_resposta", "pro6_s7_camadas",
                      "pro7a_s7_cabecalho", "pro7b_s7_pergunta", "pro8_s7_resposta",
                      "pro5_teste"],
    "regras.py": ["reg1a_inventario", "reg1b_regras", "reg2_avaliar", "reg3_janela",
                  "reg5a_linha_de_base", "reg5b_comparar", "reg4_teste"],
    "sensor.py": ["sen1a_imports", "sen1b_ao_receber", "sen2_iniciar", "sen3_analisar", "sen3b_comparar",
                  "sen4a_main", "sen4b_laco", "sen5_fim"],
}

# Trechos que continuam a função ou classe do trecho anterior: sem linhas em branco extras.
CONTINUACAO = {"pro2a_str", "pro4a_modbus_pergunta", "pro4b_modbus_resposta", "pro7a_s7_cabecalho",
               "pro7b_s7_pergunta", "pro8_s7_resposta", "sen3b_comparar",
               "sen4b_laco", "sen5_fim"}


def ler(nome):
    for pasta in PASTAS:
        arquivo = pasta / f"{nome}.py"
        if arquivo.exists():
            return arquivo.read_text(encoding="utf-8").rstrip("\n")
    raise FileNotFoundError(nome)


DESTINO.mkdir(exist_ok=True)
for arquivo, trechos in ORDEM.items():
    partes = []
    for nome in trechos:
        if partes:
            partes.append("\n" if nome in CONTINUACAO else "\n\n\n")
        partes.append(ler(nome))
    (DESTINO / arquivo).write_text("".join(partes) + "\n", encoding="utf-8")
    print("gerado:", DESTINO / arquivo)

shutil.copy(PROJETO / "exemplo.pcap", DESTINO / "exemplo.pcap")
