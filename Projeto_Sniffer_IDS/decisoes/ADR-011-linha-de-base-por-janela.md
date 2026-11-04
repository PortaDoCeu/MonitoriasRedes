# ADR-011: Linha de base por janela (R05 e R06)

**Status:** Aceita

## Contexto

As regras R01 a R04 olham um evento de cada vez: quem escreveu, que operação, que resposta. Elas pegam o que está fora da política, mas não percebem boa parte das falhas de comunicação, porque muitas delas aparecem como **ausência** de tráfego: perguntas sem resposta, ou nenhuma pergunta. Nenhum evento isolado mostra isso. A aula de diagnóstico ([aula_ids](../aula_ids/)) parte justamente da linha de base, o tráfego normal da planta, e precisa que o sensor também saiba compará-la.

Numa rede de CLPs, a linha de base é estável: os mesmos pares, as mesmas operações, no mesmo ritmo. A `Janela` de 10 s ([ADR-008](ADR-008-alertas-e-estatisticas.md)) já resume exatamente isso.

## Alternativas consideradas

| Alternativa | Prós | Contras |
|---|---|---|
| **Comparar cada janela de 10 s com um conjunto fixo de fluxos esperados** | Pega fluxo que sumiu, qualquer que seja a causa, e fluxo novo; reaproveita a janela; poucas linhas | Avisa só quando a janela fecha (até 20 s); não diz qual pergunta ficou sem resposta |
| "Pergunta sem resposta": varrer `PENDENTES` atrás de pergunta mais velha que N s | Rápido (2 s); aponta a pergunta exata | Não pega o cliente que nem chega a perguntar; precisa de relógio em `avaliar` |
| Deixar falha de comunicação para o Wireshark | Nada a mudar | O sensor fica cego justamente para o que a operação mais sente |

## Decisão

- Na versão Python da aula: `LINHA_DE_BASE` é um conjunto de fluxos `(origem, destino, protocolo, operação)`, ao lado do `ATIVOS`, e `comparar(resumo)` roda quando a janela fecha.
- **R05 (média):** fluxo da linha de base ausente na janela. Falha de comunicação.
- **R06 (baixa):** fluxo presente na janela e fora da linha de base. Algo novo, autorizado ou não.
- No C, a linha de base é uma tabela `const flow_t BASELINE[]` no firmware, conferida pelo módulo `stats` ao fechar a janela ([ADR-007](ADR-007-regras-compiladas.md)).
- A numeração segue a da aula (R01 a R04). Ela não coincide com a tabela da [Arquitetura, seção 8](../Arquitetura.md#8-regras-iniciais) nem com `sensor/regras.py`, que já usam outra numeração; `sensor/` não muda.

## Justificativa

A comparação com a janela transforma o retrato que a turma tira no Wireshark em código, e é a versão escrita à mão do que o modelo do TCC aprende sozinho: o comportamento normal. A mesma regra pega falhas de causas diferentes, desde que interrompam um fluxo, e o R06 separa "fora da linha de base" de "fora da política": uma novidade que a política permite gera R06 sem nenhum alerta de R01 a R04.

## Consequências

- Positivas: o sensor passa a avisar falha de comunicação; o R06 mostra novidades que a política permite, para alguém confirmar.
- Negativas: a linha de base é por planta e precisa ser levantada com a operação; toda mudança legítima que crie um fluxo novo gera R06; o alerta atrasa até uma janela inteira; se **todo** o tráfego parar, nenhuma janela fecha e nada é avisado (no C, o fechamento da janela é por relógio, não por evento).

## Verificação

- `linha_de_base.pcap` não gera nenhum R05 nem R06.
- Tirar um fluxo de `LINHA_DE_BASE` e rodar na mesma captura gera um R06 por janela para aquele fluxo.
- Uma captura com um fluxo interrompido por mais de 20 s gera R05 para ele.

## Relacionadas

[ADR-007](ADR-007-regras-compiladas.md), [ADR-008](ADR-008-alertas-e-estatisticas.md), [ADR-009](ADR-009-versao-de-aula-python.md)
