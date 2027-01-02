# Auditoria do Capítulo 16 — subgrupo periférico do trevo

**Data:** 02/01/2027  
**Fonte:** docs/pesquisa/16-periferia-complemento-trevo.md  
**Classificação:** CORRIGIR/VERIFICAR REFERÊNCIAS antes da liberação.

## 1. Grupo e elemento central

A fonte usa G=<x,y | xyx=yxy> ≅ <a,b | a²=b³>, com z=a²=b³=(xy)³. A abelianização dá [z]=6[μ], tomando μ=x como meridiano positivo.

## 2. Fibra regular e longitude

A identificação clássica da fibra regular do exterior de T(2,3) com a inclinação 6μ+λ depende da convenção de orientação e da longitude preferida. Sob essa convenção, z=μ⁶λ, portanto λ=μ⁻⁶z. Essa igualdade não pode ser deduzida apenas do fato de z ser central ou de sua abelianização; requer a identificação topológica da fibra regular na periferia. A fonte reconhece essa dependência, mas precisa de referência precisa para a convenção adotada.

## 3. Subgrupo periférico

Se μ,λ são a base meridiano–longitude preferida do toro de fronteira, a imagem periférica é gerada por ambos e é abeliana. A injetividade de π₁(∂X)→π₁(X), e portanto P≅Z², é um fato topológico sobre o exterior do nó não trivial; não decorre só de [μ,λ]=1.

## 4. Inclinações

Para α=pμ+qλ, com gcd(p,q)=1, a distância à fibra f=6μ+λ é |p−6q|. A reescrita multiplicativa μᵖλᑫ=μᵖ⁻⁶ᑫzᑫ é formalmente correta porque z é central e λ=μ⁻⁶z. Os exemplos da tabela foram recalculados e estão corretos: distâncias 1, 6, 0, 1 e 1.

## 5. Verificador ausente

A fonte afirma que “o verificador” checa relações e aritmética, mas não foi encontrado em simulacoes/certificado_periferia_trevo.py no branch main. Não se deve atribuir certificação computacional até localizar o arquivo real ou corrigir a documentação. Esta é uma pendência objetiva.

## 6. Decisão

O cálculo de distâncias e a álgebra formal estão corretos sob a identificação periférica clássica explicitada. Conversão LaTeX de trabalho autorizada com nota sobre ausência do verificador. Referência topológica precisa, localização do script/verificador, compilação e inspeção visual permanecem pendentes. Não há alegação de originalidade.
