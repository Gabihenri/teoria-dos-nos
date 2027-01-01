# AH.7.646-C15 — partição disjunta por assinatura exata de fronteira e sinal do gap

**Data:** 01/01/2027  
**Status:** homologada computacionalmente  
**CI:** `53079197430` — job `164364647181` concluído com sucesso.

## Objetivo

Refinar AH.645 construindo uma partição sem sobreposição dos 67 vértices comuns de posto quatro. Cada vértice é classificado pela assinatura exata das faces do domínio adaptado às quais pertence e pelo sinal de
\[
\Delta(v)=m_{\mathrm{trans}}(v)-m_{\mathrm{M3}}(v).
\]

## Método

A assinatura registra cada face ativa como par (i, lado), correspondente a z_i=0 ou z_i=1. Os vértices interiores recebem a assinatura vazia. Cada vértice é atribuído a exatamente uma assinatura e a exatamente uma classe de sinal (positivo, nulo ou negativo). A enumeração usa os dados racionais exatos dos scaffolds finitos.

## Resultado

- Vértices comuns particionados: **67**.
- Assinaturas distintas: **47**.
- Sinal positivo: **57**.
- Sinal nulo: **9**.
- Sinal negativo: **1**.
- A partição é disjunta e reconcilia exatamente os 67 vértices.
- O único caso negativo tem assinatura `((0,0),(1,1),(3,1))), isto é, pertence às faces z₀=0, z₁=1 e z₃=1.
- Há 3 vértices interiores, todos com gap positivo.
- A CI confirmou que nenhuma assinatura contém mais de quatro faces e que as contagens da partição somam 67.

## Interpretação e limites

A classificação por assinatura de fronteira remove a sobreposição presente nas tabelas face a face de AH.645: cada vértice é contado uma única vez. O resultado confirma que a predominância de gaps positivos não depende de somar perfis sobrepostos; ela persiste na partição exata dos 67 vértices comuns.

**Conclusão demonstrada computacionalmente:** a partição por assinatura de faces e sinal do gap é exata, disjunta e completa para o conjunto finito analisado.

**Limite:** trata-se apenas dos vértices comuns de posto quatro e das faces do domínio adaptado. Não determina o poset completo de faces, as colagens toroidais nem equivalência ou não-equivalência topológica global.

## Reprodutibilidade

- Verificador: `verificadores/ah7646_c15_boundary_signature_gap_partition.py`
- Workflow: `.github/workflows/ah7646-c15-boundary-signature-gap-partition.yml`
- CI: `53079197430` — sucesso.
