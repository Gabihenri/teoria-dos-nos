# Auditoria do Capítulo 23 — unidades de Bass sob caracteres de C7

**Data:** 02/01/2027  
**Fonte:** `docs/pesquisa/23-avaliacoes-bass-c7.md`  
**Código:** `simulacoes/avaliacoes_bass_c7.py`  
**Decisão:** CORRIGIR antes de liberação integral; conversão LaTeX de trabalho autorizada.

## 1. Identidade algébrica

Para (j\not\equiv0\pmod7), a soma geométrica (1+\zeta^j+\cdots+\zeta^{6j}=0). Portanto,
\[
\rho_j(u_{k,m})=\left(\frac{1-\zeta^{kj}}{1-\zeta^j}\right)^m.
\]
A fórmula é exata. Para (u_{2,3}) e (u_{3,6}), as simplificações indicadas na fonte seguem diretamente.

## 2. Verificação numérica

O script usa aritmética inteira para os coeficientes em (\mathbb Z[C_7]) e ponto flutuante complexo para módulos e logaritmos. Os coeficientes dos dois elementos e as identidades de avaliação foram reproduzidos. Os valores da tabela a seis casas decimais são compatíveis com a execução do programa.

Os três logaritmos para cada unidade somam zero dentro do arredondamento. Isso é uma verificação numérica da relação de norma, não uma prova de independência integral.

## 3. Mapa logarítmico

Os pares de caracteres conjugados reduzem as avaliações a (j=1,2,3). O vetor logarítmico pertence ao plano (H\subset\mathbb R^3) de soma zero. A dimensão dois é compatível com o posto de (Wh(C_7)), mas não demonstra que as duas unidades exibidas formem uma base integral nem determina um regulador.

## 4. Limites

- A identidade de avaliação é algébrica; os módulos e logaritmos são aproximações numéricas.
- Não há certificado de independência integral, índice ou regulador rigoroso.
- Não se prova que as unidades gerem toda a rede de unidades relevantes.
- Não se calcula (\tau(f)) de uma equivalência celular específica.
- O capítulo não resolve a questão separada de (C_{15}) ou (Wh(C_{15})).

## 5. Decisão editorial

**CORRIGIR** antes da liberação integral. A conversão LaTeX é aceita como trabalho integrado, desde que a distinção entre identidade exata e diagnóstico numérico permaneça explícita. Referências para o teorema de unidades e a rede ciclotômica real devem ser conferidas antes da aprovação bibliográfica.
