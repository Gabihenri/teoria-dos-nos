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
