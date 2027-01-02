# Auditoria e conversão LaTeX — Capítulo 31: órbitas aritméticas

Data: 02/01/2027  
Fonte real localizada pelo índice: `docs/pesquisa/31-orbitas-aritmeticas-multiplicadores-ordem-impar.md`  
Blob SHA: `6588b35b8346885fb94f95e8fbb9fdc3d2c6fbbd`  
Referência técnica: AH.7.449; contexto de torções específicas em AH.7.447–448.

## Auditoria matemática

Se (n=prod_{i=1}^r p_i^{e_i}) é ímpar, o Teorema Chinês dos Restos reduz (a^2equiv1pmod n) às congruências em cada (p_i^{e_i}). Como (p_i) é ímpar, (p_i) não divide simultaneamente (a-1) e (a+1). Logo um dos fatores é unidade (p_i)-ádica e o outro é divisível por toda a potência (p_i^{e_i}). Há exatamente duas soluções locais, (+1) e (-1), em cada primo-potência. Portanto há (2^r) soluções globais.

As soluções são unidades. A involução (amapsto-a) não tem ponto fixo: (a=-a) implicaria (2a=0pmod n), impossível para (n) ímpar e (a) unidade. Assim todas as órbitas têm tamanho dois e o número de órbitas é (2^{r-1}=2^{omega(n)-1}).

A tabela de exemplos (3, 5, 9, 15, 21, 35, 105) confere com a fórmula. Para (n=15), as órbitas são ({1,14}) e ({4,11}).

## Classificação epistemológica

- **Demonstrado:** contagem (2^{omega(n)}) de raízes e (2^{omega(n)-1}) órbitas de sinal, para todo (n>1) ímpar.
- **Contexto documentado, não generalizado:** AH.7.447–448 contém cálculos de torção para as órbitas específicas de (C_{15}).
- **Em aberto para outros casos:** torções de Whitehead, construção de mapas e classificação topológica para (n=21) e ordens ímpares gerais.
- A contagem aritmética não implica que órbitas distintas tenham torções distintas, nem prova um critério geral de homeomorfismo (a=pm1).

## Integração

Criado `latex/volume-I/chapters/ch31-arithmetic-multiplier-orbits-odd-orders.tex` e integrado no `latex/volume-I/main.tex` após o Capítulo 30. A conversão é uma síntese fiel ao documento-fonte, sem importar para o livro o acervo AH integral.

## Estado

**CONVERSÃO INTEGRADA COMO TRABALHO — CI/PROVA PENDENTES.**

Ressalvas mantidas: AH.854 permanece não homologada; AH.886 é homologada apenas no escopo estrito de contagem de cruzamentos projetados; a identificação topológica da colagem original C15 e sua torção em (Wh(C_{15})) permanecem em aberto. O Capítulo 31 não resolve essas questões e não está liberado para submissão.
