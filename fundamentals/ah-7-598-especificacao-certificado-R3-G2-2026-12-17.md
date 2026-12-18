# AH.7.598 — Especificação matemática de um certificado local para Reidemeister III em G2

**Data:** 17/12/2026  
**Escopo:** formalizar os dados necessários para certificar os dois movimentos R3 extremos de G2, sem afirmar que a figura publicada já foi transcrita.  
**Status:** especificação matemática e protocolo de verificação; ainda não há certificado geométrico preenchido para G2.

## 1. Por que o verificador RII existente não basta

O verificador planar atual recebe uma rotação planar, pares de darts, dois crossings e um candidato a bigon. Ele pode testar propriedades combinatórias de uma configuração RII fornecida. Não modela uma tripla de strands nem compara dois diagramas locais relacionados por R3.

Portanto, não se deve reutilizar uma aprovação do verificador RII como se fosse uma certificação de R3. O objeto e as obrigações matemáticas são diferentes.

## 2. Modelo local de R3

Considere um disco fechado D cuja fronteira transversaliza exatamente seis extremidades de strands. Dentro de D há três arcos imersos, pertencentes a três strands distintas A, B e C. Cada par de strands cruza transversalmente uma vez:
- A com B;
- A com C;
- B com C.

Não há outros crossings, vértices ou componentes dentro de D. Os três crossings formam o triângulo local característico do movimento R3.

A configuração de altura deve ser consistente. Depois de escolher uma convenção de altura, os três strands admitem uma ordem total, por exemplo A acima de B acima de C. Consequentemente:
- A passa por cima de B no crossing A∩B;
- A passa por cima de C no crossing A∩C;
- B passa por cima de C no crossing B∩C.

As outras ordens totais são obtidas por permutação dos nomes. Uma configuração em que as relações over/under formam um ciclo (A>B, B>C, C>A) não representa a configuração local ordinária de R3.

O movimento troca a posição relativa do crossing de uma strand com o crossing formado pelas outras duas. Os seis pontos de interseção com ∂D permanecem fixos, assim como a identidade e a orientação de cada strand na fronteira.

## 3. Dados obrigatórios do certificado

Um certificado candidato deve conter dois estados, before e after, e um mapa de correspondência entre eles.

### 3.1 Fronteira
- Identificador do disco local D.
- Orientação do plano e ordem cíclica dos seis portos.
- Identidade da strand incidente em cada porto.
- Sentido de orientação de cada strand ao atravessar a fronteira.
- Prova de que a ordem e os dados de fronteira são idênticos em before e after.

### 3.2 Crossing records
Para cada estado:
- exatamente três crossings, com IDs locais distintos;
- em cada crossing, quatro darts distintos em ordem cíclica;
- partição dos darts em dois pares opostos;
- identidade das strands em cada par;
- strand superior;
- orientação dos dois ramos;
- sinal calculado pela convenção calibrada do projeto;
- incidência dos arcos entre crossings e portos.

### 3.3 Correspondência
O mapa before_to_after deve:
- preservar os três IDs de strands;
- preservar os seis portos e sua ordem cíclica;
- associar cada crossing ao mesmo par não ordenado de strands;
- preservar a relação over/under de cada par;
- preservar o sinal orientado de cada crossing correspondente;
- alterar somente a ordem local de passagem que caracteriza R3.

Não é permitido renomear strands ou portos para forçar a correspondência.

## 4. Condições necessárias de validade

Um verificador combinatório futuro deve rejeitar o certificado se qualquer uma destas condições falhar:

1. O disco local não tem exatamente seis portos distintos.
2. Um porto não tem exatamente uma incidência.
3. Há menos ou mais de três strands distintas.
4. Algum par de strands não cruza exatamente uma vez.
5. Há crossings adicionais dentro do disco.
6. Um crossing não tem quatro semiarcos distintos ou não tem dois pares opostos.
7. A ordem cíclica local diverge do sistema de rotações declarado.
8. A relação over/under não induz uma ordem total coerente das três strands.
9. A orientação de uma strand é descontínua.
10. O mapa before/after não preserva os seis portos orientados.
11. O sinal de algum crossing correspondente muda sem uma alteração justificada da convenção.
12. A fronteira do disco ou a região triangular não pode ser identificada sem ambiguidade.

A condição 8 é especialmente importante: uma sequência cíclica de relações over/under não pode ser aceita como se fosse uma ordem de altura válida para o modelo local de R3.

## 5. O que o verificador pode e não pode provar

Um verificador de dados pode certificar que a transcrição satisfaz as condições combinatórias declaradas. Um verificador de rotação pode testar a consistência da ordem cíclica e da realização planar fornecida.

Nenhum desses testes, isoladamente, demonstra que os pixels da figura publicada correspondem à transcrição, que o disco escolhido está livre de arcos externos ou que existe o filme isotópico pretendido. Essas obrigações exigem uma inspeção geométrica independente da figura e uma justificativa topológica do suporte local.

A prova de R3 deve, portanto, combinar:
- correspondência visual figura→transcrição;
- validade da configuração local de três strands;
- preservação da fronteira orientada;
- identificação do movimento dentro de D, sem alterar o exterior.

## 6. Aplicação a G2, L=3

Para cada extremo, esquerdo e direito, será necessária uma ficha separada. A inspeção anterior identifica visualmente as regiões onde o artigo pretende executar os movimentos, mas ainda não determina com segurança:
- os seis portos do disco;
- os três strands envolvidos;
- os três crossings correspondentes;
- as relações over/under em cada crossing;
- os sinais recalculados a partir das orientações;
- a fronteira exata do disco local.

Todos esses campos permanecem unknown até leitura direta suficiente. Não se deve preencher por analogia com os PDs externos.

## 7. Decisão AH.7.598

**Resultado:** especificação do objeto matemático e das condições de um certificado R3 local.

**Não realizado:** transcrição de qualquer um dos dois discos R3 de G2; implementação de um verificador; homologação geométrica da conversão excepcional.

**Estado de G2:** permanece sob objeção séria, sem homologação e sem refutação.

## 8. Próxima etapa

AH.7.599 deve construir uma fixture sintética mínima de R3 com três strands ordenadas em altura, seis portos e três crossings. A fixture servirá para testar a futura estrutura de dados e os casos adversariais. Ela não será apresentada como reconstrução da figura de Carmi–Cohen.

Somente depois da fixture sintética passar por testes positivos e negativos será iniciada a transcrição independente dos dois discos extremos da prancha L=3.
