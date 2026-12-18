# Protocolo canônico de reconstrução de diagramas — G2, L=3

**AH.7.460 — especificação de coleta; não é uma reconstrução da figura.**

## Princípio de não circularidade
Cada dado deve apontar para evidência primária observável (arquivo, painel, região e responsável pela transcrição). Não importar IDs, rotações, over/under ou conectividades do ledger de Barnett. A comparação externa só ocorre depois de congelada a transcrição independente.

## Entidades

**Crossing:** ID estável, painel, quatro portos distintos em ordem cíclica anti-horária, pares opostos, par over e par under, sinal quando legível, orientação dos ramos quando legível, confiança e proveniência por campo. Para ordem (p0,p1,p2,p3), os pares de ramos são {p0,p2} e {p1,p3}. Over/under deve ser exatamente essa partição. Não deduzir sinal sem convenção de orientação explícita.

**Edge:** liga dois portos ou um porto a endpoint declarado. Cada porto participa de exatamente uma aresta. Orientação from→to quando observável; unknown permitido durante coleta.

**Endpoint e fechamento:** IDs e convenção de emparelhamento explícitos; fechamento nunca inferido silenciosamente.

**Panel map:** correspondência entre crossings/edges de painéis como relação com evidência e confiança. IDs iguais não implicam persistência automática.

**Reidemeister move:** tipo I/II/III, painel de origem/destino, crossings removidos/adicionados, fronteira local ordenada e alegação de que o exterior do disco de suporte é preservado. Sem correspondência dos portos de fronteira, certificado incompleto.

## Estados de evidência
- observed: diretamente legível na fonte primária.
- derived: consequência mecânica de dados observados, com regra indicada.
- ambiguous: mais de uma leitura plausível.
- unreadable: a fonte não permite leitura.

Valores desconhecidos permanecem nulos. Cada campo relevante registra source_ref, painel, região, status, confidence (0–1) e nota.

## Validações
1. IDs de crossing, portos, arestas e endpoints únicos no escopo.
2. Cada crossing tem quatro portos distintos e ordem cíclica explícita.
3. Over/under são pares opostos complementares.
4. Cada aresta consome exatamente dois portos ou um porto e endpoint.
5. Nenhum porto é usado por mais de uma aresta.
6. Componentes abertos têm endpoints declarados.
7. Correspondências entre painéis não são muitos-para-um sem operação local declarada.
8. Movimentos preservam ordem dos portos na fronteira do disco.
9. Ambiguidades não são promovidas silenciosamente a observações.
10. Verificação combinatória não prova planaridade, isotopia ambiente ou isotopia relativa à fronteira.

## Comparação externa
Somente após congelar a transcrição independente: alinhar crossings por bijeção documentada; comparar ordem cíclica até rotação, nunca reflexão sem declarar reversão do plano; comparar over/under, orientação, fechamento e conectividade. O ledger externo nunca preenche lacunas.

## Limite formal
O verificador desta etapa confere consistência sintática e combinatória local. Certificado de planaridade exige rotação de grafo completa e verificação de embedding; isotopia relativa à fronteira exige dados adicionais de tangle e prova topológica. Nenhum desses resultados é reivindicado.
