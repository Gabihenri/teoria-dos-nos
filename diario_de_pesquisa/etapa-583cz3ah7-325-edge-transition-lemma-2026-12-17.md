# Etapa 583-CZ.3-AH.7.325 — identidade exata de transição nas arestas

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** AH.7.317, AH.7.320, testemunha AH.7.322 e classificação abstrata AH.7.324.

## 1. Definição local

Fixe a união superior (Z), a fatia externa (J) e o gerador redundante (B_i). Para uma cobertura interna (K) que contém (i), escreva
\[
R(K)=Z\setminus\bigcup_{r\in (K\setminus\{i\})\cup J}B_r.
\]
Esse é o rótulo residual associado a (K). Pela essencialidade de (i), (R(K)\neq\varnothing) e (R(K)\subseteq B_i).

## 2. Lema — transição exata em uma aresta

Se (K) e (K'=K\cup\{j\}) são duas coberturas essenciais adjacentes, com (j\neq i), então
\[
R(K')=R(K)\setminus B_j.
\]
Em particular, (R(K')\subseteq R(K)), e
\[
R(K)\setminus R(K')=R(K)\cap B_j.
\]

**Prova.** Na definição de (R(K')), a união que é removida difere da união usada em (R(K)) apenas pela inclusão de (B_j). Logo
\[
Z\setminus(A\cup B_j)=(Z\setminus A)\setminus B_j,
\]
onde (A=\bigcup_{r\in(K\setminus\{i\})\cup J}B_r). Isso dá a identidade. Se ambas as coberturas são essenciais em relação a (i), os dois resíduos são não vazios. QED.

A orientação inversa da aresta apenas inverte a inclusão: o rótulo do vértice cuja cobertura contém (j) é obtido removendo do outro rótulo exatamente a parte coberta por (B_j).

## 3. Consequência

O lema fornece mais informação que a mera comparabilidade: cada aresta deve ser testemunhada por um gerador específico (B_j), e a diferença entre os rótulos nas extremidades deve estar contida nesse gerador. Portanto, para realizar um poset de seis rótulos, não basta escolher um grafo de comparabilidade conexo; é necessário atribuir às arestas mudanças compatíveis com os geradores que efetivamente diferenciam as coberturas.

Isso ainda não exclui nenhuma das sete configurações abstratas da AH.7.324: faltam restrições globais que conectem simultaneamente os índices (j), as fibras e a fatia externa.

## 4. Auditoria na testemunha AH.7.322

O verificador `scripts/verify_stage583cz3ah7_325_edge_transitions.py` importa a testemunha exata anterior e reavalia cada uma das sete arestas. Para cada aresta, identifica o único índice de gerador alternado, confirma que não é o índice redundante (i), orienta a aresta pelo acréscimo desse gerador e verifica a identidade de remoção bit a bit.

A etapa inclui testes automatizados e workflow independente. O teste é uma auditoria da identidade na testemunha existente; a prova do lema acima é algébrica e vale em geral sob as hipóteses declaradas.

## 5. Estado e próximo alvo

**Demonstrado:** identidade local exata de transição dos rótulos em cada aresta; consequência de diferença contida no gerador alternado.

**Verificado computacionalmente:** todas as sete arestas da testemunha AH.7.322 satisfazem a identidade.

**Em aberto:** se as identidades locais, combinadas com as fibras e a fatia externa única, impedem seis ou sete rótulos ou permitem uma construção.

Próximo passo: estudar ciclos no grafo essencial. Ao percorrer um ciclo, as transições removem partes de geradores e precisam retornar ao rótulo inicial; essa condição de fechamento pode impor restrições de interseção e oferecer uma obstrução global.

## 6. Correção de orientação do certificado

A primeira execução do workflow detectou uma inversão na orientação dos extremos no script de auditoria: o código havia chamado de rótulo maior aquele pertencente à cobertura que já continha o gerador alternado. A identidade algébrica implica o contrário. Corrigimos o verificador: o extremo cuja cobertura **não** contém (j) tem o rótulo maior; ao acrescentar (j), o resíduo diminui por (B_j). A falha foi do orientador do certificado, não do lema. A CI foi reacionada após a correção para validar essa alteração.

## 7. Refinamento após auditoria

A execução inicial `50033766760` falhou no verificador por duas condições excessivamente fortes, não por falha da identidade algébrica:

1. A orientação dos extremos estava invertida; foi corrigida para que o vértice sem (j) carregue o rótulo maior.
2. O verificador exigia inclusão estrita. Isso também era incorreto: duas coberturas adjacentes podem ter o mesmo rótulo quando (R(K)\cap B_j=\varnothing). Na testemunha AH.7.322, a aresta ((132,388)) é precisamente um caso de igualdade, com ambos os rótulos iguais a ({8\}).

O verificador agora exige apenas (R(K')\subseteq R(K)) e confere a identidade exata (R(K)\setminus R(K')=R(K)\cap B_j), permitindo diferença vazia. O teste correspondente também foi ajustado para monotonicidade não estrita.

**Situação da CI:** a execução inicial falhou; os commits corretivos foram registrados, mas não há execução CI associada aos commits corretivos retornada pela consulta ao GitHub. Portanto, a AH.7.325 ainda não está homologada pela CI. As sete identidades foram conferidas localmente com os dados exatos da testemunha; a homologação automatizada permanece pendente.
