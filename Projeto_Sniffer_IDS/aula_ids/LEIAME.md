# Aula de diagnóstico: linha de base, falhas e tráfego fora da política

Continuação da aula do sensor (`../aula/`). A turma usa o Wireshark e o sensor para reconhecer a
linha de base de uma planta em operação e investigar dez capturas, cada uma com uma diferença.
Depois, escreve uma regra nova que compara cada janela de 10 s com a linha de base
([ADR-011](../decisoes/ADR-011-linha-de-base-por-janela.md)).

## Arquivos

```
slides_diagnostico.tex/.pdf   slides (Beamer 16:9, mesmo tema das aulas anteriores)
ficha_investigacao.tex/.pdf   ficha da dupla: retrato da linha de base e um quadro por caso
capturas/                     linha_de_base.pcap e caso_01.pcap a caso_10.pcap
trechos/                      o que a turma digita (regra nova) e o quadro em C
codigo/                       o sensor da aula anterior com a regra nova (ponto de checagem)
montar_codigo.py              junta aula/trechos + trechos/ em codigo/
montar_pasta_aluno.py         gera pasta_aluno/ e pasta_aluno.zip para os PCs
```

Fica só no computador do monitor (`.gitignore`): o gerador das capturas, a conferência
automática, o teste de Unit ID e o guia do monitor com os gabaritos.

## Montar

```
python montar_codigo.py
python montar_pasta_aluno.py
xelatex slides_diagnostico.tex     (duas vezes)
xelatex ficha_investigacao.tex
```

## Rodar o sensor numa captura

Na pasta do aluno (ou em `codigo/`, trocando `capturas` por `..\capturas`):

```
python sensor.py --arquivo capturas\linha_de_base.pcap
python sensor.py --arquivo capturas\caso_01.pcap --quieto
```
