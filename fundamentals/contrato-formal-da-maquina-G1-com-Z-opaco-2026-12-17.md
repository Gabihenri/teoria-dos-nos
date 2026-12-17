# Contrato formal da máquina G1 com bloco residual Z opaco

**Estado:** formalização da informação legível na fonte; não é reconstrução PD nem prova topológica independente.

## 1. Dados de entrada

A máquina é tratada como uma região planar com quatro portas externas e dois clasps esquemáticos, enquanto o bloco residual Z permanece opaco. Nenhuma estrutura interna de Z, quantidade de cruzamentos, sequência de arcos ou ordenação de over/under é presumida.

O estado de sinais externo é uma palavra s=(y0,y'0,yL+1,y'L+1) em {+,-}^4. A convenção de portas e a orientação geométrica concreta devem ser fixadas a partir de uma transcrição revisável; a palavra, isoladamente, não determina um diagrama.

## 2. Predicados de controle

A classificação documental dos doze estados controlados pode ser expressa por:
- Classe I: y0=-y'0 e yL+1=y'L+1.
- Classe II: y0=y'0 e yL+1=-y'L+1.
- Classe III: y0=-y'0 e yL+1=-y'L+1.

Os quatro estados restantes são bloqueados: ++++, ++--, --++, ----.

A classificação é uma partição combinatória dos 16 estados, não uma inferência de isotopia. Ela não fornece os cruzamentos concretos nem os discos de suporte dos movimentos.

## 3. Contrato de saída documentado

Para os estados das classes I e II, a fonte descreve uma redução com um movimento RII seguido por uma cadeia de movimentos R1. Para a classe III, descreve dois movimentos RII seguidos por uma cadeia de movimentos R1. A fonte declara que o exterior permanece intacto.

Os limites associados são B_I <= B_host+5 e B_II <= B_host-1. Não se deve atribuir aqui um limite adicional à classe III sem conferir a formulação exata e a convenção de contagem do artigo.

## 4. Obrigações para transformar o contrato em prova

Para cada estado controlado, uma prova verificável precisa fornecer:
1. Um diagrama planar finito que realize a máquina, com Z explícito ou uma prova uniforme válida para todo Z admissível.
2. Orientações dos quatro fios e convenção de sinal dos cruzamentos.
3. Para cada RII, dois cruzamentos específicos, duas arestas que formem a face bigon, strands distintas, sinais opostos e compatibilidade over/under.
4. Para cada R1, um monogon e um disco de suporte identificados.
5. Uma sequência de diagramas intermediários que preserve a fronteira ponto a ponto.
6. Uma verificação de que a construção funciona para todos os estados da classe, e não apenas para um representante ilustrativo.

O verificador scripts/verify_planar_rii_bigon.py cobre parte do item 3 para um certificado já fornecido. Ele não cria a transcrição, não verifica a região geométrica vazia do bigon, não identifica monogons R1 e não prova uniformidade em Z.

## 5. Separação entre afirmações

| Afirmação | Estado |
|---|---|
| Partição dos 16 estados em 12 controlados e 4 bloqueados | Verificada combinatoriamente |
| Regras de sinais I/II/III e contagem documental de movimentos | Extraídas da fonte |
| Existência de uma transcrição PD completa de G1 | Em aberto |
| Certificados específicos de cada RII/R1 em G1 | Em aberto |
| Isotopia relativa à fronteira para todo Z admissível | Não demonstrada independentemente neste estudo |

## 6. Próximo passo rigoroso

A via mais produtiva é localizar no argumento textual a definição exata da classe de blocos Z admissíveis e das hipóteses de orientação. Sem isso, “para todo Z” não é uma proposição formalmente especificada. Depois, a máquina pode ser expressa como um lema parametrizado por essas hipóteses, sem inventar uma expansão L=3.

**Conclusão:** a fonte sustenta um contrato de redução por classes de sinais; a certificação geométrica independente da máquina G1 continua pendente.


## 7. Explicitação dos 16 estados

Com a ordem de sinais ((y_0,y'_0,y_{L+1},y'_{L+1})), a partição registrada no protocolo é:

| Classe | Estados |
|---|---|
| I | `+-++`, `+---`, `-+++`, `-+--` |
| II | `+++-`, `++-+`, `--+-`, `---+` |
| III | `+-+-`, `+--+`, `-++-`, `-+-+` |
| Bloqueados | `++++`, `++--`, `--++`, `----` |

A ordem dos símbolos é parte da definição; sem ela, palavras como `+-+-` podem ser interpretadas incorretamente.

## 8. Precisão sobre a notação dos limites

A extração textual da Proposição 5.12 registra os limites (B_I\le B_{\mathrm{host}}+5) para os padrões I/II em conjunto e (B_{II}\le B_{\mathrm{host}}-1) para o padrão III. A tabela auxiliar de extração contém uma inconsistência de subscrito em sua linha Tipo II; não se deve ler isso como um terceiro limite nem atribuir (B_I) separadamente a cada subpadrão.

Assim, a leitura segura é:
- **Família I/II:** um RII; depois dos movimentos R1, no máximo dois crossings de clasp e um loop adicional; limite (B_I\le B_{\mathrm{host}}+5).
- **Família III:** dois RII; depois dos movimentos R1, nenhum crossing de clasp e no máximo um loop adicional; limite (B_{II}\le B_{\mathrm{host}}-1).

Os subscritos (I,II) designam as duas famílias de estimativa da proposição, não devem ser confundidos automaticamente com as três classes geométricas individuais.

## 9. Uniformidade em Z: hipótese e lacuna de formalização

A fonte declara que (Z\in Q_Z) é arbitrário e que os padrões funcionam uniformemente para todas as atribuições de sinais em (Z). Isso é uma afirmação dos autores que foi recuperada na leitura da subseção 5.6. Para convertê-la em um lema formal independente neste repositório, ainda precisamos transcrever a definição de (Q_Z), incluindo:
- a estrutura permitida de (Z) e a posição de suas extremidades;
- a convenção de orientação dos fios em (Z);
- quais atribuições de sinais são quantificadas;
- a relação de adjacência entre os crossings residuais e os clasps da máquina.

Sem esses dados, a expressão “para todo (Z\in Q_Z)” pode ser citada como afirmação da fonte, mas não reprovada nem provada por nosso verificador combinatório atual.


## 10. Definição precisa do bloco residual e dos estados travados (fonte §5.1.2–§5.1.3)

A definição da máquina na fonte resolve parte da lacuna identificada acima. O bloco residual é um twist anti-paralelo de comprimento ímpar:
[
Z=\{z_1,\ldots,z_L\},\qquad L\ge3,\quad L\equiv1\pmod2,
\qquad Q_Z=\{+,-\}^{Z}.
]
Todos os cruzamentos (z_i) são assumidos pairwise anti-parallel. Os quatro cruzamentos de clasp são
[
Y=\{y_0,y'_0,y_{L+1},y'_{L+1}\},\qquad Q_Y=\{+,-\}^{Y},
]
com cada par de clasp anti-parallel. O cubo assinado completo é (Q_{\mathcal M}=Q_Y\times Q_Z).

A notação da fonte para os quatro estados travados é:
[
\begin{aligned}
\mathcal M_{+-}&=[++;--],&
\mathcal M_{-+}&=[--;++] ,\\
\mathcal M_{++}&=[++;++],&
\mathcal M_{--}&=[--;--].
\end{aligned}
]
Aqui ([s_0s'_0;s_1s'_1]) significa exatamente
((y_0,y'_0,y_{L+1},y'_{L+1})=(s_0,s'_0,s_1,s'_1)).

Se (alpha_Z) e (omega_Z) denotam, respectivamente, os vértices residual totalmente negativo e totalmente positivo, o complemento do locus controlado tem oito combinações especiais:
- seis estados algébrica e recursivamente escapáveis:
  (mathcal M_{+-}\times\{\alpha_Z,\omega_Z\}),
  (mathcal M_{-+}\times\{\alpha_Z,\omega_Z\}),
  (mathcal M_{++}\times\{\omega_Z\}),
  (mathcal M_{--}\times\{\alpha_Z\});
- dois estados excepcionais tratados geometricamente:
  (mathcal M_{++}\times\{\alpha_Z\}) e
  (mathcal M_{--}\times\{\omega_Z\}).

Portanto, os quatro estados travados do cubo de clasp não são quatro estados sem tratamento. Cada face residual deles é subdividida: seis combinações são resolvidas pelo argumento algébrico de escape e duas pelo colapso excepcional (C2), cuja geometria é tratada na Proposição 5.12(G2). Essa distinção é essencial para não confundir a redução direta dos doze estados com a prova de compressão de todo o cubo.

## 11. Correção do escopo do contrato

A redução geométrica direta (G1) aplica-se aos doze estados de (Y) em que pelo menos um dos dois clasps está em estado misto cancelável. O argumento global da máquina, porém, não termina aí: os quatro estados travados são tratados usando as hipóteses (C1)–(C3), os estados residuais extremos (alpha_Z,omega_Z) e a redução excepcional (G2). Assim, uma formalização completa da compressão (G_q(Q_{\mathcal M})) precisa combinar G1 com o escape algébrico e G2; não basta certificar três padrões RII/R1.

A definição de (Q_Z) e a divisão entre seis estados escapáveis e dois excepcionais já estão agora explicitadas. Continua pendente a transcrição PD e a certificação geométrica dos discos de suporte dos movimentos, mas a quantificação sobre o bloco residual deixou de ser inteiramente opaca: sua estrutura combinatória é a de um twist anti-paralelo ímpar, com (L\ge3).

## 12. Verificador combinatório da decomposição travada

Foi acrescentado `scripts/verify_g1_locked_state_decomposition.py`. Ele enumera os 16 estados do bloco de clasps, verifica que 12 são diretamente redutíveis e 4 são travados; em seguida, combina os quatro travados com os extremos residuais pertinentes e confirma a divisão em seis pares algébrico-escapáveis e dois pares excepcionais G2. O script audita rótulos e cardinalidades, não diagramas, movimentos nem isotopia.

Execução: `python scripts/verify_g1_locked_state_decomposition.py`.


## 13. Reconstrução textual de G2 — colapso dos dois estados excepcionais

**Fonte primária:** Carmi–Cohen, arXiv:2606.22410v1, §5.6, (G2), linhas HTML 2151–2200.

A fonte define, para (s\in\{+,-\}),
[
\Xi_s=([s,s;s,s];Z=\{s\}^{L}).
]
Assim:
- (Xi_+=([++;++];\alpha_Z));
- (Xi_-=([--;--];\omega_Z)).

Sejam (z_L,z_R) os dois crossings extremos do twist residual, adjacentes aos clasps esquerdo e direito. A condição (L\ge3) garante que são crossings distintos. O argumento descrito é:

1. Aplicar no extremo esquerdo um movimento R3 que desliza (z_L) através do fio do seed.
2. Remover o crossing deslocado por um R1.
3. Repetir a mesma sequência no extremo direito: outro R3 e outro R1.
4. O diagrama resultante tem o mesmo estado de clasp e bloco residual com (L-2) crossings, todos de sinal (s).
5. Inserir no disco do twist um par cancelável R2 de sinais ((s,-s)), restaurando o comprimento (L), agora com (L-1) sinais (s) e um sinal (-s).

Em notação:
[
D([s,s;s,s];Z=\{s\}^{L})
\simeq
D([s,s;s,s];Z=\{s\}^{L-2})
\simeq
D([s,s;s,s];Z_s^{ne}),
]
onde, após reindexação,
[
Z_s^{ne}=(s,\ldots,s,-s)\notin\{\alpha_Z,\omega_Z\}.
]
Todas as isotopias são relativas à fronteira do disco de plantio. A primeira equivalência usa (2R3+2R1); a segunda insere um par (R2).

### Consequência para o argumento de vanishing

Para (r>\widehat B), assumindo (G_{r+1}(Q_{\mathcal M}^{E})) e (G_{r+2}(Q_{\mathcal M}^{E})), G1/C1d já fornece (f_r=0) em todo estado de clasp quando o residual não é extremo. Como cada (Xi_s) é isotópico, relativamente à fronteira, a um estado residual não extremo, a invariância por isotopia transfere o anulamento:
[
f_r(E;[++;++];\alpha_Z)=0,
\qquad
f_r(E;[--;--];\omega_Z)=0.
]
Esse é precisamente o conteúdo geométrico necessário para G2/C2. O colapso não afirma que o diagrama excepcional é diretamente redutível por RII; ele o transporta para a região não excepcional, onde G1 já controla o grau.

### O que está e não está reconstruído independentemente

- **Extraído da fonte:** identidades dos dois estados (Xi_s), distinção dos crossings extremos por (L\ge3), sequência (R3,R1) em cada extremo, inserção do par (R2), mistura do sinal residual e isotopia relativa à fronteira.
- **Formalizado aqui:** dependência lógica G2 (Leftarrow) G1/C1d + invariância dos coeficientes sob isotopia relativa à fronteira.
- **Ainda não certificado mecanicamente:** crossing IDs, rotações cíclicas, over/under e discos explícitos de suporte para os dois R3, dois R1 e R2. A figura de (L=3) orienta a reconstrução visual, mas não deve ser convertida em dados PD sem transcrição independente.
- **Não é uma nova prova:** esta é uma decomposição auditável do argumento publicado, não uma demonstração independente completa da geometria da máquina.

A fonte apresenta explicitamente a instância ilustrativa (L=3): dois R3, dois R1 e um R2 convertem o residual homogêneo em um residual não extremo de três crossings.


## 14. Auditoria finita da palavra residual em G2

Foi criado `scripts/verify_g2_residual_word_collapse.py`. Para os dois sinais (s\in\{+,-\}) e comprimentos ímpares (L\in\{3,5,7,9\}), o script verifica o livro-caixa combinatório descrito em G2:
- remoção dos dois crossings extremos: comprimento (L-2);
- inserção de dois crossings por RII: comprimento final (L);
- palavra final contém (L-1) sinais (s) e exatamente um sinal (-s), logo deixa de ser homogênea/extrema.

A execução documentada é `python scripts/verify_g2_residual_word_collapse.py`.

**Limite deliberado:** o programa não modela diagramas, rotações, orientação de arcos, crossing IDs, discos de suporte ou isotopia. Ele verifica apenas a consistência combinatória da transformação da palavra de sinais. Não é certificado geométrico de G2.
