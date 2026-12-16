# Etapa 583-BL — certificados construtivos no submódulo de Fox sobre F5

**Data:** 16/12/2026  
**Ponto de partida verificado:** HEAD b8e278905e5c8117f7b600d4b06d11d934a4723a, branch main.  
**Estado:** cálculo implementado; resultados dependem da CI e do certificado JSON.

## 1. Pergunta

A Etapa 583-BK decidiu por eliminação que as 1.836 palavras candidatas passam no teste de pertinência ao submódulo de Fox. Esta etapa torna essa decisão construtiva: para cada vetor de derivadas de Fox, produzir coeficientes explícitos em relação à base escalonada de 296 vetores que gera o submódulo.

## 2. Construção

Mantém-se exatamente a representação fiel de H=S5×S5 em 25 pares ordenados, sobre F5, os três relatores, a entrada arquivada dos 612 mapas e a convenção de derivadas de Fox da Etapa 583-BK.

Se M é o submódulo gerado pelas translações dos vetores dos relatores, a Etapa BK encontrou dim M=296. Para cada palavra w, a etapa atual resolve

d(w) = sum_p c_p(w)b_p, com c_p(w) em F5,

onde b_p são os vetores da base escalonada indexados pelos pivôs.

O verificador reconstrói cada vetor a partir dos coeficientes e exige igualdade exata, coordenada a coordenada, em F5. Não basta repetir o teste booleano de pertinência.

## 3. Certificado dual

A base escalonada também permite construir o anulador dual

M^perp = {lambda : lambda(m)=0 para todo m em M}.

Sua dimensão deve ser 1875-296=1579. O programa constrói uma base explícita do anulador e verifica que cada funcional anula cada vetor da base de M. A decomposição construtiva dos candidatos então certifica que todos os funcionais do anulador também se anulam nos vetores candidatos.

## 4. Critério e limite

Um certificado d(w) em M é apenas uma afirmação linear na representação finita escolhida. Pela identidade de Fox, a não pertinência poderia excluir uma palavra do fecho normal dos relatores; a pertinência não prova que a palavra pertença ao fecho normal. Não se inferem automorfismos, equivalência periférica, originalidade ou prioridade.

## 5. Resultado

Os totais, hashes, coeficientes e dimensões finais serão registrados somente a partir do artefato JSON produzido pela CI aprovada. Até a homologação, nenhum resultado numérico adicional é declarado.

O estudo permanece em andamento; a bibliografia é preliminar.
