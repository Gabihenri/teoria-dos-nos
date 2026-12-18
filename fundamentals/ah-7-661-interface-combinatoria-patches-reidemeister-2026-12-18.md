# AH.7.661 — interface combinatória de patches locais de Reidemeister

**Data:** 18/12/2026  
**Branch:** \`main\`

## 1. Objetivo

A AH.7.660 estabeleceu as condições globais necessárias para candidatos R1/R2/R3. Nesta etapa construímos a primeira camada de um certificado local: a interface entre o disco de movimento e o diagrama exterior.

O objetivo é impedir que uma alegação de movimento local seja aceita se mudar a ordem dos ramos que atravessam a fronteira do patch ou se alterar dados declarados como exteriores ao patch.

## 2. Definição da interface

Uma interface de patch é a tupla
\[
I=(A,E,n),
\]
em que:
- \(A=(a_1,\ldots,a_k)\) é a palavra cíclica orientada e marcada dos germes de strand que atravessam a fronteira do disco local;
- \(E\) é uma assinatura combinatória declarada do diagrama fora do disco;
- \(n\in\mathbb{N}\) é o número de crossings estritamente interiores ao disco.

Um certificado candidato é
\[
\mathcal C=(M,I_-,I_+),\quad M\in\{R1,R2,R3\}.
\]

A condição de interface exige:
\[
A_-=A_+,\qquad E_-=E_+,
\]
e a variação local de crossings deve satisfazer
\[
\Delta n\in
\begin{cases}
\{-1,+1\},&M=R1,\\
\{-2,+2\},&M=R2,\\
\{0\},&M=R3.
\end{cases}
\]

A ordem \(A\) é uma palavra cíclica **marcada**: nesta primeira versão não identificamos rotações cíclicas nem reversão. Isso é intencionalmente conservador e evita ocultar uma mudança na correspondência dos attachments. Uma futura versão poderá normalizar o ponto inicial, desde que prove que a marcação é irrelevante para o disco orientado considerado.

## 3. Implementação

Criados:
- \`scripts/verify_reidemeister_patch.py\`
- \`scripts/tests/test_reidemeister_patch.py\`

Estruturas:
- \`PatchInterface\`
- \`ReidemeisterPatchCertificate\`
- \`patch_interface_errors\`

O verificador rejeita:
- tipos de movimento não suportados;
- menos de dois attachments;
- IDs de attachment repetidos;
- contagens negativas;
- mudança da palavra orientada de attachments;
- mudança da assinatura exterior declarada;
- variação de crossings incompatível com o tipo do movimento.

## 4. Limite epistêmico: certificado estrutural não é certificado geométrico

A assinatura \(E\) é fornecida pelo chamador. O módulo ainda não extrai automaticamente o complemento de um disco local a partir de um embedding planar, nem verifica que \(A\) corresponde de fato à interseção transversal do diagrama com a fronteira de um disco.

Também não reconhece o padrão local R1, R2 ou R3. Em particular, uma variação admissível de crossings não demonstra que:
- os crossings estão confinados a um disco;
- os arcos internos têm a configuração de Reidemeister correta;
- as alturas over/under correspondem ao movimento;
- o patch é realizável sem interseções adicionais.

Portanto, uma lista vazia de erros significa somente **compatibilidade estrutural dos dados declarados**. Não é certificado de isotopia, nem prova de que ocorreu um movimento de Reidemeister.

Para alcançar certificação geométrica, ainda precisamos de uma representação planar explícita (por coordenadas racionais ou sistema combinatório de rotação com face/disco local identificado), da fronteira do patch e de um verificador independente de seu padrão local.

## 5. Testes

A suíte nova testa:
1. candidato R3 com interface e exterior preservados;
2. rejeição de ordem de attachments alterada;
3. rejeição de assinatura exterior alterada;
4. rejeição de variação local de crossings incompatível;
5. rejeição de IDs de attachment repetidos.

Esses são testes de contrato estrutural, não exemplos de movimentos topológicos efetivamente realizados.

## 6. Próxima etapa

AH.7.662 deverá construir um patch planar explícito para pelo menos um movimento, começando por R1, com:
- embedding combinatório ou coordenadas racionais;
- disco local identificado;
- sequência ordenada de attachments;
- crossing local antes/depois;
- preservação verificável do exterior;
- prova de que as duas configurações são relacionadas pela isotopia local padrão.

Somente então poderemos chamar o resultado de certificado geométrico de Reidemeister.

## Conclusão

A AH.7.661 acrescenta uma camada auditável de interface local, mas não promove o filtro global a decisor topológico. A distinção entre dados declarados, estrutura verificada e geometria demonstrada permanece explícita.

G2 continua sem homologação geométrica independente.
