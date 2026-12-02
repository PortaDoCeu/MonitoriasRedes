# ADR-011: Linha de base por janela

**Status:** Aceita

## Contexto

Regras que olham um evento de cada vez (quem escreveu, que operação, que resposta) pegam o que está fora da política, mas não percebem boa parte das falhas de comunicação, porque muitas delas aparecem como **ausência** de tráfego: perguntas sem resposta, ou nenhuma pergunta. Nenhum evento isolado mostra isso. A aula de diagnóstico ([aula_ids](../aula_ids/)) parte justamente da linha de base, o tráfego normal da planta, e precisa que o sensor também saiba compará-la.

Numa rede de CLPs, a linha de base é estável: os mesmos pares, as mesmas operações, no mesmo ritmo. A `Janela` de 10 s ([ADR-008](ADR-008-alertas-e-estatisticas.md)) já resume exatamente isso.

## Alternativas consideradas

| Alternativa | Prós | Contras |
|---|---|---|
| **Comparar cada janela de 10 s com o retrato da linha de base** | Reaproveita a janela; poucas linhas; independe da causa | Avisa só quando a janela fecha (até 20 s); não diz qual pergunta ficou sem resposta |
| "Pergunta sem resposta": varrer `PENDENTES` atrás de pergunta mais velha que N s | Rápido (2 s); aponta a pergunta exata | Não pega o cliente que nem chega a perguntar; precisa de relógio em `avaliar` |
| Deixar falha de comunicação para o Wireshark | Nada a mudar | O sensor fica cego justamente para o que a operação mais sente |

## Decisão

- Na versão Python da aula, uma função recebe o resumo de cada janela que fecha (`Counter` por `(origem, destino, protocolo, operação)`) e o compara com o retrato da linha de base levantado com a operação.
- No C, a linha de base é uma tabela `const` no firmware, conferida pelo módulo `stats` ao fechar a janela ([ADR-007](ADR-007-regras-compiladas.md)).

## Justificativa

A comparação com a janela transforma o retrato que a turma tira no Wireshark em código, e é a versão escrita à mão do que o modelo do TCC aprende sozinho: o comportamento normal.

## Consequências

- Positivas: o sensor passa a avisar o que só aparece no conjunto do tráfego, não num evento.
- Negativas: a linha de base é por planta e precisa ser levantada com a operação; toda mudança legítima no tráfego aparece como diferença; o alerta atrasa até uma janela inteira; se **todo** o tráfego parar, nenhuma janela fecha e nada é avisado (no C, o fechamento da janela é por relógio, não por evento).

## Relacionadas

[ADR-007](ADR-007-regras-compiladas.md), [ADR-008](ADR-008-alertas-e-estatisticas.md), [ADR-009](ADR-009-versao-de-aula-python.md)
