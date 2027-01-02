# Auditoria e conversão LaTeX — Capítulo 28: quadrado de Milnor ciclotômico de C7

Data: 02/01/2027  
Fonte localizada pelo índice: `docs/pesquisa/28-quadrado-milnor-c7.md`  
LaTeX: `latex/volume-I/chapters/ch28-milnor-square-c7.tex`

## Proveniência

A entrada “Quadrado de Milnor ciclotômico de C7” foi encontrada em `docs/pesquisa/index.md`; o documento-fonte integral foi lido antes da conversão.

## Auditoria matemática

- (R=mathbb Z[t]/(t^7-1)) mapeia por avaliação em (mathbb Z	imes O), com (O=mathbb Z[zeta_7]).
- A redução (O/(1-zeta_7)congmathbb F_7) identifica o anel residual.
- A imagem do mapa de avaliação é o conjunto dos pares ((a,b)) compatíveis sob as reduções. A construção (g(t)=f(t)+kPhi_7(t)), quando (a-f(1)=7k), prova a sobrejetividade sobre esse produto fibrado.
- O núcleo é zero: se (f(1)=f(zeta_7)=0), então (t-1) e (Phi_7(t)) dividem (f); sendo coprimos em (mathbb Q[t]), o produto (t^7-1) divide (f).
- A sequência de Mayer–Vietoris fornece (K_2(mathbb F_7)	o K_1(R)	o K_1(mathbb Z)oplus K_1(O)	o K_1(mathbb F_7)). Usando (K_2(mathbb F_7)=0), resulta a injetividade e a imagem igual ao núcleo da diferença das reduções.
- A conversão conserva (K_1(O)) sem substituí-lo por (O^	imes), pois isso exigiria justificar separadamente a contribuição de (SK_1(O)).
- Os aumentos das unidades Bass são 1; suas reduções residuais são (8equiv1pmod7) e (3^6=729equiv1pmod7). Isso verifica a condição de colagem, não geração de todo (K_1(R)) ou de (operatorname{Wh}(C_7)).

## Estado e limites

A descrição como produto fibrado e a consequência da sequência exata são resultados teóricos; as congruências são cálculos finitos exatos. O capítulo não determina o índice das unidades Bass em (operatorname{Wh}(C_7)), não prova que as duas classes formam base integral e não calcula as coordenadas de uma torção de equivalência celular específica. A identificação de (K_1(O)), a imagem residual e (SK_1(O)) permanecem como tarefas.

## Bibliografia

A fonte lista Bass (1968), Quillen (1972), Weibel (2013) e Washington (1997). As referências completas de Bass, Quillen e Weibel ainda precisam de conferência editorial no acervo BibTeX. A conversão não cria chaves bibliográficas sem conferência nem atribui citações a entradas inexistentes. Washington já consta do BibTeX do Volume I, mas não é necessário forçar uma citação no texto convertido.

**Estado: CONVERSÃO INTEGRADA COMO TRABALHO — CI/PROVA PENDENTES.**

Ressalvas: AH.854 não homologada; C15 e (Wh(C_{15})) em aberto; nenhuma base integral de (Wh(C_7)) atribuída às duas unidades Bass; torção de equivalência celular específica não calculada; manuscrito não submetido.
