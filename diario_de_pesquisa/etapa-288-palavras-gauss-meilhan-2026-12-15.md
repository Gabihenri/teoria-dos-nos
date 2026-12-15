# Etapa 288 — Palavras de Gauss over/under do diagrama de Meilhan — 15/12/2026

## 1. Objetivo

A Etapa 287 construiu uma tabela de incidências dos seis cruzamentos a partir das relações de Wirtinger do Exemplo 3.6 de Meilhan. Nesta etapa, usamos a decomposição dos componentes nos arcos (m_i,n_i) para reconstruir a ordem cíclica dos encontros ao percorrer cada componente.

Fonte primária: J.-B. Meilhan, *Linking number and Milnor invariants*, Exemplo 3.6, página impressa 4, figura e apresentação de Wirtinger. PDF: https://arxiv.org/pdf/1812.03319.

## 2. Método de reconstrução

Em cada componente, as transições inferiores definem o percurso dirigido:
[
m_i\longrightarrow n_i\longrightarrow m_i.
]
Cada um dos seis arcos (m_i,n_i) aparece como arco superior em exatamente uma das seis relações de Wirtinger. Assim, cada arco contém um encontro do tipo O (passagem por cima) entre os seus extremos inferiores.

Usamos U para um encontro em que o componente percorrido passa por baixo e O para um encontro em que passa por cima. Começando na transição inferior que termina no arco (m_i), percorremos o arco (m_i), registramos seu encontro O, atravessamos o próximo cruzamento inferior, e repetimos no arco (n_i).

## 3. Palavras de Gauss cíclicas

A reconstrução fornece:

[
egin{aligned}
G_1&=(C6_U,C2_O,C1_U,C4_O),\\
G_2&=(C4_U,C3_O,C2_U,C5_O),\\
G_3&=(C5_U,C1_O,C3_U,C6_O).
end{aligned}
]

A escolha do ponto inicial em cada palavra é convencional; cada palavra é cíclica. O sentido de percurso é o determinado pelas transições inferiores usadas nas relações.

Em forma de tabela:

| Componente | Sequência cíclica |
|---|---|
| 1 | C6(U), C2(O), C1(U), C4(O) |
| 2 | C4(U), C3(O), C2(U), C5(O) |
| 3 | C5(U), C1(O), C3(U), C6(O) |

## 4. Verificações exatas

O script `scripts/borromean_meilhan_gauss_word.py` verifica:
- há seis cruzamentos e três componentes;
- cada componente possui quatro encontros;
- há doze encontros no total;
- cada cruzamento aparece exatamente duas vezes no conjunto das três palavras;
- cada cruzamento aparece uma vez como U e uma vez como O.

Portanto, a codificação é consistente com a tabela de incidências e com os seis arcos da apresentação.

## 5. Correção terminológica importante da Etapa 287

A auditoria desta etapa identificou uma imprecisão de nomenclatura na Etapa 287: os valores (+1) e (-1) usados nas relações são **expoentes de conjugação** na forma algébrica adotada. Não são, sem análise adicional das orientações tangentes no plano, os sinais de cruzamento (writhe) do diagrama orientado.

O script e o certificado da Etapa 287 foram corrigidos para usar `conjugation_epsilon`. Nenhum sinal de writhe é afirmado nesta pesquisa.

## 6. O que foi e não foi estabelecido

**Estabelecido:** palavras cíclicas de encontros com informação over/under, derivadas das transições dos arcos e verificadas por código.

**Ainda não estabelecido:**
- sinais orientados de writhe;
- um sistema completo de rotações locais/rotação planar independente;
- isotopia ambiente marcada entre o diagrama de Meilhan e o modelo de Ibarra–Mathews–Purcell;
- correspondência de qualquer (m_i) com a cúspide *knot strand*.

A palavra de Gauss registra ordem e tipo de passagem, mas não deve ser usada como substituta de uma prova de isotopia entre diagramas.

## 7. Reprodutibilidade

- Script: `scripts/borromean_meilhan_gauss_word.py`
- Certificado: `certificados/borromean_meilhan_gauss_words.json`
- O script foi incluído no workflow de CI.

## 8. Próxima etapa — Etapa 289

Usar as palavras de Gauss e a incidência de cruzamentos para construir uma representação combinatória do diagrama como grafo de 4-valentes com emparelhamentos de meias-arestas. Determinar quais dados adicionais (orientação local e rotação cíclica em cada vértice) são necessários para certificar a imersão na esfera e os sinais de writhe, sem assumir que a palavra de Gauss, isoladamente, já prova planaridade.

## 9. Classificação

- **Resultado:** palavras cíclicas over/under para as três componentes, verificadas combinatoriamente.
- **Correção:** expoentes de conjugação não são identificados com sinais de writhe.
- **Não demonstrado:** isotopia marcada para a triangulação semissimplicial.
- **Originalidade/prioridade:** nenhuma reivindicação.
