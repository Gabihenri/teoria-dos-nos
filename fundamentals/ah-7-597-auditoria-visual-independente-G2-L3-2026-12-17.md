# AH.7.597 — Auditoria visual independente da conversão excepcional G2 (L=3)

**Data:** 17/12/2026  
**Fonte primária:** Carmi–Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, páginas impressas 45–46.  
**Estado:** inspeção visual direta e registro de obrigações; não é transcrição PD nem certificação de isotopia.

## 1. Objetivo

Reinspecionar a conversão excepcional G2 diretamente na prancha do PDF, mantendo os códigos PD da auditoria externa fora da leitura inicial. A pergunta é se os desenhos e o texto sustentam a sequência local declarada e quais dados ainda faltam para transformar a ilustração em certificado combinatório independente.

## 2. Leitura direta da página impressa 45

O texto define, para s em {+,-}, o estado excepcional Xi_s = ([s,s;s,s]; Z={s}^L). Identifica z_L,z_R como os dois crossings extremos distintos do twist residual, adjacentes aos clasps esquerdo e direito. A distinção é justificada pela hipótese L≥3.

A sequência descrita é:
1. no extremo esquerdo, um movimento R3 desliza z_L através do seed strand;
2. um movimento R1 remove o crossing/volta local resultante;
3. para s=-, usa-se a versão com sinais invertidos do movimento relativo à fronteira;
4. repete-se a sequência no extremo direito para z_R.

A fórmula impressa afirma que o bloco homogêneo residual passa de comprimento L para L-2, mantendo os quatro sinais de clasp:
D(Xi_s) ≅ D([s,s;s,s]; Z={s}^{L-2}), relativamente à fronteira do disco de plantio.

A mesma página então insere, dentro do disco do twist residual, um par RII cancelável de sinais (s,-s), restaurando o comprimento L. Após reindexação, a palavra residual tem L-1 entradas s e uma entrada -s, logo não é um dos dois extremos homogêneos. A fonte conclui a conversão para um estado não excepcional.

## 3. Leitura direta da prancha L=3 — página impressa 46

A prancha contém três transições diagramáticas:

| Transição | O que a legenda declara | O que a imagem permite registrar |
|---|---|---|
| estado inicial → estado intermediário | 2×R3 | duas regiões extremas circuladas são modificadas; o corpo central do twist continua presente |
| intermediário → estado seguinte | 2×R1 | as duas pequenas voltas locais destacadas são removidas |
| estado reduzido → estado final | R2 | é inserido um par cancelável no bloco residual |

A legenda do estado inicial fixa ([s,s;s,s]; Z=(s,s,s)). A legenda do estado final fixa ([s,s;s,s]; Z=(-s,s,s)). Assim, para L=3, o resultado ilustrado tem exatamente um sinal invertido e dois sinais preservados, de acordo com a descrição geral L-1 sinais s e um sinal -s, após a escolha de reindexação adotada na figura.

A prancha mostra setas de orientação ao longo dos fios e marca as vizinhanças locais com círculos verdes. Isso é evidência visual da localização pretendida dos movimentos; não fornece, por si só, a lista formal dos quatro semiarcos de cada crossing.

## 4. Contabilidade independente do comprimento

A contabilidade abstrata é consistente:
L →(2R3+2R1) L-2 →(inserção de um par RII) L.
Para L=3, o estado intermediário tem comprimento residual 1, e a inserção de um par RII devolve comprimento 3. Não há conflito aritmético entre a sequência geral e o exemplo.

A contabilidade de comprimento, contudo, não determina a isotopia. Ela só confirma que o número de crossings residuais declarado é compatível com os movimentos listados.

## 5. O que fica visualmente sustentado

- A fonte primária contém o desenho das duas operações extremas R3→R1, e não apenas uma afirmação textual.
- Para L=3, a prancha representa explicitamente duas aplicações de R3, duas de R1 e uma inserção R2.
- A figura final mantém os quatro sinais de clasp indicados e exibe um residual com uma entrada de sinal oposto.
- A localização dos movimentos é apresentada como local, dentro da região do twist/clasp; o texto declara a equivalência relativamente à fronteira do disco de plantio.

## 6. O que permanece sem certificação independente

A inspeção visual não permite preencher com segurança:
1. IDs persistentes dos crossings z_L,z_R e do seed crossing em todos os estágios;
2. a ordem cíclica completa dos quatro semiarcos em cada crossing afetado;
3. os pares de semiarcos que formam cada ramo e a classificação over/under;
4. o sinal calculado a partir das orientações, calibrado à convenção do artigo;
5. os discos de suporte individuais de R3, R1 e R2, com fronteiras explicitadas;
6. a correspondência dos quatro portos orientados antes e depois de cada movimento;
7. a transcrição independente de todos os painéis, sem usar os PDs externos como molde.

Os círculos verdes são marcações ilustrativas de regiões locais; não devem ser tratados automaticamente como certificados de discos de suporte, pois a figura não especifica suas fronteiras topológicas nem prova que não haja outros arcos relevantes no interior.

## 7. Consequência para o protocolo de reconstrução

A ficha de transcrição deve separar os estados da prancha, sem assumir que a notação omega_i usada em registros anteriores coincide automaticamente com cada painel visual. Cada estado receberá um ID neutro (G2-L3-S0, S1, ...), com mapeamento para a nomenclatura da fonte somente após conferência.

A primeira transcrição deve registrar explicitamente os quatro portos e os crossings legíveis; qualquer dado não recuperável do raster fica como "unknown". O verificador de conectividade/rotação pode então testar consistência, mas um resultado positivo continuará condicionado à fidelidade da leitura figura→dados.

## 8. Veredito

**Confirmado:** a sequência de movimentos alegada por G2 está representada na fonte primária, inclusive no exemplo L=3; a contabilidade 3→1→3 é consistente; a palavra final contém um sinal oposto e dois sinais s.

**Não confirmado:** a isotopia relativa à fronteira por uma transcrição independente completa. A auditoria visual não resolve a objeção externa baseada em fechamentos e brackets, porque a correspondência figura→PD ainda não foi validada.

**Classificação:** G2 continua plausível no nível esquemático e sob objeção matemática séria; não homologada, não refutada.

## 9. Próxima obrigação técnica

Construir a transcrição independente do estágio inicial e do primeiro estágio após 2R3, começando pelos dois discos locais extremos. Não avançar ao cálculo de bracket antes de:
- identificar os quatro portos;
- estabelecer a ordem cíclica dos semiarcos;
- identificar over/under e orientação;
- demonstrar que os dois filmes locais preservam a fronteira orientada.

## Referência

Carmi, Avishy; Cohen, Eliahu. *On trivial Jones–Vassiliev polynomials*. arXiv:2606.22410v1, pp. 45–46. https://arxiv.org/pdf/2606.22410
