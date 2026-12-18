# AH.7.604 — confronto visual independente da figura G2 (L=3)

**Data:** 17/12/2026  
**Fonte primária:** Avishy Carmi e Eliahu Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, pp. impressas 45–46.  
**Escopo:** leitura visual independente da prancha L=3, comparada com a construção geométrica genérica AH.7.603.  
**Status:** sequência macro confirmada; transcrição completa dos discos locais não homologada. G2 permanece sob auditoria.

## 1. Fonte e leitura direta

A prancha da página impressa 45 apresenta o estado excepcional e uma sequência local à esquerda: movimento R3 seguido de movimento R1. O texto imediatamente acima informa que o crossing extremo residual é deslizado sobre a strand seed pelo R3 e depois removido por R1; a versão com sinal invertido aplica o movimento relativo à fronteira correspondente.

A página impressa 46 apresenta a ilustração para L=3. A sequência desenhada é:
1. estado inicial com três crossings residuais, todos de sinal s;
2. dois movimentos R3, indicados como 2×R3, um em cada região extrema destacada;
3. dois movimentos R1, indicados como 2×R1;
4. um movimento R2, indicado como R2, que insere o par cancelável de sinais (-s,s) segundo a reindexação adotada no texto.

A sequência macroscópica é consistente com a descrição algébrica: 3 → 1 → 3 crossings residuais, terminando com o padrão de sinais (-s,s,s) após a inserção/reindexação descrita pelos autores.

## 2. O que a figura permite afirmar visualmente

- Há duas regiões verdes extremas associadas aos dois movimentos R3.
- As mesmas regiões extremas são usadas na etapa seguinte para os dois movimentos R1.
- O desenho apresenta uma configuração intermediária com a porção central do twist preservada.
- A etapa final é identificada explicitamente como R2.
- As setas indicam orientações das strands no esquema.
- A sequência de tipos de movimento e a contabilidade de crossings são legíveis.

Essas observações são afirmações sobre a prancha como esquema, não uma transcrição combinatória completa dos diagramas.

## 3. Comparação com AH.7.603

AH.7.603 construiu um modelo genérico de R3 com três arcos espaciais disjuntos, seis extremos fixos e um único evento triplo projetado. O modelo fornece um padrão matemático de referência para testar um disco candidato:
- três strands distintas;
- um crossing por par de strands;
- ordem over/under coerente;
- seis portos fixos;
- mudança da ordem dos crossings ao atravessar o evento;
- ausência de crossings adicionais no disco.

A figura G2 contém dois discos candidatos distintos na mesma prancha. Não se deve inferir que ambos correspondam ao mesmo certificado apenas porque ambos são rotulados R3. Cada disco precisa de transcrição própria, orientação local e correspondência de fronteira própria.

## 4. Matriz de auditoria dos dois discos R3

| Dado exigido | Disco R3 esquerdo | Disco R3 direito |
|---|---|---|
| Existência de região local destacada | visualmente indicada | visualmente indicada |
| Três strands identificáveis sem ambiguidade | unknown | unknown |
| Seis portos individualizados | unknown | unknown |
| Correspondência porto a porto antes/depois | unknown | unknown |
| Ordem dos dois crossings em cada strand | unknown | unknown |
| Relações over/under em cada crossing | parcialmente sugeridas pelo desenho; não transcritas | parcialmente sugeridas pelo desenho; não transcritas |
| Sinais orientados recalculados | unknown | unknown |
| Ausência de outros arcos/crossings no disco | não demonstrada pela prancha | não demonstrada pela prancha |
| Isotopia relativa à fronteira do disco | afirmada no texto para o movimento descrito; não reconstruída independentemente a partir dos pixels | afirmada no texto para o movimento descrito; não reconstruída independentemente a partir dos pixels |

O uso de `unknown` é deliberado. Não substituímos por inferências os dados que a imagem esquemática não fixa de modo verificável.

## 5. Distinção entre evidência textual e evidência visual

Há duas fontes de evidência distintas:
- **Texto do artigo:** os autores afirmam que o R3 é um movimento relativo à fronteira do disco local e descrevem a sequência R3 seguida de R1.
- **Prancha:** ilustra os movimentos e destaca regiões candidatas, mas não fornece uma lista formal de portos, um sistema de rotações, uma codificação de over/under nem uma prova visual de que não existam arcos adicionais dentro dos discos.

A afirmação textual dos autores é parte do argumento publicado; nossa auditoria independente precisa verificar se a representação concreta usada no argumento satisfaz as condições geométricas. Repetir a afirmação do artigo não seria uma verificação independente.

## 6. Veredito AH.7.604

**Confirmado:** sequência esquemática 2R3 → 2R1 → R2 e contabilidade global 3 → 1 → 3 no caso L=3.

**Compatível, mas não homologado:** os dois movimentos R3 desenhados são compatíveis, no nível esquemático, com movimentos locais do tipo realizado pela família geométrica AH.7.603.

**Não demonstrado independentemente:** identificação dos seis portos em cada disco, mapa de correspondência, rotação cíclica, sinais, ausência de outros arcos e certificação geométrica individual dos dois discos.

**Conclusão:** G2 não está refutada, mas também não está homologada. A construção AH.7.603 prova a disponibilidade de um modelo geométrico genérico de R3; ela não prova que os dois desenhos G2 sejam instâncias desse modelo.

## 7. Próxima etapa — AH.7.605

Fazer uma auditoria de resolução e incidência separada para cada círculo verde. O trabalho deve:
1. ampliar/cortar cada região sem alterar a fonte;
2. rastrear visualmente cada ramo até cruzar a fronteira do círculo;
3. registrar portos apenas quando o traçado for inequívoco;
4. marcar como `unknown` toda incidência ou relação over/under ambígua;
5. verificar se a fronteira do círculo pode ser substituída por um disco local contendo somente as três strands;
6. não converter a transcrição parcial em certificado positivo.

Se a imagem disponível não permitir rastreamento confiável, a conclusão correta será solicitar uma fonte vetorial ou imagem de maior resolução, mantendo a auditoria inconclusiva.
