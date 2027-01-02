# Auditoria do Capítulo 20 — torção de Reidemeister dos espaços lens

**Data:** 02/01/2027  
**Fonte:** `docs/pesquisa/20-torcao-reidemeister-espacos-lens.md`  
**Estado:** CORRIGIR / validação matemática e computacional adicional necessária.

## 1. Convenções e complexo celular

A ação cíclica em (S^3\subset\mathbb C^2), (t(z_1,z_2)=(\zeta z_1,\zeta^q z_2)), é livre quando (\gcd(p,q)=1). O uso de (r=q^{-1}\pmod p) é compatível com uma das apresentações celulares padrão, mas a fonte deve apontar uma referência que fixe precisamente os levantamentos, orientações e a ordem dos diferenciais (1-t), (N), (1-t^r). A identidade de cadeia é correta: ((1-t)N=N(1-t^r)=0).

## 2. Coeficientes locais

Para (n) unidade módulo (p), (\rho_n(N)=0), e (1-\zeta^n), (1-\zeta^{rn}) são não nulos. O complexo de dimensão um é acíclico. A representação trivial deve permanecer excluída.

## 3. Fórmula de torção

A expressão ((1-\zeta^n)(1-\zeta^{rn})) depende da convenção de torção (cadeia/cocadeia), orientação e bases. A própria fonte reconhece que outras referências podem dar o inverso ou uma unidade. Antes de tratar a fórmula como normalizada, é indispensável comparar a derivação completa com uma referência primária (Reidemeister/Milnor) e indicar a convenção adotada, incluindo a potência de (\zeta) e o sinal.

## 4. Exemplo p=7

Os inversos (1^{-1}=1) e (2^{-1}=4\pmod7) estão corretos. As expressões formais declaradas seguem a fórmula escolhida. A afirmação de que as famílias são distintas deve ser apoiada pelo output real do script, guardando um certificado reprodutível (não apenas um assert). O script atual compara espectros normalizados por (\pm x^k); é necessário confirmar que a normalização considera também a permutação de caracteres e a equivalência entre geradores de (C_p) antes de interpretar a diferença como invariante topológico completo.

## 5. Script

O código reduz polinômios módulo (\Phi_p(x)) com coeficientes inteiros, evitando ponto flutuante. O self-test verifica (L(7,1)
e L(7,2)) no modelo algébrico implementado e (L(7,2)) versus (L(7,4)). Não prova o teorema geral de classificação. A função `unit_orbit_canonical` considera apenas multiplicação por (\pm x^k); a auditoria não considera demonstrado que isso, isoladamente, represente todas as ambiguidades relevantes para a família completa.

## 6. Decisão

O capítulo tem estrutura matemática promissora, mas não deve ser homologado ainda. Manter como cálculo celular em convenção explícita, registrar saída integral do self-test e demonstrar a comparação das famílias sob as ambiguidades corretas. A referência de Massuyeau e as notas de Porti precisam de dados bibliográficos/localizadores verificáveis. Não afirmar que o script prova classificação ou distinção topológica sem a ponte teórica correspondente.

## 7. Rechecagem algébrica independente

Foi reproduzida a redução exata em \(\mathbb Z[x]/(\Phi_7(x))\), enumerando os caracteres \(n=1,\ldots,6\) e normalizando por \(\pm x^k\). Resultado:
- espectros de (q=1) e (q=2): diferentes;
- espectros de (q=2) e (q=4): iguais.

Isso confirma os dois asserts centrais do self-test para (p=7). A checagem é algébrica e finita, não uma validação da classificação topológica geral nem da convenção de torção para toda fonte.

## 8. Estado atualizado

A conversão LaTeX de trabalho foi criada em `latex/volume-I/chapters/ch20-reidemeister-torsion-lens-spaces.tex` e integrada ao mestre. A convenção de torção continua explicitamente qualificada; não há homologação final até confronto bibliográfico e compilação/inspeção visual.
