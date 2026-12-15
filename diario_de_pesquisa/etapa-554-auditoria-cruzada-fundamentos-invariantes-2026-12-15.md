# Etapa 554 — auditoria cruzada dos fundamentos e invariantes clássicos — 15/12/2026

## Objetivo

Auditar em conjunto os registros das etapas 511–515 (Reidemeister, unknot, Hopf e Wirtinger) e 455–463 (Alexander e Jones), além do cálculo do Jones do enlace de Borromeu na etapa 502. A auditoria distingue teoremas matemáticos, verificações exatas de exemplos e limitações de representação computacional.

## 1. Reidemeister

A etapa 511 verifica:
- RI: identidade da relação local de Wirtinger;
- RII: cancelamento dos automorfismos de Artin correspondentes a cruzamentos inversos;
- RIII: relação de Yang–Baxter para a ação de \(B_3\) em \(F_3\).

Esses cálculos são coerentes como certificados algébricos locais. Não provam isoladamente o teorema de Reidemeister, que afirma que diagramas regulares de enlaces equivalentes por isotopia ambiente se conectam por uma sequência finita dos três movimentos. O repositório contém provas PL e suaves em **fundamentos/02-teorema-reidemeister-prova-suave.md** e **fundamentos/03-teorema-reidemeister-prova-PL.md**.

**Auditoria visual:** os SVGs são esquemáticos. **diagramas/reidemeister-moves.svg** apresenta um painel por tipo, mas não codifica formalmente os dois diagramas completos antes/depois nem dados combinatórios de cruzamentos. Portanto, serve como ilustração, não como certificado verificável de isotopia ou de sinais.

## 2. Nó trivial

A etapa 512 está correta no escopo de caso-base:
\[
\Delta_U(t)=1,\qquad V_U(q)=1.
\]
A matriz de Seifert vazia tem determinante 1 pela convenção da matriz \(0\times0\); o diagrama mínimo tem um componente, nenhum cruzamento e writhe zero. O script é um teste de caso-base, não um calculador geral. A torção ilustrada em **diagramas/unknot-reidemeister-I.svg** deve ser lida como esquemática e não fixa sinal de cruzamento.

## 3. Enlace de Hopf

Para o fecho positivo de \(\sigma_1^2\), as etapas 513–515 concordam:
\[
\operatorname{lk}(K_1,K_2)=+1,\quad
\pi_1(S^3\setminus H)\cong\mathbb Z^2,
\]
\[
\Delta_H(x,y)=1\quad\text{(até unidades)},\qquad
V_H(q)=-q^{1/2}-q^{5/2}
\]
na convenção explicitada na etapa 513. O exterior \(T^2\times I\) retrai sobre \(T^2\). O unlink de duas componentes tem grupo \(F_2\), não isomorfo a \(\mathbb Z^2\), embora ambos tenham abelianização \(\mathbb Z^2\).

### Correção encontrada na Etapa 514

O verificador antigo continha a asserção **2-1==1** rotulada como característica de Euler do toro. A expressão estava errada: para a estrutura celular com \(c_0=1,c_1=2,c_2=1\),
\[
\chi(T^2)=c_0-c_1+c_2=1-2+1=0.
\]
O erro era localizado na verificação de Euler; não alterava a apresentação \(\langle a,b\mid[a,b]\rangle\), nem o cálculo de \(\pi_1\). O script foi corrigido para verificar \(\chi=0\) e os postos \(H_0=1,H_1=2,H_2=1\), além das fronteiras celulares nulas. A CI de regressão será executada nesta etapa.

## 4. Apresentações de Wirtinger

A etapa 515 apresenta:
\[
\pi_1(S^3\setminus H)=\langle a,b\mid[a,b]=1\rangle,
\quad
\pi_1(S^3\setminus 3_1)=\langle x,y\mid xyx=yxy\rangle.
\]
As abelianizações são respectivamente \(\mathbb Z^2\) e \(\mathbb Z\). A representação do grupo do trevo em \(S_3\) confirma não comutatividade. O código testa palavras e representações já fornecidas; não extrai arcos ou relações de um diagrama arbitrário. A apresentação de Wirtinger é um resultado topológico clássico cuja derivação deve manter a convenção de conjugação consistente.

## 5. Alexander

A etapa 455 calcula, para a apresentação Borromeana fixada e a convenção de Fox declarada:
\[
\Delta_B(x,y,z)=(x-1)(y-1)(z-1)
\]
até unidades de \(\mathbb Z[x^{\pm1},y^{\pm1},z^{\pm1}]\). Os três menores máximos têm o fator comum indicado. A especialização diagonal exibida é \((t-1)^3\), mas o próprio diário alerta que convenções de uma variável para enlaces podem dividir fatores padrão; não se deve chamá-la de polinômio clássico de uma variável sem especificar essa convenção.

A etapa 456 testa exemplos de operações de Tietze e ideais determinatoriais. As identidades computacionais finitas não substituem a prova geral de invariância do ideal de Alexander sob transformações de apresentação.

## 6. Jones

As etapas 459–463 usam a convenção:
\[
\delta=-A^2-A^{-2},\qquad
V_L(q)=(-A^3)^{-w(D)}\langle D\rangle,\qquad q=A^{-4}.
\]
A soma de estados, a normalização pelo writhe, os testes de Markov e a relação de skein são consistentes com os exemplos registados:
\[
V_U=1,\quad
V_H=-q^{1/2}-q^{5/2},\quad
V_{3_1^+}=q+q^3-q^4.
\]
A etapa 463 explicita corretamente que sua recursão é a expansão recursiva do colchete por estados, não um resolvedor geral da relação de skein para diagramas planares arbitrários. O custo permanece exponencial em número de cruzamentos. A etapa 502 calcula o Jones do Borromeu para a trança fixada e não usa o polinômio para provar a identificação do enlace.

## 7. Auditoria dos diagramas

Os arquivos **reidemeister-moves.svg**, **unknot-reidemeister-I.svg** e **hopf-link.svg** são materiais didáticos esquemáticos. Não carregam uma codificação combinatória completa (arcos, ordem cíclica, sinal e orientação em cada cruzamento) que permita um validador independente reconstruir o enlace. O diagrama de Hopf não mostra setas de orientação; a positividade está declarada no texto e na trança \(\sigma_1^2\). Para publicação, recomenda-se produzir diagramas com orientação e convenções explicitadas, ou manter os SVGs atuais claramente rotulados como ilustrações.

## 8. Conclusão e limites

1. Os resultados matemáticos clássicos e as convenções declaradas são compatíveis no escopo examinado.
2. Corrigimos uma asserção incorreta no teste da característica de Euler da Etapa 514.
3. Os verificadores são certificados de exemplos e identidades algébricas específicas; não são parsers gerais de diagramas.
4. A prova do teorema de Reidemeister e as provas gerais de invariância de Alexander/Jones são argumentos matemáticos, não resultados de enumeração finita.
5. Não há alegação de originalidade, prioridade ou completude bibliográfica.
6. Antes de submissão/publicação, a bibliografia e a qualidade editorial dos diagramas ainda exigem revisão.

## Próxima etapa

Etapa 555: revisão específica das convenções e normalizações dos polinômios de Alexander e Jones, com tabela comparativa para unknot, trevo positivo/espelhado, Hopf e Borromeu; confirmar fatores de unidade, inversão de variável e dependência de orientação.

## Homologação

CI de regressão aprovada: execução `49622439720`, job `verify` concluído com `success`. A correção isolada da Etapa 514 também foi aprovada na execução `49622307028`.
