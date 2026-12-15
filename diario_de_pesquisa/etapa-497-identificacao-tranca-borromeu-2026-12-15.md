# Etapa 497 — identificação da trança dos anéis de Borromeu — 15/12/2026

## Objetivo

Identificar topologicamente a candidata de três fios recuperada na Stage 495, sem deduzir o tipo do enlace apenas do número de componentes ou dos números de enlace par a par.

## Candidata

`β=(σ₁σ₂⁻¹)³ ∈ B₃`, com seis cruzamentos.

A auditoria exata da palavra confirma:
- permutação final identidade;
- três ciclos da permutação, portanto três componentes no fecho padrão;
- soma algébrica dos cruzamentos mistos igual a zero para cada par;
- números de enlace par a par iguais a zero;
- writhe total zero.

## Identificação topológica externa

A identificação não depende somente dos testes acima. Fiedler e Kurlin, em *Recognizing Trace Graphs of Closed Braids*, Osaka Journal of Mathematics 47 (2010), Exemplo 6.2, pp. 906–907, afirmam explicitamente que os fechos das 3-tranças `(σ₁σ₂⁻¹)³` e `σ₁²σ₂²σ₁⁻²σ₂⁻²` são enlaces de Borromeu; os autores também afirmam que as tranças são conjugadas. Portanto, o fecho padrão da candidata Stage 495 é o enlace de Borromeu.

A referência fornece a identificação diagramática/topológica. O script local não tenta substituir essa prova por um classificador numérico nem por uma busca limitada de movimentos.

## Invariante triplo de Milnor

A Etapa 185 já transcreveu, a partir do Exemplo 3.6 de Jean-Baptiste Meilhan, *Linking number and Milnor invariants*, arXiv:1812.03319, as três longitudes preferidas:
[
egin{aligned}
λ₁&=m₃^{-1}m₂m₃m₂^{-1},\
λ₂&=m₁^{-1}m₃m₁m₃^{-1},\
λ₃&=m₂^{-1}m₁m₂m₁^{-1}.
end{aligned}
]
Com a expansão não comutativa de Magnus `E(m_i)=1+X_i`, as partes homogêneas de grau dois são:
[
egin{aligned}
E(λ₁)&=1+X₂X₃-X₃X₂+O(3),\
E(λ₂)&=1+X₃X₁-X₁X₃+O(3),\
E(λ₃)&=1+X₁X₂-X₂X₁+O(3).
end{aligned}
]
Na orientação, basamento e convenção registrados na Etapa 185, o coeficiente de `X₁X₂` em `E(λ₃)` é `μ₁₂₃=+1`. O valor não nulo confirma a interação Borromeana; o sinal depende das escolhas de orientação/convenção e não é usado como identificador absoluto do enlace não orientado.

## Verificador e certificado

- `scripts/borromean_stage497_borromean_braid_identification.py`
- `certificados/borromean_stage497_borromean_braid_identification.json`
- `.github/workflows/borromean-stage497.yml`

O verificador recalcula a permutação, os ciclos, as somas de cruzamentos mistos, os números de enlace e as três expansões de Magnus até grau quatro, comparando seus termos de grau dois com a transcrição da Etapa 185.

## Conclusão

A candidata `(σ₁σ₂⁻¹)³` está identificada como o fecho padrão dos anéis de Borromeu por referência publicada explícita. A auditoria computacional confirma os dados combinatórios básicos e reproduz o coeficiente triplo de Milnor na convenção documentada.

Isso fecha a correção de identificação iniciada na Stage 495. Não transforma as buscas de largura da DP das etapas 489–494 em resultados topológicos sobre os Borromeanos: aquelas experiências continuam ligadas às apresentações e fechos específicos que efetivamente examinaram.

A CI da branch `main` aprovou a reprodução exata do certificado (run 49595033745). Nenhuma alegação de originalidade ou prioridade é feita. A bibliografia permanece preliminar. O estudo segue em andamento.
