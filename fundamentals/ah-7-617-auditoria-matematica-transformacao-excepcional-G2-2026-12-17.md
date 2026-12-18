# AH.7.617 — auditoria matemática da transformação excepcional G2

**Data:** 17/12/2026  
**Fonte:** Carmi–Cohen, arXiv:2606.22410v1, §5.6, (G2), linhas 2151–2193 do HTML oficial.

## 1. Enunciado geométrico usado pelos autores

Para (s\in\{+,-\}), o estado excepcional é
[
\Xi_s=([s,s;s,s];Z=\{s\}^{L}).
]
Os crossings extremos (z_L,z_R) são distintos para (L\geq3). Os autores afirmam que, em cada extremo, um R3 desliza o crossing extremo através da seed strand, seguido por R1 que remove esse crossing. A sequência é repetida no outro extremo. O resultado declarado é
[
D(\Xi_s)\simeq D([s,s;s,s];Z=\{s\}^{L-2})
]
relativamente a (\partial\Delta_s).

Depois, os autores inserem um par R2 cancelável de sinais ((s,-s)) no disco do twist residual, obtendo um estado de comprimento (L):
[
Z_s^{ne}=(s,\ldots,s,-s),
]
com (L-1) sinais (s) e um sinal (-s), portanto não excepcional.

## 2. Auditoria da contabilidade

A contabilidade é consistente:
- estado inicial: (L) crossings residuais;
- dois crossings extremos distintos removidos por R3+R1: (L-2);
- inserção de um par R2: (L-2+2=L);
- sinais finais: (L-1) crossings de sinal (s) e um de sinal (-s).

Para (L=3), o processo fica:
[
(s,s,s)\longrightarrow(s)\longrightarrow(s,s,-s)
]
(até reindexação das coordenadas). O estado final não é todo (+) nem todo (-), logo não pertence aos dois vértices excepcionais ({\alpha_Z,\omega_Z}).

Não há erro aritmético na redução (L\mapsto L-2) nem na restauração do comprimento por um par de dois crossings.

## 3. Dependências geométricas

A inferência topológica depende de três fatos distintos:

**(A) Dois movimentos locais independentes.**  
Os R3 esquerdos e direitos devem ocorrer em discos disjuntos ou em suportes cuja sequência possa ser composta sem interferência. A condição (L\geq3) garante que (z_L\ne z_R), mas, isoladamente, não prova disjunção dos suportes nem que a primeira operação preserve a configuração local necessária à segunda.

**(B) Remoção por R1.**  
Depois de cada R3, o crossing que será removido precisa formar um kink genuíno de R1. O desenho e a descrição textual afirmam isso; a reconstrução independente do kink e de sua orientação permanece pendente.

**(C) Inserção de R2 dentro do disco residual.**  
Um par de sinais opostos não é, por si só, suficiente para um R2: os dois crossings precisam formar a configuração local cancelável entre os mesmos dois arcos, com a adjacência geométrica apropriada. Além disso, para concluir que o diagrama resultante é um vértice de (Q_Z), é necessário identificar os dois crossings inseridos com duas posições da sombra residual fixa, mantendo o restante da sombra e o exterior inalterados.

O texto dos autores declara a inserção de um par R2 cancelável e a equivalência ao estado (Z_s^{ne}). A auditoria independente ainda não reconstruiu essa identificação no nível da sombra marcada e das coordenadas do cubo.

## 4. Isotopia relativa à fronteira: escopo lógico

A primeira equivalência é declarada relativa a (\partial\Delta_s). A inserção R2 é declarada dentro do disco do twist residual. Para usar (C2), é preciso que a composição das isotopias permaneça fixa na fronteira do disco de plantio relevante, ou que as isotopias locais se estendam por identidade ao exterior.

A fonte afirma que cada estado excepcional é isotópico, relativamente à fronteira do disco de plantio, a um estado não excepcional. Isso é a hipótese geométrica que o argumento precisa. A nossa auditoria visual ainda não fornece uma prova independente dessa afirmação.

## 5. Separação dos níveis de conclusão

| Afirmação | Estado da auditoria |
|---|---|
| (z_L\ne z_R) para (L\geq3) | Segue da definição dos extremos distintos |
| Comprimento após duas remoções | Verificado: (L-2) |
| Comprimento após inserir R2 | Verificado: (L) |
| Estado de sinais contém ambos (s) e (-s) | Verificado algebricamente |
| Estado final não é excepcional | Verificado algebricamente |
| Cada R3 desenhado é geometricamente válido | Afirmado pela fonte; não reconstruído independentemente |
| Cada R1 posterior é válido | Afirmado pela fonte; não reconstruído independentemente |
| Dois suportes podem ser compostos sem interferência | Necessita confirmação geométrica |
| Par R2 coincide com duas coordenadas da sombra residual fixa | Necessita identificação geométrica explícita |
| Isotopia composta fixa a fronteira de plantio | Afirmada pela fonte; prova independente pendente |

## 6. Veredito

A transformação é **algebricamente e combinatoriamente coerente no nível da contagem e dos sinais**. Não foi encontrado erro na passagem (L\to L-2\to L), nem na conclusão de que (Z_s^{ne}) é não excepcional.

A lacuna remanescente é geométrica e de identificação: demonstrar independentemente os dois suportes R3→R1 e mostrar que o par R2 inserido corresponde de fato a duas coordenadas da mesma sombra residual, com isotopia relativa à fronteira apropriada.

Assim, a auditoria textual sustenta a coerência interna de (G2), mas não constitui verificação independente da geometria. **G2 permanece não homologada e não refutada.**

## 7. Próxima etapa

Formalizar a sombra residual marcada como grafo planar com duas posições candidatas ao par R2. Especificar os dois arcos envolvidos, a região bigonal, a orientação e os sinais. Em seguida, verificar se a operação mantém fixos os demais crossings e a fronteira do disco de plantio. Se os desenhos não determinarem esses dados, registrar precisamente quais informações adicionais dos autores seriam necessárias.
