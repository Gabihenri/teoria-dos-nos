# AH.7.551-C15 — obstrução de equivalência integral por redução módulo 2

**Data:** 31/12/2026

## Objetivo

Obter uma decisão rigorosa sempre que possível para a equivalência dos pares (H,a) por conjugação integral unimodular. Uma matriz P em GL(4,Z) que satisfaça P H1=H2 P e P a1=a2 reduziria módulo 2 a uma matriz invertível que satisfaz o mesmo sistema sobre F2.

## Resultado estrutural

A redução módulo 2 fornece uma condição necessária. Se o sistema linear sobre F2 não possui solução invertível, então não pode existir testemunha em GL(4,Z). Se existe uma solução invertível módulo 2, o teste é apenas inconclusivo: não garante levantamento integral.

## Resultado preliminar exato

A resolução exata dos sistemas lineares módulo 2 indica:
- M1 versus M2: não há intertwiner invertível módulo 2; portanto, os pares (H,a) não são equivalentes por matriz em GL(4,Z).
- M1 versus M3: não há intertwiner invertível módulo 2; portanto, os pares (H,a) não são equivalentes por matriz em GL(4,Z).
- M2 versus M3: existe pelo menos um intertwiner invertível módulo 2; isso não decide a equivalência integral.

A dimensão do espaço de soluções módulo 2 e as testemunhas encontradas são registradas pelo verificador, que enumera exaustivamente as soluções do sistema linear finito.

## Verificador

Arquivo: verificadores/ah7551_c15_mod2_integral_equivalence_obstruction.py.

O programa constrói o sistema linear correspondente a P H1-H2 P=0 e P a1-a2=0, calcula a forma reduzida por linhas sobre F2 e percorre todas as escolhas das variáveis livres, verificando o determinante módulo 2.

## Classificação e limites

- **Demonstrado, se a execução reproduzir os resultados:** M1 não é equivalente a M2 nem a M3 como par integral distinguido (H,a), pois a redução módulo 2 já impede qualquer matriz unimodular.
- **Em aberto:** equivalência integral entre M2 e M3; testemunha módulo 2 não é testemunha integral.
- **Escopo:** não se trata de equivalência dos dados centrais (c,b,q), nem de classificação das extensões, nem de determinação da classe de Whitehead.

## Próximo passo

AH.552 deve estudar M2 versus M3 por uma obstrução integral mais forte ou construir uma matriz P explícita em GL(4,Z). Se não houver decisão, manter o par como caso aberto.
