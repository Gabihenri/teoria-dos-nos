# AH.7.624 — reconstrução lógica da conversão excepcional G2

**Data:** 17/12/2026  
**Fonte primária:** Carmi–Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, §5.6, (G2), especialmente linhas 2151–2200 do HTML oficial.

## 1. Objetivo

Separar a validade lógica da composição descrita pelos autores da certificação geométrica independente de cada movimento local. A questão não é mais se o artigo afirma uma isotopia relativa à fronteira: ele afirma. A questão é quais dados precisamos reconstruir para verificar a afirmação sem depender apenas do texto e dos esquemas.

## 2. A sequência formal afirmada

Fixe (s\in\{+,-\}) e (L\geq3). O estado excepcional é
\[
\Xi_s=([s,s;s,s];Z=\{s\}^{L}).
\]

A fonte distingue os crossings extremos (z_L,z_R), adjacentes aos clasps esquerdo e direito. Como (L\geq3), são crossings distintos.

A transformação é descrita em três blocos:

**Bloco A — extremidade esquerda.** Um R3 desliza (z_L) através da seed strand; um R1 remove o crossing resultante.

**Bloco B — extremidade direita.** Repete-se a mesma sequência R3→R1 em (z_R).

**Bloco C — restauração do comprimento.** No twist residual de comprimento (L-2), insere-se um par R2 cancelável de sinais ((s,-s)), dentro do disco residual.

A cadeia de isotopias reivindicada é
\[
D(\Xi_s)
\simeq_{\partial\Delta_s}
D([s,s;s,s];Z=\{s\}^{L-2})
\simeq_{\partial\Delta_s}
D([s,s;s,s];Z_s^{ne}),
\]
com
\[
Z_s^{ne}=(s,\ldots,s,-s).
\]

A primeira equivalência corresponde a dois pares R3→R1; a segunda, à inserção de um par R2. Pela transitividade da isotopia relativa à mesma fronteira, a composição também é uma isotopia relativa à fronteira, desde que cada etapa preserve a identificação de fronteira especificada.

## 3. Contabilidade de crossings e sinais

A contabilidade é internamente consistente:

| Estágio | Número de crossings residuais | Sinais |
|---|---:|---|
| Excepcional inicial | (L) | (L) sinais (s) |
| Após os dois R1 | (L-2) | (L-2) sinais (s) |
| Após inserir R2 | (L) | (L-1) sinais (s), um (-s) |

O R2 acrescenta exatamente dois crossings com sinais opostos. O número final de crossings é novamente L, e o estado deixa de ser extremo, pois contém ambos os sinais.

No exemplo (L=3), a fonte rotula o estado final da figura global como
\[
(-s,s,s).
\]
Já a expressão geral, após reindexação, é ((s,s,-s)). As duas palavras têm o mesmo multiconjunto de sinais e diferem por uma permutação das três coordenadas. Isso confirma a contabilidade, mas não identifica por si só os crossings geométricos.

## 4. O que a composição prova — condicionalmente

Se os movimentos R3 e R1 de cada extremidade forem válidos no disco indicado, se os dois suportes forem compatíveis e se a inserção R2 ocorrer no disco residual sem alterar a fronteira, então:

1. a redução (L\to L-2) é uma isotopia relativa à fronteira;
2. a inserção R2 preserva a classe de isotopia relativa à fronteira;
3. a composição produz um estado não excepcional com (L) coordenadas;
4. a isotopia composta justifica a transferência do valor de qualquer invariante de nós ou links entre os diagramas correspondentes.

Este argumento é uma consequência formal da composição de isotopias. Não depende de identificar o emparelhamento G5.

## 5. O que ainda falta verificar independentemente

A afirmação textual não substitui a reconstrução dos suportes locais. Para certificar a sequência, precisamos de:

### 5.1 Dois suportes R3 distintos

- identificar os três ramos envolvidos em cada R3;
- transcrever os seis portos e sua ordem cíclica;
- verificar a incidência dos três crossings antes e depois;
- verificar a relação over/under e a orientação;
- confirmar que os discos esquerdo e direito não interferem e que o exterior permanece fixo.

### 5.2 Dois R1

- identificar o crossing removido em cada extremidade;
- confirmar que ele forma um kink genuíno;
- verificar que a remoção não modifica a fronteira do disco de plantio.

### 5.3 Um R2 residual

- identificar os dois arcos que formam o bigon;
- confirmar que o bigon está vazio;
- verificar os dois crossings consecutivos e transversais;
- recalcular os sinais e confirmar que são ((s,-s));
- verificar que o disco de suporte está contido no twist residual e preserva a fronteira.

### 5.4 Reindexação

É necessário distinguir:
- uma ordenação nova das (L) coordenadas do cubo;
- uma identificação geométrica entre crossings da sombra residual original e crossings do diagrama após a inserção R2.

A primeira é uma escolha de nomes. A segunda exige uma bijeção explícita compatível com a sombra marcada. A frase “after reindexing the residual coordinates” estabelece a notação final no argumento dos autores, mas a auditoria visual até AH.7.623 não reconstruiu independentemente essa bijeção geométrica.

## 6. Independência em relação a G5

A prova da conversão excepcional G2 não necessita do emparelhamento fixo G5. G2 constrói seu próprio par cancelável R2 no twist residual. G5, por sua vez, fixa um padrão de emparelhamento para definir estados residuais (Z^+,Z^-).

Logo, uma eventual falha em identificar geometricamente os pares de G2 e G5 não refuta a composição interna G2. Ela apenas impede usar a figura G5 como certificado independente do par R2 de G2.

## 7. Veredito

- **Afirmado pela fonte:** dois movimentos R3, dois R1 e um R2; isotopia relativa à fronteira; estado final não excepcional.
- **Verificado nesta auditoria:** composição lógica condicional, contagem (L\to L-2\to L), sinais (s^L\to s^{L-2}\to(s^{L-1},-s)) e compatibilidade da palavra final (L=3) com a figura global por permutação.
- **Não reconstruído independentemente:** incidências, portos, over/under, bigon vazio, sinais locais e discos de suporte dos cinco movimentos.
- **Não necessário para G2:** identificação do par R2 com o padrão G5.

**Conclusão:** a conversão G2 é logicamente coerente como composição de isotopias reivindicadas pelos autores. Sua certificação geométrica independente continua pendente. G2 permanece não homologada e não refutada.

## 8. Próximo passo

Concentrar a auditoria no primeiro movimento R3 da extremidade esquerda, usando o painel local específico de G2 e o critério de certificado já desenvolvido. Não tentar reconstruir simultaneamente todos os cinco movimentos: primeiro obter um único certificado local completo, ou registrar precisamente por que a figura não permite obtê-lo.
