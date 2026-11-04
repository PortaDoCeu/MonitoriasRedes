"""Monta a pasta que vai em cada PC do laboratório na aula de diagnóstico (e um .zip dela).

    python montar_pasta_aluno.py   -> aula_ids/pasta_aluno/ e aula_ids/pasta_aluno.zip

Conteúdo: capturas/ (linha de base e casos), o sensor da aula anterior (aula/codigo, sem a
regra nova: a turma digita em sala), a ficha e um LEIAME. Não vão: o gerador dos casos,
o guia do monitor e nada com gabarito.
"""

import shutil
from pathlib import Path

AULA = Path(__file__).resolve().parent
PROJETO = AULA.parent
PASTA = AULA / "pasta_aluno"

LEIAME = """Aula: diagnóstico de uma rede industrial

Nesta pasta:
  capturas/              linha_de_base.pcap e caso_01.pcap a caso_10.pcap
  captura.py, protocolos.py, regras.py, sensor.py
                         o sensor da aula anterior, pronto
  ficha_investigacao.pdf a ficha (a dupla preenche a versão impressa)

Preparação (no terminal, dentro desta pasta):
  python -m venv .venv
  .venv\\Scripts\\activate
  pip install scapy

Rodar o sensor numa captura:
  python sensor.py --arquivo capturas\\linha_de_base.pcap
  python sensor.py --arquivo capturas\\caso_01.pcap --quieto

As capturas abrem também no Wireshark (File > Open).
"""

if PASTA.exists():
    shutil.rmtree(PASTA)
(PASTA / "capturas").mkdir(parents=True)

for pcap in sorted((AULA / "capturas").glob("*.pcap")):
    shutil.copy(pcap, PASTA / "capturas" / pcap.name)
for nome in ("captura.py", "protocolos.py", "regras.py", "sensor.py"):
    shutil.copy(PROJETO / "aula" / "codigo" / nome, PASTA / nome)
shutil.copy(AULA / "ficha_investigacao.pdf", PASTA / "ficha_investigacao.pdf")
(PASTA / "LEIAME.txt").write_text(LEIAME, encoding="utf-8")

shutil.make_archive(str(AULA / "pasta_aluno"), "zip", PASTA)
print("gerado:", PASTA, "e", AULA / "pasta_aluno.zip")
