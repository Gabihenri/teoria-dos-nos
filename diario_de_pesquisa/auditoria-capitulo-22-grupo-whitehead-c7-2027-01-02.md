# Auditoria do Capítulo 22 — o grupo de Whitehead de C7

**Data:** 02/01/2027  
**Fonte:** `docs/pesquisa/22-grupo-whitehead-c7.md`  
**Código:** `simulacoes/whitehead_c7.py`  
**Estado:** CORRIGIR antes de liberação integral; conversão LaTeX de trabalho autorizada.

## 1. Estrutura do grupo

Para (C_7), o resultado clássico de posto dá
\[
\operatorname{rank}\operatorname{Wh}(C_7)=\frac{\varphi(7)}2-1=2.
\]
Como o grupo de Whitehead de um grupo cíclico finito é livre abeliano, segue (\operatorname{Wh}(C_7)\cong\mathbb Z^2). O texto corretamente ressalva que isso não fornece as coordenadas de uma torção específica.

## 2. Unidades de Bass

A fórmula apresentada é a unidade de Bass
\[
u_{k,m}(t)=(1+t+\cdots+t^{k-1})^m+
\frac{1-k^m}{7}(1+t+\cdots+t^6),
\]
sob (\gcd(k,7)=1) e (k^m\equiv1\pmod7). Os parâmetros (2,3) e (3,6) satisfazem as condições. A expansão de (u_{2,3}) e os coeficientes declarados conferem. O coeficiente de (N) para (3,6) é (-104).

A auditoria não toma aumento igual a 1 como prova de invertibilidade: a invertibilidade depende do teorema de Bass, como a fonte corretamente observa. Tampouco as duas unidades são declaradas base integral, o que evita uma conclusão não demonstrada.

## 3. Código

O verificador opera em coeficientes inteiros de (\mathbb Z[C_7]), reduzindo expoentes módulo 7. O teste de (u_{2,3}), o aumento e o posto previsto conferem com a aritmética exata. O código declara corretamente que não calcula (K_1), não prova a unidade abstrata e não calcula (\tau(f)).

**Limite técnico:** o código deve ser tratado como verificação das fórmulas e dos coeficientes, não como certificado computacional de que os elementos são unidades nem de que geram (\operatorname{Wh}(C_7)).

## 4. Não nulidade da torção

Se (L(7,1)) e (L(7,2)) são homotopicamente equivalentes, mas não simples-homotopicamente equivalentes, então toda equivalência homotópica entre eles tem torção de Whitehead não nula. Esta conclusão decorre do critério de Whitehead e da classificação simples-homotópica usada no capítulo 21. Não fornece as coordenadas da classe.

## 5. Ressalvas e correções editoriais

- Fixar as referências primárias para o posto de (\operatorname{Wh}(C_n)) e para a fórmula/unidade de Bass; as referências atuais incluem livros e notas gerais, mas a atribuição exata do teorema de posto deve ser mais precisa.
- Corrigir a redação “o teorema de cálculo do posto de Bass–Milnor–Serre” com uma referência primária explícita e a hipótese geral completa.
- Distinguir (C_7), usado no exemplo lens dos capítulos 21–22, da questão independente (C_{15})/(Wh(C_{15})), que permanece em aberto no programa geométrico.
- O cálculo explícito de (\tau(f)) continua aberto; não inferir suas duas coordenadas a partir do posto ou das unidades exibidas.

## 6. Decisão

**CORRIGIR** antes da liberação editorial integral. A conversão LaTeX pode entrar como texto de trabalho, mantendo todas as ressalvas. Não há certificação de base de Bass nem cálculo de torção de uma equivalência específica.
