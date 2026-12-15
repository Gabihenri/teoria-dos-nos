# Etapa 287 — Codificação das incidências dos seis cruzamentos de Meilhan — 15/12/2026

## 1. Fonte e objetivo

Fonte primária: J.-B. Meilhan, *Linking number and Milnor invariants*, Exemplo 3.6, página impressa 4. A Figura apresenta os Borromeanos com três componentes numerados e seis arcos rotulados; o texto imediatamente acima fornece a apresentação de Wirtinger correspondente.

PDF: https://arxiv.org/pdf/1812.03319

O objetivo foi converter as seis relações de conjugação em uma tabela explícita de incidências de cruzamento, sem confundir essa tabela com uma transcrição planar completa.

## 2. Componentes e arcos

A leitura da figura associa localmente:
- componente 1, à esquerda: arcos (m_1,n_1);
- componente 2, à direita: arcos (m_2,n_2);
- componente 3, na parte superior: arcos (m_3,n_3).

Essa é a marcação interna do desenho de Meilhan. A posição na página não é tratada como invariante topológico.

## 3. Convenção de sinal

Para tornar a tabela verificável, adotamos:
[
	ext{sinal }+1:quad u_{out}=o,u_{in},o^{-1},
]
[
	ext{sinal }-1:quad u_{out}=o^{-1},u_{in},o,
]
onde (o) é o arco sobrepassante e (u_{in},u_{out}) são os arcos inferior de entrada e saída na relação de Wirtinger.

Esta convenção algébrica é declarada explicitamente; não se deve confundi-la com uma convenção universal independente da orientação do diagrama.

## 4. Tabela de cruzamentos

| Cruzamento | Componente inferior | Arco inferior de entrada | Arco inferior de saída | Arco superior | Sinal | Relação |
|---|---:|---|---|---|---:|---|
| C1 | 1 | (m_1) | (n_1) | (m_3) | +1 | (n_1=m_3m_1m_3^{-1}) |
| C2 | 2 | (m_2) | (n_2) | (m_1) | +1 | (n_2=m_1m_2m_1^{-1}) |
| C3 | 3 | (m_3) | (n_3) | (m_2) | +1 | (n_3=m_2m_3m_2^{-1}) |
| C4 | 2 | (n_2) | (m_2) | (n_1) | −1 | (m_2=n_1^{-1}n_2n_1) |
| C5 | 3 | (n_3) | (m_3) | (n_2) | −1 | (m_3=n_2^{-1}n_3n_2) |
| C6 | 1 | (n_1) | (m_1) | (n_3) | −1 | (m_1=n_3^{-1}n_1n_3) |

## 5. Auditoria combinatória

O verificador executa as seguintes verificações exatas:
1. existem seis cruzamentos distintos;
2. cada cruzamento inferior liga arcos pertencentes ao mesmo componente;
3. o arco superior pertence a um componente diferente;
4. os três ciclos dirigidos de arcos inferiores são
   [
   m_1\to n_1\to m_1,\quad
   m_2\to n_2\to m_2,\quad
   m_3\to n_3\to m_3;
   ]
5. cada um dos seis rótulos ocorre exatamente uma vez como arco inferior de entrada, uma vez como arco inferior de saída e uma vez como arco superior;
6. as seis equações reconstruídas coincidem literalmente com as relações de Wirtinger transcritas.

O padrão de sinais resultante, na convenção declarada, é ((+,+,+,-,-,-)).

## 6. Limites — o que ainda não é uma transcrição planar completa

A tabela é uma codificação de incidências de Wirtinger, não um código de Gauss planar completo. Ainda não registramos, de forma independente e auditável, a ordem cíclica de todos os encontros de cruzamento ao percorrer cada componente, nem uma realização combinatória do diagrama em uma esfera orientada.

Também não foi construída uma isotopia marcada entre o diagrama de Meilhan e a decomposição de Ibarra–Mathews–Purcell. Portanto, a tabela não permite escolher qual (m_i) corresponde à cúspide *knot strand*.

## 7. Arquivos e reprodutibilidade

Verificador: `scripts/borromean_meilhan_crossing_incidence.py`.

Certificado de dados: `certificados/borromean_meilhan_crossing_incidence.json`.

O script foi adicionado ao workflow de CI, junto dos verificadores anteriores.

## 8. Próxima etapa — Etapa 288

Completar a estrutura planar: transcrever a ordem cíclica de incidências ao longo dos três componentes, as orientações e os dados de sobreposição da projeção; então verificar se a tabela de cruzamentos define o diagrama de Meilhan sem ambiguidades. Só depois comparar essa estrutura planar com o diagrama de decomposição em dois *crossing circles* e uma *knot strand*.

## 9. Classificação

- **Resultado:** tabela de incidências dos seis cruzamentos, derivada das relações de Wirtinger e verificada por código.
- **Não demonstrado:** código de Gauss planar completo, isotopia marcada entre as duas fontes ou atribuição de (m_i) à cúspide strand.
- **Originalidade/prioridade:** nenhuma reivindicação; trata-se da formalização verificável de uma apresentação publicada.


## Errata terminológica — Etapa 288

Os valores (+1) e (-1) na tabela da Etapa 287 são expoentes de conjugação na forma das relações de Wirtinger, não sinais orientados de cruzamento (writhe). O script e o certificado foram corrigidos para nomeá-los `conjugation_epsilon`. Não há atribuição de writhe nesta etapa.
