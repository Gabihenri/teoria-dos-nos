# Reinspeção visual independente de G1 e G4 — Proposition 5.12

**Data:** 17/12/2026  
**Fonte primária:** Carmi–Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, PDF integral, páginas impressas 41–42 (G1) e 47 (G4).  
**Status:** auditoria visual preliminar; não é transcrição combinatória nem homologação geométrica.

## 1. Procedimento e escopo

As páginas foram reinspecionadas como imagens do PDF original, separadamente da extração textual HTML. A leitura foi limitada aos desenhos efetivamente apresentados e às legendas/equações adjacentes. Não foram importados PDs, códigos ou mapas de portos de auditorias externas.

Convenção: os quatro portos externos do disco de plantio devem permanecer fixos, com orientação e identificação preservadas. A figura esquemática não fornece, por si só, uma lista completa de arcos, rotação cíclica dos semiarcos ou identificadores de segmentos.

## 2. G1 — três padrões diretamente redutíveis

A página 41 lista doze estados em três famílias de quatro escolhas de sinais de Z. A página 42 mostra as reduções locais correspondentes.

### Tipo I — clasp esquerdo cancelável

Condição indicada: y₀=−y′₀ e y_{L+1}=y′_{L+1}.

O texto prescreve um RII e uma sequência de R1. O desenho final esquemático mostra os dois fios externos mantidos e um kink/loop local associado ao fio da direita. O texto afirma que o exterior do diagrama permanece intacto.

### Tipo II — clasp direito cancelável

Condição indicada: y₀=y′₀ e y_{L+1}=−y′_{L+1}.

O texto prescreve um RII e uma sequência de R1. O desenho final é o análogo espelhado do Tipo I: o kink/loop local aparece associado ao fio da esquerda, enquanto os fios externos permanecem.

### Tipo III — ambos os clasps canceláveis

Condição indicada: y₀=−y′₀ e y_{L+1}=−y′_{L+1}.

O texto prescreve dois RII e uma sequência de R1. A figura intermediária/final representa a remoção dos dois clasps e deixa no máximo um loop de máquina adicional, sem crossing de clasp remanescente.

## 3. Verificação quantitativa independente da contagem escrita

Se o host tem n crossings e ℓ componentes, a página 42 declara:

- Tipos I e II: n_I ≤ n+1 e ℓ_I ≤ ℓ+2, portanto B_I ≤ 3(n+1)+(ℓ+2)−1 = B_host+5.
- Tipo III: n_II ≤ n−1 e ℓ_II ≤ ℓ+2, portanto B_II ≤ 3(n−1)+(ℓ+2)−1 = B_host−1.

A aritmética está correta. Para o host trevo usado na auditoria (n=3, ℓ=1), B_host=9, os tetos são 14 e 8, respectivamente. Logo o teto uniforme dos estados diretamente redutíveis é 14; os fatores externos x^{±4} podem elevar o teto do termo combinado a, no máximo, 18.

Esta conferência é independente da implementação do verificador, mas continua condicionada à validade dos movimentos locais desenhados e à contagem de componentes após cada redução.

## 4. O que a inspeção visual não certifica

A página 42 é esquemática e não identifica explicitamente:

1. os dois crossing IDs que formam cada bigon RII;
2. os dois ramos que participam de cada crossing;
3. qual ramo é over nos dois crossings;
4. a ordem cíclica dos quatro semiarcos em cada crossing;
5. o disco do bigon e a ausência de outros arcos no seu interior;
6. a ordem completa dos monogons R1 para uma atribuição arbitrária dos sinais de Z;
7. a correspondência ponto a ponto dos quatro portos e suas orientações durante o filme.

Assim, a imagem confirma a estrutura esquemática dos três resultados e a simetria entre os Tipos I e II, mas não prova que cada RII é admissível nem que a cadeia de R1 funciona uniformemente para todo Z.

## 5. G4 — leitura visual do double-smoothing

Na página 47, o desenho mostra y₀=0 e y_{L+1}=0, seguido de uma simplificação para um bloco de twist anti-paralelo entre os fios que saem do disco. A descrição textual chama o resultado de twist anti-paralelo ordinário plantado no lugar do crossing-base original.

A leitura confirma que essa é a identificação geométrica pretendida. Ainda não certifica isotopia relativa à fronteira: faltam uma transcrição dos quatro portos, a identificação de cada arco orientado antes/depois e uma sequência de movimentos com suportes contidos no disco de plantio.

## 6. Resultado e decisão

**Confirmado por reinspeção visual:** a organização dos três tipos G1, os resultados esquemáticos indicados na página 42, as contagens de crossing/componente usadas nos bounds e o objetivo geométrico do G4 na página 47.

**Demonstrado algebricamente:** as desigualdades B_I≤B_host+5 e B_II≤B_host−1, e a especialização 14/8 para n=3, ℓ=1.

**Ainda não demonstrado geometricamente:** a validade dos bigons RII, a existência de uma ordem de monogons R1 uniforme em todos os sinais de Z, e a isotopia relativa aos quatro portos em G4.

**Decisão:** G1 e G4 permanecem pendentes de certificação. Não declarar falha, falsidade ou refutação da Proposition 5.12 ou do teorema principal.

## 7. Próximo passo técnico obrigatório

Construir uma transcrição independente, começando pelo caso mínimo L=3, diretamente das figuras originais:

- fixar convenções de orientação, ordem cíclica e sinal;
- nomear todos os crossings e semiarcos;
- registrar a rotação planar e o overstrand em cada crossing;
- localizar cada bigon RII e certificar os cinco critérios do certificado orientado já implementado;
- depois de cada RII, registrar a sequência de monogons R1 e o diagrama residual;
- comparar as quatro portas antes/depois e, para G4, testar um fechamento exterior fixo como condição necessária adicional.

Só depois de validar L=3 deve-se formular e provar a indução para L ímpar arbitrário. O teste computacional verificará a consistência da transcrição; a correspondência figura→transcrição continuará sendo uma obrigação geométrica independente.
