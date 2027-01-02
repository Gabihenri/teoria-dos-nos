# Auditoria do Capítulo 14 — polinômio de Alexander por cálculo de Fox

**Data:** 02/01/2027  
**Fonte:** `docs/pesquisa/14-calculo-fox-trevo.md`  
**Classificação:** CORRIGIR/VERIFICAR antes da liberação editorial.

## 1. Relator e abelianização

A apresentação declarada é (G(3_1)=\langle x,y\mid xyx=yxy\rangle), com relator reduzido
(r=xyxy^{-1}x^{-1}y^{-1}). A abelianização envia os meridianos (x,y) a (t).

## 2. Derivadas de Fox

Aplicando a regra de produto ao relator:
[
\frac{\partial r}{\partial x}
=1+xy-xyxy^{-1}x^{-1},
qquad
\frac{\partial r}{\partial y}
=x-xyxy^{-1}-r.
]
Como (\phi(r)=1), as imagens abelianizadas são
[
\phi(r_x)=1+t^2-t=t^2-t+1,
qquad
\phi(r_y)=t-t^2-1=-(t^2-t+1).
]
Os menores de ordem um da matriz de Alexander têm MCD (t^2-t+1), até unidades de Laurent. A forma simétrica é (t-1+t^{-1}), coerente com o Capítulo 13.

## 3. Verificador

O script `simulacoes/certificado_fox_trevo.py` implementa derivação Fox seguida da abelianização por expoentes inteiros. Para a palavra `xyxYXY`, as duas colunas são opostas e iguais a (1-t+t^2) e seu negativo. O script verifica a álgebra da apresentação fornecida; não prova que essa apresentação é a do grupo do trevo nem a invariância geral do ideal de Alexander.

## 4. Consequência para o gênero

O span é dois. Com a desigualdade clássica (\operatorname{span}\Delta_K\leq2g_3(K)), resulta (g_3(3_1)\geq1). Com a superfície de gênero um do Capítulo 12, segue a igualdade. Essa desigualdade é uma entrada teórica, não uma saída do script.

## 5. Pendências

A revisão editorial deve localizar com precisão a apresentação Wirtinger e a construção do ideal de Alexander em referências confiáveis, especificando convenções de relator/abelianização. A concordância com a matriz de Seifert é uma auditoria cruzada útil, mas não prova por si só a invariância geral.

## 6. Decisão

A derivação algébrica para o relator declarado está correta. Conversão LaTeX de trabalho autorizada; revisão bibliográfica precisa, compilação e inspeção visual permanecem pendentes. Não há alegação de originalidade ou prioridade.
