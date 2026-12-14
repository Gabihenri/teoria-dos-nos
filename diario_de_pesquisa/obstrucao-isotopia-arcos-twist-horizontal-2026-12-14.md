# Auditoria: isotopia dos arcos parametrizadores sob o twist horizontal — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** critério topológico demonstrado; aplicação aos arcos específicos da Figura 13(c) ainda depende da leitura combinatória completa.

## 1. Correção da etapa anterior

O programa anterior propunha construir uma isotopia relativa aos punctures entre cada arco parametrizador \(a_j\) e sua imagem \(D_0(a_j)\). Essa existência não pode ser presumida. Um Dehn twist não trivial altera, em geral, classes relativas de arcos que atravessam seu anel de suporte.

A naturalidade do Teorema 5.2 de *Thin links and Conway spheres* afirma
\[
\widetilde{\mathrm{Kh}}(\tau(T))=\tau(\widetilde{\mathrm{Kh}}(T)),
\]
mas não afirma que \(\tau\) preserve o sistema de arcos parametrizadores. A parametrização é parte da construção: dois arcos pontilhados da Figura 13(c); interseções com esses arcos são geradores e caminhos entre interseções são diferenciais. A Seção 6.1 usa a parametrização específica e a Figura 13(d) registra que os arcos terminam nos vértices dos quadrados do puncture especial.

Além disso, os autores dizem explicitamente na discussão da Figura 17 que a descrição por cisalhamento é não graduada e que a informação de graduação é sutil. Logo, naturalidade geométrica não resolve o shift absoluto.

## 2. Lema do anel: critério de não isotopia

Seja \(C\) uma curva simples essencial que delimita o anel de suporte de um Dehn twist \(T_C\) em uma superfície pontuada. Seja \(A\) esse anel e \(\alpha\) um arco próprio com extremidades fixas fora de \(A\), que atravessa \(A\) de uma componente de fronteira à outra.

**Lema.** Se \(\alpha\) atravessa \(A\) uma vez, então \(T_C(\alpha)\) não é homotópico a \(\alpha\) relativamente às extremidades, desde que \(C\) seja essencial e não trivial no grupo fundamental da superfície pontuada.

**Prova.** Identifique o anel com \(S^1\times[0,1]\) e considere seu recobrimento universal \(\mathbb R\times[0,1]\). Um arco transversal ao anel levanta a um caminho que liga uma componente de fronteira à outra. O Dehn twist faz uma volta longitudinal antes de sair: o levantamento de \(T_C(\alpha)\) termina numa translação inteira diferente na fronteira de saída em relação ao levantamento de \(\alpha\). Como essa translação representa a classe não trivial do núcleo do anel, os caminhos não são homotópicos com extremidades fixas. \(\square\)

Mais geralmente, para um arco com travessias assinadas, a diferença de enrolamento no recobrimento anular é controlada pelo número algébrico de travessias. Se o arco não atravessa o anel, o twist pode ser escolhido identidade nele e o arco fica fixo.

## 3. Consequência para a nossa pergunta

Há duas situações distintas:

- **Arco disjunto do suporte:** \(D_0(a_j)=a_j\) como representante, e a comparação pode ser feita localmente.
- **Arco atravessa o suporte:** em geral, \(D_0(a_j)\) e \(a_j\) não são isotópicos relativamente aos punctures e às extremidades. Não existe então uma isotopia \(H_t\) do tipo proposto anteriormente. A comparação correta é pela ação do mapping class group sobre o sistema parametrizador e pela equivalência induzida nos complexos.

O fato de \(D_0\) fixar \(s_{2n}(0)\) não decide em qual caso estão os arcos. Uma curva pode ser disjunta do anel enquanto arcos que a encontram transversalmente o atravessam.

## 4. O que falta identificar na Figura 13(c)

A figura deve ser lida no mesmo modelo da Figura 14(d), identificando:
1. os extremos de cada arco e quais são fixados pontualmente;
2. a curva essencial \(C\) que define o twist horizontal;
3. o número algébrico de travessias de cada arco pelo anel de suporte;
4. se a ação troca os dois arcos ou preserva cada um como classe.

Não atribuímos ainda um número de enrolamento aos arcos da Figura 13(c), pois o texto extraído da publicação não especifica essa incidência. A figura esquemática precisa ser reconstruída antes de declarar não isotopia para os arcos concretos.

## 5. Consequência para a graduação

Se o sistema de arcos muda de classe relativa, a correspondência dos geradores pela aplicação \(D_0\) continua válida entre a parametrização original e a parametrização transportada, mas isso não fornece uma identificação com os geradores da parametrização fixa. Para comparar os complexos graduados, é preciso:
- calcular a ação de \(D_0\) no sistema de arcos;
- usar a equivalência natural correspondente no modelo algébrico;
- acompanhar os rótulos dos morfismos em \(\mathcal B\) e os graus;
- separar shift relativo de normalização absoluta.

Não se deve inventar uma isotopia de arcos nem deduzir shift zero da fixação pontual da curva.

## 6. Referências primárias

- Kotelskiy, Watson e Zibrowius, *Thin links and Conway spheres*, §§5.1, 5.2 e 6.1–6.3; Figura 13(c)–(d), Figura 17; DOI: 10.1112/S0010437X24007152.
- A parametrização por dois arcos e a identificação de geradores/diferenciais são descritas na §5.1. A naturalidade sob \(\operatorname{Mod}(S^2_4)\) é o Teorema 5.2. A ressalva de que a descrição por cisalhamento é não graduada aparece na discussão da Figura 17.

**Conclusão:** a isotopia \(D_0(a_j)\simeq a_j\) é uma questão a provar, não uma etapa garantida. O problema foi refinado para o cálculo das classes relativas dos dois arcos no anel do twist. O shift absoluto continua em aberto.
