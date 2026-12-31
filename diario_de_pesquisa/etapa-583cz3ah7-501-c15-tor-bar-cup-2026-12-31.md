# Etapa 583-CZ.3-AH.7.501-C15 — representantes bar explícitos da contribuição Tor e avaliação do produto cup

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7501_c15_tor_bar_cup.py\`

## 1. Construção das classes Tor

Para cada vetor \(q\in\mathbb Z^4\) escolhido abaixo, \(Hq\equiv q\pmod2\), e
\[
z=(q-Hq)/2\in\mathbb Z^4.
\]
A relação cristalográfica \(gT(v)g^{-1}=T(Hv)\) mostra que \(2[z]=0\) em \(H_1(\Gamma_i;\mathbb Z)\). As classes são:
- M1: \(q=e_1\), \(z=(1,0,-1,0)\); e \(q=e_2\), \(z=(0,1,0,-3)\).
- M2: \(q=e_4\), \(z=(0,-1,0,1)\).
- M3: \(q=e_1+e_4\), \(z=(1,-1,-2,1)\).

Elas são não nulas e independentes: em M1, as primeiras duas coordenadas de toda relação da matriz de abelianização são pares, enquanto os dois \(z\) têm, respectivamente, primeira e segunda coordenadas ímpares. Em M2, a quarta coordenada de toda relação é par e \(z_4\) é ímpar. Em M3, a primeira coordenada de toda relação é par e \(z_1\) é ímpar. Como AH.491 já determinou os tipos de torção de \(H_1\), essas classes formam bases de \(H_1(M_i;\mathbb Z)[2]\).

## 2. Construção das 2-cadeias

No complexo bar normalizado, para um par \((u,v)\),
\[
\partial[u|v]=[v]-[uv]+[u].
\]
A etapa constrói, para cada \(q\), uma cadeia bar integral \(B_q\) usando:
1. o relator \(gT(e_j)g^{-1}T(-He_j)\);
2. as 2-cadeias de caminho que convertem símbolos \(T(v)\) em somas dos símbolos \(T(e_i)\);
3. as correções bar para letras inversas.

A fronteira é verificada exatamente:
\[
\partial B_q=2\sum_i z_i[T(e_i)].
\]
Logo \(\overline{B_q}\) é um ciclo em \(C_2(\Gamma_i;\mathbb F_2)\) que representa o correspondente gerador da contribuição \(\operatorname{Tor}(H_1,\mathbb F_2)\) na UCT.

## 3. Avaliação do cociclo cup

Para \(c(u,v)=\varphi(u)\psi(v)\), a avaliação integral nas cadeias construídas é:
- M1: \(0,3\);
- M2: \(0\);
- M3: \(-24\).

As paridades são, portanto:
- M1: \((0,1)\);
- M2: \((0)\);
- M3: \((0)\).

Pelo pareamento UCT natural entre \(\operatorname{Ext}(H_1,\mathbb Z)\) e a contribuição \(\operatorname{Tor}(H_1,\mathbb F_2)\), isso mostra que a componente torsional integral de \(x_1\smile x_2\) é **não nula em M1** e **nula em M2 e M3**. Em M1, relativamente à base Tor escolhida, o produto avalia zero no primeiro gerador e um no segundo.

A projeção livre já era primitiva e não nula por AH.471. Assim, o produto integral tem:
- M1: componente livre \((1,6)\) e componente torsional não nula;
- M2: componente livre \((-1,6)\) e componente torsional nula;
- M3: componente livre \((1,-6)\) e componente torsional nula.

## 4. Correção de auditoria

A primeira versão do verificador continha uma asserção incorreta de que todas as avaliações deveriam ser pares. A execução CI falhou exatamente no valor \(3\) de M1. A falha revelou a componente torsional não nula, em vez de invalidar a construção bar. O verificador foi corrigido para testar as paridades \((0,1)\), \((0)\), \((0)\). A conclusão anterior de AH.501 — torção nula nos três modelos — fica revogada.

**Demonstrado após a correção:** representantes bar explícitos; fronteiras \(2z\); avaliação do cociclo; componente torsional não nula em M1 e nula em M2/M3.

**Ainda em aberto:** os demais produtos de geradores e a reconstrução completa dos anéis integrais \(H^*(M_i;\mathbb Z)\).
