# AH.7.815-C15 — órbitas de congruência para Γ(2)

**Data:** 2027-01-01  
**Estado:** verificador e workflow criados; CI pendente.

## Objetivo

Construir invariantes finitos para a ação simultânea de
Γ(2) sobre os pares (U_r,U_s), reduzindo as matrizes
módulo 4 e módulo 8.

## Método

Gerar, em GL(2,Z/nZ), a imagem do subgrupo gerado por
−I e pelas matrizes elementares E12(2), E21(2), para
n=4,8. Para cada par integral enumerado em AH.813,
calcular a órbita finita por conjugação e usar seu
representante lexicograficamente mínimo como assinatura.

A redução de uma conjugação integral por Γ(2) é uma
conjugação pela imagem modular correspondente. Portanto,
órbitas modulares distintas provam não conjugação integral.

## Limites

Órbitas modulares iguais não provam conjugação integral:
a redução perde informação. A conclusão depende de a
imagem gerada representar a imagem completa de Γ(2)
nos módulos considerados; o verificador documenta a
geração explícita, mas não classifica as órbitas integrais.
