# AH.7.649-C15 — gap assinado exato por assinatura de fronteira

**Data:** 01/01/2027  
**Status:** homologada computacionalmente  
**CI:** `53080283648` — job `164368166381` concluído com sucesso.

## Objetivo

Refinar AH.646 e AH.648 cruzando cada assinatura exata de fronteira dos 67 vértices comuns com o valor inteiro assinado
\[
\Delta(v)=m_{\mathrm{trans}}(v)-m_{\mathrm{M3}}(v).
\]
A partição deve ser disjunta, preservar as 47 assinaturas e reconciliar o histograma global de AH.648.

## Resultado certificado

A tabela abaixo registra as combinações não vazias. “Interior” corresponde à assinatura vazia; cada par `(i,s)` identifica a face coordenada (z_i=s).

| Assinatura de fronteira | Δ | Vértices |
|---|---:|---:|
| interior | 2 | 1 |
| interior | 3 | 2 |
| ((0,0),) | 1 | 1 |
| ((0,0),) | 2 | 2 |
| ((0,0),(1,0)) | 1 | 1 |
| ((0,0),(1,0)) | 2 | 1 |
| ((0,0),(1,0)) | 3 | 1 |
| ((0,0),(1,0),(2,0)) | 1 | 1 |
| ((0,0),(1,0),(2,0)) | 2 | 2 |
| ((0,0),(1,0),(2,0),(3,0)) | 0 | 1 |
| ((0,0),(1,0),(2,0),(3,1)) | 1 | 1 |
| ((0,0),(1,0),(2,1)) | 2 | 1 |
| ((0,0),(1,0),(2,1),(3,1)) | 1 | 1 |
| ((0,0),(1,0),(3,0)) | 3 | 1 |
| ((0,0),(1,0),(3,1)) | 1 | 1 |
| ((0,0),(1,1)) | 0 | 1 |
| ((0,0),(1,1)) | 1 | 1 |
| ((0,0),(1,1),(2,0)) | 1 | 1 |
| ((0,0),(1,1),(2,0)) | 2 | 1 |
| ((0,0),(1,1),(2,0),(3,0)) | 0 | 1 |
| ((0,0),(1,1),(2,0),(3,1)) | 0 | 1 |
| ((0,0),(1,1),(2,1)) | 1 | 1 |
| ((0,0),(1,1),(2,1),(3,1)) | 0 | 1 |
| ((0,0),(1,1),(3,0)) | 1 | 1 |
| ((0,0),(1,1),(3,1)) | -1 | 1 |
| ((0,0),(2,0)) | 1 | 1 |
| ((0,0),(2,0)) | 2 | 2 |
| ((0,0),(2,0),(3,0)) | 0 | 1 |
| ((0,0),(2,0),(3,1)) | 0 | 1 |
| ((0,0),(2,1)) | 2 | 2 |
| ((0,0),(2,1),(3,1)) | 0 | 1 |
| ((0,0),(3,0)) | 3 | 1 |
| ((0,0),(3,1)) | 0 | 1 |
| ((0,1),(1,0),(2,0),(3,0)) | 2 | 1 |
| ((0,1),(1,0),(3,0)) | 3 | 1 |
| ((0,1),(2,0),(3,0)) | 2 | 1 |
| ((0,1),(3,0)) | 3 | 1 |
| ((1,0),) | 2 | 1 |
| ((1,0),) | 3 | 2 |
| ((1,0),(2,0)) | 2 | 2 |
| ((1,0),(2,0)) | 3 | 1 |
| ((1,0),(2,0),(3,0)) | 2 | 1 |
| ((1,0),(2,0),(3,1)) | 2 | 1 |
| ((1,0),(2,1)) | 2 | 1 |
| ((1,0),(2,1),(3,1)) | 3 | 1 |
| ((1,0),(3,0)) | 3 | 1 |
| ((1,0),(3,1)) | 3 | 1 |
| ((1,1),(2,0)) | 1 | 1 |
| ((1,1),(2,0)) | 2 | 1 |
| ((1,1),(2,0),(3,1)) | 1 | 1 |
| ((1,1),(3,1)) | 1 | 1 |
| ((2,0),) | 1 | 1 |
| ((2,0),) | 2 | 1 |
| ((2,0),) | 3 | 1 |
| ((2,0),(3,0)) | 2 | 1 |
| ((2,0),(3,1)) | 1 | 1 |
| ((2,1),) | 2 | 1 |
| ((2,1),(3,1)) | 2 | 1 |
| ((3,0),) | 3 | 1 |
| ((3,1),) | 1 | 1 |

A auditoria certificou:
- 67 vértices comuns, repartidos em 47 assinaturas distintas;
- soma das contagens da tabela igual a 67;
- histograma global assinado: \(\Delta=-1:1,\ 0:9,\ 1:17,\ 2:25,\ 3:15\);
- no máximo quatro faces na assinatura de qualquer vértice;
- exatamente um vértice com gap negativo, de assinatura `((0,0),(1,1),(3,1))).

## Interpretação e limites

A tabela torna explícito onde cada valor de multiplicidade excedente ocorre, sem sobrepor vértices: cada vértice pertence a uma única assinatura exata. O resultado confirma e refina AH.646–AH.648, inclusive o histograma absoluto corrigido em AH.648: (|\Delta|=0:9, 1:18, 2:25, 3:15).

**Conclusão demonstrada computacionalmente:** a partição por assinatura de fronteira e gap assinado reconcilia exatamente os 67 vértices comuns.

**Limite:** a análise é restrita aos vértices comuns de posto quatro e aos dois scaffolds finitos recortados no domínio adaptado. Não determina o poset completo de faces, as colagens toroidais nem equivalência ou não-equivalência topológica global.

## Reprodutibilidade

- Verificador: `verificadores/ah7649_c15_exact_gap_by_boundary_signature.py`
- Workflow: `.github/workflows/ah7649-c15-exact-gap-by-boundary-signature.yml`
- CI: `53080283648` — sucesso; saída `PASS`.
