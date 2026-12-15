# Etapa 363 — Nó quociente trivial e número de ligação três — 15/12/2026

## Resultado principal

Com a contagem singular da Etapa 361 e o eixo não enodado da Etapa 362, podemos identificar mais precisamente o quociente do enlace Borromeano.

Seja \(\overline L\) a imagem do enlace Borromeano pelo quociente de ordem três, e seja \(\overline A\) o eixo singular. Então:

\[
\boxed{
\overline L\text{ é um unknot},\qquad
\overline A\text{ é um unknot},\qquad
|\operatorname{lk}(\overline L,\overline A)|=3.
}
\]

Não concluímos que o par seja o enlace toroidal \(T(2,6)\); componentes individuais não enodadas e número de ligação não determinam, em geral, o tipo de enlace.

## 1. Grupo fundamental do espaço subjacente

A Etapa 361 provou que existe uma única componente singular. Seu estabilizador local é gerado por \(t\), a menos de conjugação e inversão. Para passar do grupo fundamental orbifold ao grupo fundamental do espaço topológico subjacente, matamos os grupos de isotropia. Como há uma única componente singular:
\[
\pi_1(|\mathcal O|)
\cong \Gamma/\langle\!\langle t\rangle\!\rangle.
\]

Aqui \(\Gamma=G\rtimes_\sigma C_3\) tem os geradores \(a=g_{68},b=g_{665},c=g_{668},t\), com
\[
t a t^{-1}=a^{-1}bc,\quad
t b t^{-1}=a^{-1}b,\quad
t c t^{-1}=b^{-1}.
\]

Impondo \(t=1\), obtemos:
\[
a=a^{-1}bc,\qquad b=a^{-1}b,\qquad c=b^{-1}.
\]
A segunda igualdade implica \(a=1\); a terceira implica \(c=b^{-1}\). A primeira fica automaticamente satisfeita.

Substituindo \(a=1,c=b^{-1}\) nos relatores originais \(A,B\), ambos reduzem à palavra vazia no grupo livre de um gerador. Logo:
\[
\boxed{\Gamma/\langle\!\langle t\rangle\!\rangle
\cong\langle b\mid\ \rangle\cong\mathbb Z.}
\]

Pela Etapa 362, o espaço ambiente do quociente é \(S^3\), e a órbita dos três componentes do enlace é um único nó \(\overline L\). Portanto \(\pi_1(S^3\setminus\overline L)\cong\mathbb Z\).

Um nó em \(S^3\) cujo grupo é infinito cíclico é o unknot: a longitude está no núcleo da aplicação \(\pi_1(\partial E)\to\pi_1(E)\); pelo teorema do laço, ela limita um disco no exterior. A fronteira toroidal é compressível e, pela irreducibilidade do exterior, o exterior é um sólido-toro. Assim:
\[
\boxed{\overline L\text{ é o unknot}.}
\]

## 2. Número de ligação com o eixo

A Etapa 338 identificou o gerador primitivo da translação ao longo do eixo fixo:
\[
h=g_{665}g_{68}^{-1}g_{668}^{-1}g_{665}.
\]
Sua classe na homologia do exterior Borromeano é
\[
[h]=(1,1,1)\in H_1(M;\mathbb Z)\cong\mathbb Z^3.
\]
Na base meridiana, as coordenadas de uma curva são seus números de ligação com os três componentes. Portanto o eixo fixo liga-se uma vez a cada componente Borromeano, com orientações compatíveis.

Pela Etapa 362, o eixo é um unknot. O complemento de um unknot é um sólido-toro; a cobertura cíclica ramificada de grau três, restrita aos complementos dos eixos, é uma cobertura regular não ramificada de grau três entre sólidos-toro. Em homologia de primeira ordem, o mapa da cobertura multiplica por três:
\[
p_*:H_1(S^3\setminus A)\longrightarrow
H_1(S^3\setminus\overline A),
\qquad p_*(\mu)=3\overline\mu.
\]

Cada componente Borromeano é um levantamento de grau um de \(\overline L\), pois os três componentes formam uma órbita livre. Como cada levantamento tem número de ligação \(+1\) com o eixo, segue que
\[
\operatorname{lk}(\overline L,\overline A)=3
\]
para as orientações escolhidas. Sem fixar essas orientações, a conclusão intrínseca é:
\[
\boxed{|\operatorname{lk}(\overline L,\overline A)|=3.}
\]

## 3. Estrutura do par quociente

O que foi provado:
- o espaço ambiente subjacente é \(S^3\);
- o eixo de ramificação é um unknot;
- a imagem do enlace Borromeano é um único nó;
- esse nó quociente também é um unknot;
- o número de ligação absoluto entre os dois é três.

O que não foi provado:
- que o par seja isotópico ao enlace toroidal \(T(2,6)\);
- que os dois componentes estejam posicionados em um toro comum;
- uma apresentação diagramática ou isotopia explícita do par.

## 4. Reprodutibilidade

- Script: scripts/borromean_stage363_quotient_knot_unknot_linking.py
- Certificado: certificados/borromean_stage363_quotient_knot_unknot_linking.json
- Entradas: certificados das Etapas 335, 338, 361 e 362.
- CI: .github/workflows/borromean-stage363.yml.

**Classificação:** grupo do nó quociente calculado exatamente como \(\mathbb Z\); tipo de nó trivial provado pelo teorema do laço; número de ligação absoluto três deduzido da cobertura cíclica e da classe homológica do eixo. O tipo completo do enlace de dois componentes no quociente continua em aberto.

## Verificação CI

A CI dedicada concluiu com `success`: [execução 49500245346](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49500245346). O certificado `certificados/borromean_stage363_quotient_knot_unknot_linking.json` confirma que, após impor (t=1), as relações dão (g_{68}=1), (g_{668}=g_{665}^{-1}), e os dois relatores se reduzem à identidade. A apresentação restante é \(\langle b\mid\ \rangle\cong\mathbb Z\).
