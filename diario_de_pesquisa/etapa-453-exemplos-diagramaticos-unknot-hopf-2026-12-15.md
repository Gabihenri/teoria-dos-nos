# Etapa 453 — exemplos diagramáticos: nó trivial e enlace de Hopf — 15/12/2026

## 1. Objetivo e relação com etapas anteriores

Construir exemplos diagramáticos verificáveis após a formalização dos diagramas regulares (Etapa 452). Os fundamentos do nó trivial, do teorema de Reidemeister e do número de enlace de Hopf já aparecem, respectivamente, nos arquivos de fundamentos e nas Etapas 171–175. Esta etapa não os reapresenta como descobertas novas: reúne dados diagramáticos explícitos e testa o alcance real dos movimentos.

## 2. Nó trivial: diagrama com uma volta

Seja D₁ um diagrama de uma única componente que coincide com um círculo simples fora de um disco Δ e, dentro de Δ, contém uma pequena volta com exatamente um cruzamento (um kink). A informação sobre/por baixo é a de uma volta de Reidemeister I. Seja D₀ o círculo simples obtido ao retirar essa volta.

A sequência é
\[
D_1 \xrightarrow{\,RI^{-1}\,} D_0.
\]
O movimento ocorre inteiramente em Δ; o diagrama permanece fixo fora de Δ. D₀ tem zero cruzamentos e representa o nó trivial. Pelo movimento RI, D₁ representa o mesmo nó. Isso fornece um certificado diagramático de trivialidade para D₁, não uma regra para remover qualquer cruzamento arbitrário.

Na codificação combinatória usada pelo verificador, D₁ tem um cruzamento auto-cruzado e D₀ tem zero. O cruzamento de D₁ não é misto, pois os dois ramos pertencem à mesma componente.

## 3. Enlace de Hopf: diagrama orientado completo por dados de trança

Fixamos a convenção de trança positiva e tomamos o fecho da trança de duas cordas
\[
\widehat{\sigma_1^2}.
\]
Como o expoente é 2, o fecho tem duas componentes. O diagrama padrão tem dois cruzamentos mistos positivos. Uma codificação completa local dos dados de cruzamento é:

| Componente orientada | Passagem no cruzamento 1 | Passagem no cruzamento 2 |
|---|---|---|
| A | sobre (O1) | por baixo (U2) |
| B | por baixo (U1) | sobre (O2) |

Os dois cruzamentos têm sinal \(+1\) na convenção positiva adotada. A codificação especifica incidência, componente, orientação de percurso e ramo superior/inferior; a representação geométrica usual é o fecho da trança indicada. Não se deve confundir o código com uma figura em escala.

Pela fórmula já demonstrada na Etapa 175,
\[
\operatorname{lk}(A,B)=\frac12(+1+1)=1.
\]
Se invertermos a orientação de exatamente uma componente, o número passa a \(-1\). Se invertermos ambas, permanece \(+1\).

## 4. O que os movimentos de Reidemeister permitem — e o que não permitem

A sequência explícita do nó trivial é \(D_1\to D_0\) por \(RI^{-1}\).

Para o Hopf, não existe sequência de movimentos de Reidemeister que transforme seu diagrama no diagrama do unlink de duas componentes. De fato, cada movimento preserva o tipo de enlace; equivalentemente, o número de enlace permanece invariante. O diagrama de Hopf tem \(\operatorname{lk}=1\), enquanto o unlink tem \(\operatorname{lk}=0\).

Em particular, uma aplicação de RII que cria ou remove dois cruzamentos entre componentes produz sinais opostos e contribuição total zero. Ela não pode criar o par de cruzamentos positivos do Hopf a partir do unlink. RIII apenas rearranja a posição dos três cruzamentos envolvidos e preserva seus sinais e pares de componentes. RI cria ou remove um cruzamento de uma componente consigo mesma, que não entra no número de enlace.

Assim, a afirmação correta não é que o Hopf se simplifica até o unlink: é que o seu diagrama padrão é um representante com dois cruzamentos e o invariante prova que não pode ser reduzido a zero cruzamentos por Reidemeister.

## 5. Auditoria computacional

O verificador da Etapa 453 testa os seguintes dados finitos:

1. a sequência RI⁻¹ reduz a contagem do diagrama de uma volta de 1 para 0;
2. a codificação do Hopf contém duas componentes e dois cruzamentos mistos, ambos positivos;
3. a soma assinada é 2 e o número de enlace calculado é 1;
4. inverter uma orientação troca o sinal; inverter ambas preserva o sinal;
5. um par RII de sinais opostos contribui zero;
6. RI não altera a soma mista e RIII conserva a lista de sinais e pares de componentes.

O programa verifica a aritmética e a consistência da codificação declarada. Não é um reconhecedor geral de diagramas, nem prova automaticamente o teorema de Reidemeister ou a impossibilidade topológica; esta última decorre da invariância matemática do número de enlace estabelecida na Etapa 175.

## 6. Resultado e limites

- **Nó trivial:** exemplo explícito com sequência de um movimento \(RI^{-1}\).
- **Hopf:** fecho de \(\sigma_1^2\), com código orientado de dois cruzamentos positivos e \(\operatorname{lk}=1\).
- **Separação:** Hopf não é equivalente ao unlink de duas componentes, pois seus números de enlace diferem.
- **Limite:** não foi fornecida uma enumeração de todos os diagramas de Hopf nem uma sequência de Reidemeister entre representações arbitrárias; a codificação é a representação padrão de trança.
- **Originalidade/prioridade:** nenhuma alegação. São exemplos clássicos, agora reunidos com verificações reproduzíveis.
- **Bibliografia:** permanece preliminar; as referências das Etapas 171–175 são pontos de partida, não auditoria bibliográfica exaustiva.

## Arquivos

- Verificador: \`scripts/borromean_stage453_diagrammatic_examples.py\`
- Certificado: \`certificados/borromean_stage453_diagrammatic_examples.json\`
- Workflow: \`.github/workflows/borromean-stage453.yml\`

**Status:** aguardando execução de CI.
