# AH.7.606 — reconstrução textual da operação excepcional G2

**Data:** 17/12/2026  
**Fonte primária:** Carmi–Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, §5, item (G2), p. 44 impressa; ilustração L=3, p. 45 impressa.  
**Status:** especificação textual mais precisa; certificado geométrico independente ainda não concluído.

## 1. Dados que o texto efetivamente fixa

Para cada (s\in\{+,-\}), o artigo define o estado excepcional
\[
\Xi_s=([s,s;s,s]; Z=\{s\}^{L}).
\]
Os autores identificam dois crossings extremos distintos do twist residual, (z_L) e (z_R), adjacentes aos clasps esquerdo e direito. A condição (L\geq3) garante que esses crossings são distintos.

A sequência textual é:
1. no extremo esquerdo, aplicar R3 deslocando (z_L) através da seed strand;
2. aplicar R1 para remover (z_L);
3. repetir a sequência no extremo direito, removendo (z_R);
4. obter o twist residual de comprimento (L-2), mantendo a isotopia relativa à fronteira \(\partial\Delta_s\);
5. inserir, dentro do disco do twist residual, um par R2 cancelável com sinais \((s,-s)\);
6. após reindexar as coordenadas, obter um estado residual de comprimento (L), com (L-1) crossings de sinal (s) e um crossing de sinal (-s).

O artigo declara explicitamente que, para (s=-), a operação local é a versão com sinais invertidos do mesmo movimento relativo à fronteira.

## 2. Especialização para L=3

A contabilidade é:
\[
3\xrightarrow{\;2R3+2R1\;}1
\xrightarrow{\;R2\;}3.
\]

Mais precisamente, após remover os dois crossings extremos, resta um crossing de sinal (s). A inserção do par cancelável ((s,-s)), seguida de reindexação, dá uma sequência de sinais equivalente a
\[
Z_s^{ne}=(-s,s,s)
\]
na convenção de ordenação exibida na figura. O estado final é não excepcional, pois contém um sinal oposto a (s).

A sequência global da ilustração é, portanto, compatível com (2\times R3\), (2\times R1\) e um (R2).

## 3. Modelo de incidência mínimo extraível do texto

O texto autoriza registrar os seguintes objetos abstratos:
- seed strand \(\sigma\);
- crossing extremo esquerdo \(z_L\);
- crossing extremo direito \(z_R\);
- disco de implantação \(\Delta_s\), com fronteira fixa no sentido da isotopia relativa;
- disco do twist residual, no qual o par R2 é inserido;
- estado de sinal uniforme \(Z=\{s\}^{L}\);
- estado final não excepcional com exatamente um sinal oposto.

Ele também fixa as adjacências qualitativas: \(z_L\) é o crossing terminal junto ao clasp esquerdo; \(z_R\), junto ao clasp direito; ambos são crossings do twist residual e ambos são distintos.

O texto não enumera os seis portos de cada disco R3, não fornece uma bijeção porto-a-porto, não dá a ordem cíclica completa dos portos, nem lista os pares de strands e os dados over/under em cada crossing. Esses campos permanecem **unknown** para a reconstrução independente.

## 4. Separação entre alegação textual e verificação

| Afirmação | Estatuto |
|---|---|
| (z_L\neq z_R) para (L\geq3) | Declarado e dedutível da indexação dos extremos |
| R3 desloca cada crossing extremo através da seed strand | Declarado pelos autores |
| R1 remove cada crossing extremo após o R3 | Declarado pelos autores |
| Isotopia relativa a \(\partial\Delta_s\) | Declarada pelos autores |
| Versão com sinais invertidos para (s=-) | Declarada pelos autores |
| R2 insere par cancelável \((s,-s)\) no disco residual | Declarado pelos autores |
| Seis portos e sua correspondência em cada R3 | Não especificados textualmente |
| Ausência de outros arcos dentro de cada disco R3 | Não certificada independentemente |
| Reconstrução planar completa dos dois filmes R3 | Pendente |

## 5. Consequência para a auditoria G2

A lacuna ficou mais delimitada. Já não é correto dizer que o texto não descreve a localização ou a natureza das operações: ele identifica os dois crossings extremos, a seed strand, a ordem R3→R1 em cada extremo e a condição relativa à fronteira.

A lacuna remanescente é geométrica e combinatória: falta uma transcrição independente, com portos, incidências, ordem cíclica e over/under, que permita verificar que cada região desenhada realiza exatamente um R3 local sem arcos adicionais. Assim, a declaração textual dos autores é clara, mas não equivale ao certificado independente exigido pelo nosso protocolo.

**Veredito:** G2 continua não homologada e não refutada. A sequência abstrata e a contabilidade de sinais para L=3 estão especificadas; a realização planar local continua sem certificado independente.

## 6. Próxima etapa — AH.7.607

Construir um esquema de dados de duas instâncias locais, esquerda e direita, usando apenas os dados textuais já fixados. O esquema deve:
- compartilhar a mesma seed strand abstrata, mas manter discos locais distintos;
- registrar (z_L\neq z_R);
- impor a sequência R3→R1 em cada extremo;
- parametrizar (s\in\{+,-\}) e testar a inversão global de sinais;
- representar a inserção R2 separadamente, dentro do disco residual;
- manter os seis portos, rotações e relações over/under como campos obrigatórios ainda não preenchidos, sem gerar certificado positivo enquanto estiverem ausentes.

O objetivo será preparar uma especificação auditável sem transformar afirmações do artigo em evidência geométrica independente.
