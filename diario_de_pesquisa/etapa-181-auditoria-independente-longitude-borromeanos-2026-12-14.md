# Etapa 181 — Auditoria independente da longitude e do invariante triplo — 14/12/2026

## 1. Pergunta da auditoria

A Etapa 179 obteve, a partir de uma escolha específica de diagrama, rótulos, orientações e basamentos, a palavra
\[
\lambda_3=m_2^{-1}m_1m_2m_1^{-1}.
\]
A Etapa 180 confirmou formalmente sua expansão de Magnus. Aqui buscamos uma confirmação independente do valor do invariante triplo e auditamos o alcance das fontes que usam diagramas e convenções diferentes.

É essencial distinguir:
- confirmação da palavra exata da longitude;
- confirmação de seu valor no quociente nilpotente relevante;
- cálculo independente do invariante por outro método geométrico.

## 2. Verificação geométrica independente: Mellor–Melvin

Mellor e Melvin, *A geometric interpretation of Milnor's triple linking numbers*, Algebraic & Geometric Topology 3 (2003), 557–568, descrevem o cálculo por superfícies de Seifert.

Na definição apresentada no artigo, escolhem-se superfícies \(F_i,F_j,F_k\) e, com pontos-base fixados, lê-se ao longo de cada componente uma palavra nos meridianos das outras duas. Cada interseção com sinal \(+1\) ou \(-1\) contribui com a correspondente letra ou inversa. Se \(w_k\) é a palavra lida na componente \(k\), o coeficiente de \(h_i h_j\) em sua expansão de Magnus é \(e_{ijk}\). A soma cíclica
\[
m_{ijk}=e_{ijk}+e_{jki}+e_{kij}
\]
representa o invariante triplo sob as hipóteses do teorema do artigo.

No exemplo explícito dos borromeanos, os autores obtêm:
\[
w_i=1,\qquad w_j=kk^{-1}=1,\qquad
w_k=iji^{-1}j^{-1}.
\]
Consequentemente,
\[
e_{ijk}=1,\qquad e_{jki}=e_{kij}=0,
\qquad m_{ijk}=1.
\]
Como os números de enlace par a par dos borromeanos são zero, a indeterminação de ordem inferior para o invariante triplo é zero. Portanto, esse cálculo geométrico fornece
\[
\bar\mu_{ijk}=1
\]
nas orientações e na ordenação adotadas pelos autores.

**Valor da confirmação:** é uma derivação independente do cálculo da longitude da Etapa 179, pois usa o método de interseções de superfícies de Seifert e palavras lidas geometricamente, em vez de derivar a longitude escolhida pelas relações de Wirtinger daquele diagrama.

**Limite:** não prova que a palavra exata \(\lambda_3\) da Etapa 179 seja a palavra usada por Mellor–Melvin. Os diagramas, pontos-base e rótulos não foram identificados termo a termo. O que coincide independentemente é o valor do invariante triplo, após compatibilizar convenções.

## 3. Auditoria algébrica cruzada: Miura–Suzuki

Miura e Suzuki, *The skein algebra of the Borromean rings complement*, arXiv:2108.02884, Seção 3.1, apresentam outro diagrama de seis arcos e derivam uma apresentação de três geradores para o grupo do complemento.

O artigo começa com seis geradores \(g_1,\ldots,g_6\) e seis relações de cruzamento. Elimina três geradores auxiliares:
\[
g_5=g_1g_2g_1^{-1},\qquad
g_4=g_3g_1g_3^{-1},\qquad
g_6=g_2g_3g_2^{-1},
\]
e obtém duas relações independentes entre \(g_1,g_2,g_3\), com uma terceira relação redundante.

Isso é uma confirmação independente de que uma apresentação de Wirtinger do complemento dos borromeanos pode ser reduzida a três meridianos e duas relações. Entretanto, a apresentação usa outro diagrama e outros rótulos. O texto consultado não identifica a longitude preferida correspondente à palavra da Etapa 179. Portanto, não a usamos como prova direta dessa palavra nem do sinal de \(\bar\mu(123)\).

## 4. Comparação com a expansão da Etapa 180

Na Etapa 179:
\[
\lambda_3=m_2^{-1}m_1m_2m_1^{-1}.
\]
Na Etapa 180:
\[
E(\lambda_3)=1+X_1X_2-X_2X_1+O(3).
\]
Logo, o coeficiente de \(X_1X_2\) é \(+1\).

Mellor–Melvin encontram, em sua notação geométrica:
\[
w_k=iji^{-1}j^{-1},
\]
cuja expansão começa por
\[
1+H_iH_j-H_jH_i+O(3).
\]
O coeficiente correspondente também é \(+1\).

A coincidência do sinal é compatível com a escolha de orientações e ordenação usada nas duas descrições. Não devemos, porém, afirmar que as palavras são literalmente iguais no grupo livre: os símbolos, diagramas e caminhos de basamento são diferentes. A comparação feita aqui é no nível do coeficiente de Magnus que define o invariante triplo.

## 5. Orientação, ordenação e sinal

Para índices distintos, o invariante triplo é antissimétrico sob permutações ímpares dos índices e muda de sinal ao inverter a orientação de uma componente, mantendo as demais convenções. Inverter duas componentes preserva o sinal.

Assim, valores \(+1\) e \(-1\) em fontes distintas podem representar o mesmo enlace orientado após escolhas diferentes de orientação ou ordenação. A comparação de sinais exige declarar essas escolhas. O valor absoluto \(1\) é compatível nas duas derivações consultadas, mas a identificação completa de convenções ainda deve ser explicitada antes de comparar sinais sem ressalvas.

## 6. Quadro de auditoria

| Afirmação | Estado | Justificativa |
|---|---|---|
| A palavra da longitude da Etapa 179 foi expandida corretamente até grau 4 | Verificada algebricamente | Script da Etapa 180, com coeficientes inteiros |
| O método geométrico de Mellor–Melvin dá invariante triplo \(+1\) para os borromeanos em suas convenções | Verificado na fonte | Exemplo explícito, com palavras \(w_i,w_j,w_k\) |
| O valor do invariante triplo é confirmado por método independente da longitude da Etapa 179 | Verificado, com ressalva de convenções | Método de superfícies de Seifert |
| A palavra exata de Mellor–Melvin é a mesma palavra \(\lambda_3\) da Etapa 179 | Não estabelecido | Diagramas e basamentos não foram identificados termo a termo |
| A apresentação de Miura–Suzuki é idêntica à apresentação da Etapa 179 | Não estabelecido | Diagramas e geradores diferentes |
| A apresentação de Miura–Suzuki confirma a estrutura de grupo por três meridianos e duas relações | Verificado na fonte | Seção 3.1 e eliminação dos geradores auxiliares |

## 7. Conclusão

Há uma confirmação geométrica independente do resultado principal:
\[
|\bar\mu(123)|=1
\]
para os borromeanos. Sob as convenções compatíveis com a Etapa 179, o sinal é \(+1\).

A auditoria não autoriza dizer que as palavras de longitude das duas fontes são literalmente iguais. A derivação diagramática da Etapa 179 continua válida dentro de seu próprio sistema de rótulos, orientações e basamento; a verificação geométrica de Mellor–Melvin confirma independentemente o valor do invariante.

Não se reivindica originalidade ou prioridade. A bibliografia permanece preliminar e não exaustiva.

## 8. Referências

- B. Mellor e P. Melvin, “A geometric interpretation of Milnor’s triple linking numbers”, *Algebraic & Geometric Topology* 3 (2003), 557–568. https://doi.org/10.2140/agt.2003.3.557. Em particular, definição e expansão de Magnus nas pp. 557–558 e exemplo dos borromeanos na p. 561.
- G. Miura e S. Suzuki, “The skein algebra of the Borromean rings complement”, arXiv:2108.02884, Seção 3.1. https://arxiv.org/abs/2108.02884.
- J.-B. Meilhan, “Linking number and Milnor invariants”, arXiv:1812.03319, Exemplo 3.6. https://arxiv.org/abs/1812.03319.
- J. Milnor, “Isotopy of links”, em *Algebraic Geometry and Topology: A Symposium in Honor of S. Lefschetz*, Princeton University Press (1957), 280–306.

Bibliografia preliminar e não exaustiva.
