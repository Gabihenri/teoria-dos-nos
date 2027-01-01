# Capítulo 30 — Síntese de extensões centrais, estabilizadores e transporte (rascunho)

**Estado editorial:** síntese de trabalho para revisão matemática; não liberada para submissão.  
**Cobertura:** seções 30.105–30.134 do arquivo técnico.  
**Escopo:** extensões centrais de \(\Gamma_i\) por \(C_2\), com ação trivial no núcleo, e equivalências entre os modelos cristalográficos considerados.

## 1. Da ação quadrada à extensão por sistema de fatores

Considere o ansatz de grupo de classe dois com núcleo \(N_c\), gerado pelas translações \(t_i\) e por um elemento central \(z\) de ordem dois. A ação candidata \(\varphi\) e o elemento \(u=z^qt^a\) precisam satisfazer
\[
\varphi^2=\operatorname{Inn}(u),\qquad \varphi(u)=u.
\]
A auditoria corrigida AH.538 verifica essas identidades nos geradores para os parâmetros que satisfazem o predicado relacional completo. A igualdade nos geradores se estende ao núcleo porque ambos os lados são homomorfismos.

Com essas condições, a extensão pode ser construída por um sistema de fatores para \(C_2\): escolhe-se \(\alpha(1,1)=u\), com os demais valores normalizados iguais à identidade, e define-se
\[
(n,e)(m,d)=\bigl(n\,\varphi^e(m)\,\alpha(e,d),\,e+d\bigr).
\]
A associatividade reduz-se às duas identidades anteriores e aos casos do quociente \(C_2\). A construção é válida para os parâmetros admissíveis do ansatz; isoladamente, não classifica extensões com outros núcleos nem determina a torção de Whitehead.

## 2. Mudanças de seção e estabilizador

Para uma nova seção \(s'=xs\), os dados transformam-se por
\[
u'=x\varphi(x)u,\qquad
\varphi'=\operatorname{Inn}(x)\circ\varphi.
\]
A transformação preserva simultaneamente a ação e o fator quadrático exatamente quando
\[
x\in Z(N_c),\qquad x\varphi(x)=1.
\]
Essa é a condição do estabilizador da seção normalizada. Ela não deve ser confundida com a ação de gauge que muda os levantamentos dos geradores internos \(t_i\): são operações diferentes, relacionadas por transporte, mas não identificadas ponto a ponto.

A condição vetorial inicial \((I+H)v=0\) tem núcleo inteiro de posto dois. A base saturada é essencial: a base de M3 usada numa primeira versão tinha índice três e foi substituída por uma base integral correta, compatível com a conjugação unimodular M2–M3. Depois da correção, centralidade e a equação central dependem dos resíduos em \(\mathbb F_2^2\). Os conjuntos aceitos formam subgrupos; suas cardinalidades e tipos abstratos são invariantes sob mudanças unimodulares da base, embora os rótulos coordenados das linhas de ordem dois possam mudar.

As frequências de estabilizadores anteriores à saturação de M3 foram invalidadas e não devem ser citadas como resultados atuais. A recomputação posterior e a regressão integrada homologada na AH.564 são as referências para os padrões e órbitas dentro do ansatz finito.

## 3. Transporte entre apresentações e equivalência dos modelos

Uma mudança dos levantamentos internos atua em coordenadas por
\[
F_r(v,k)=(v,k+\langle r,v\rangle),\qquad F_r^{-1}=F_r.
\]
Ela transporta o estabilizador como subconjunto; não fixa necessariamente cada representante. A invariância relevante é a do conjunto, e deve ser distinguida da invariância individual dos elementos.

Para comparar os modelos, a equivalência integral dos pares distinguidos \((H,a)\) exige uma matriz \(P\in GL(4,\mathbb Z)\) tal que
\[
PH_{M_2}=H_{M_3}P,\qquad Pa_{M_2}=a_{M_3}.
\]
A matriz exibida na AH.552 tem determinante \(-1\) e satisfaz as identidades; portanto M2 e M3 são integralmente conjugados como pares \((H,a)\). Em contraste, a obstrução módulo dois da AH.551 exclui equivalências integrais M1–M2 e M1–M3. A existência de solução módulo dois para M2–M3, por si só, não provaria equivalência; a testemunha unimodular é o argumento decisivo.

A conjugação de \((H,a)\) não basta para identificar os dados centrais \((c,b,q)\). É necessário transportar a lei de classe dois, preservar a ordenação dos produtos dos geradores e incluir os termos centrais que surgem ao reescrever imagens na forma normal. As auditorias intermediárias encontraram uma omissão nesse termo de ordenação; a correção foi incorporada antes da regressão consolidada. A base integral saturada de M3 também teve de ser corrigida antes de recalcular estabilizadores e covariância. Assim, não se devem reutilizar contagens ou identidades produzidas pelas versões anteriores desses verificadores.

## 4. Órbitas de gauge e classificação por \(H^2\)

A ação de mudança dos levantamentos pode ser escrita como
\[
b'=b+(I+H^T)u,\qquad q'=q+a^Tu,\qquad u\in\mathbb F_2^4.
\]
O núcleo do mapa linear associado tem dimensões 3 em M1 e 2 em M2 e M3. Consequentemente, as órbitas têm tamanhos 2, 4 e 4. Com os conjuntos admissíveis corrigidos, a enumeração dá 64, 16 e 16 órbitas, respectivamente.

A passagem de contagens do ansatz para cohomologia não é presumida: a AH.566 fornece o argumento estrutural. Toda extensão central de \(\Gamma_i\) por \(C_2\), com ação trivial no núcleo, produz parâmetros \((c,b,q)\) que satisfazem as relações; reciprocamente, cada tupla admissível constrói uma extensão. Isomorfismos de extensões que induzem a identidade no núcleo e no quociente correspondem precisamente às mudanças de levantamento descritas pela ação de gauge. Como \(M_i\) é \(K(\Gamma_i,1)\), as órbitas classificam
\[
H^2(\Gamma_i;\mathbb F_2)\cong H^2(M_i;\mathbb F_2).
\]
Os números de classes são 64 em M1 e 16 em M2 e M3, compatíveis com as dimensões independentes 6, 4 e 4 obtidas por UCT/Bockstein.

**Escopo exato:** a classificação vale para extensões centrais por \(C_2\) com ação trivial. Não é uma classificação de extensões com núcleo arbitrário, nem uma conclusão sobre \(\operatorname{Wh}(C_{15})\).

## 5. Bases explícitas e não canonicidade

A AH.567 escolhe bases coordenadas para os espaços de parâmetros admissíveis, antes do quociente, e para as imagens de gauge. Os quocientes têm dimensões 6, 4 e 4, fornecendo bases explícitas de \(H^2(\Gamma_i;\mathbb F_2)\) sob a identificação da AH.566.

Essas bases são escolhas de complementos lineares, não bases canônicas. Elas organizam a enumeração e permitem comparações computacionais, mas não identificam automaticamente cada vetor com uma classe geométrica preferida. A correspondência com geradores geométricos ou celulares específicos exige uma escolha adicional e uma comparação documentada.

## 6. Quadro de resultados e ressalvas

**Estabelecido no escopo indicado:**
- critérios de associatividade e construção por sistema de fatores para os parâmetros admissíveis;
- fórmula de mudança de seção e condição do estabilizador;
- transporte dos estabilizadores sob mudanças de levantamento;
- conjugação integral dos pares \((H,a)\) de M2 e M3;
- obstrução módulo dois à equivalência integral de M1 com M2/M3;
- classificação das extensões centrais por \(C_2\) com ação trivial, por órbitas de gauge, e dimensões 6, 4, 4;
- bases explícitas, não canônicas, dos espaços \(H^2(\Gamma_i;\mathbb F_2)\).

**Limites que permanecem:**
- as conclusões de estabilizadores e frequências anteriores à correção da base saturada de M3 foram substituídas;
- a equivalência de \((H,a)\) não identifica automaticamente modelos de extensão com dados centrais arbitrários;
- a classificação por \(H^2\) está restrita ao núcleo \(C_2\) e à ação trivial;
- a identificação geométrica da colagem original C15 com os modelos \(M_i\) não foi demonstrada por esta análise;
- \(\operatorname{Wh}(C_{15})\) para a colagem original continua em aberto.

## 7. Rastreabilidade

A narrativa técnica detalhada e os verificadores devem ser consultados nas seções 30.105–30.134 e nos diários AH.538–AH.567. Os registros de CI documentam a execução dos testes, mas não substituem as provas estruturais indicadas acima nem a revisão matemática independente.

**Decisão editorial:** rascunho de síntese para revisão especializada; não liberado para submissão.
