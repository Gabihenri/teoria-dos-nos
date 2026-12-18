# AH.7.607 — esquema auditável das duas instâncias R3 de G2

**Data:** 17/12/2026  
**Base:** reconstrução textual AH.7.606; verificadores locais R3 e de incorporação planar desenvolvidos nas etapas AH.7.599–AH.7.603.  
**Status:** template de transcrição criado; nenhum certificado geométrico foi preenchido ou aprovado.

## 1. Objetivo

Separar a operação global G2 em duas instâncias locais:
- instância esquerda, no disco Δ_L, com crossing extremo distinguido z_L;
- instância direita, no disco Δ_R, com crossing extremo distinguido z_R.

Ambas usam a mesma identidade abstrata para a seed strand σ, mas têm discos e transcrições locais separados. O texto da fonte afirma z_L ≠ z_R para L ≥ 3. Para L = 3, esse requisito impede colapsar as duas operações numa única instância.

## 2. Artefato criado

Foi criado o arquivo fundamentals/g2-l3-two-r3-transcription-template.json.

O arquivo contém:
- parâmetro de sinal s ∈ {+,−}, ainda não escolhido;
- identidade compartilhada da seed strand;
- IDs distintos z_L,z_R;
- dois discos locais independentes;
- estados before/after para cada R3;
- campos separados para seis portos, ordem cíclica, caminhos das strands, crossings, over/under, sinais e sistema de rotação;
- correspondência de portos antes/depois;
- controle explícito da ausência de arcos/crossings adicionais;
- remoção R1 subsequente do crossing extremo correspondente;
- estado residual e inserção R2 mantidos fora dos discos R3;
- bloqueios que impedem interpretar o template incompleto como certificado.

Os campos geométricos não observados foram deixados como null. Não foram preenchidos por analogia com o modelo genérico AH.7.603.

## 3. Regras de preenchimento e validação

1. **Evidência por campo:** cada dado não trivial deve apontar para a fonte visual/textual e para o método de leitura.
2. **Portos:** exatamente seis por estado local, cada um identificado uma única vez e pertencente a uma das três strands.
3. **Ordem cíclica:** registrar a ordem no sentido declarado para a fronteira do disco; não inferir a partir da posição aproximada no raster.
4. **Correspondência:** cada porto antes deve corresponder ao mesmo ramo orientado depois; a fronteira não pode ser permutada.
5. **Crossings:** exatamente três no modelo R3 padrão, um para cada par de strands; identificar explicitamente o crossing extremo que será removido por R1.
6. **Over/under:** registrar a strand superior em cada crossing e verificar coerência com uma ordem total de alturas.
7. **Sinais:** calcular pela convenção de orientação explicitada no certificado; não copiar sinais da figura sem cálculo.
8. **Disco vazio de conteúdo extra:** a transcrição deve justificar que não existem outros arcos ou crossings no interior do disco além dos três crossings do R3.
9. **Dois lados:** validar Δ_L e Δ_R separadamente antes de qualquer afirmação global.
10. **Inversão de sinal:** repetir a auditoria para s = −, invertendo globalmente os sinais; a topologia e a incidência não devem ser alteradas por mera troca de convenção de sinal.

## 4. Separação das operações

O template mantém o R2 no estado residual, fora dos dois objetos locais. Isso evita usar o par cancelável para preencher lacunas do certificado R3.

A sequência de contagem para L=3 permanece:
3 →(2R3+2R1) 1 →(R2) 3.
Essa contabilidade é uma afirmação global da construção; não substitui a validação de cada disco local.

## 5. Compatibilidade com os verificadores existentes

O verificador estrutural AH.7.599 exige os dados combinatórios do R3 e a preservação dos portos. O verificador planar AH.7.601–AH.7.602 exige sistema de rotação, pareamento de arestas, caminhos conectados de strands e uma face de fronteira comum.

O template ainda não pode ser submetido a esses verificadores: os campos estão deliberadamente vazios. Mesmo quando preenchidos, a aprovação dos verificadores demonstrará consistência da transcrição fornecida, não que ela reproduz corretamente os pixels da figura de Carmi–Cohen. Essa última correspondência exige auditoria visual independente.

## 6. Veredito

AH.7.607 entrega uma estrutura de dados auditável para as duas operações, preservando a separação entre:
- alegações textuais dos autores;
- observações visuais;
- transcrição geométrica;
- validação combinatória;
- validação da incorporação planar.

Nenhum dado visual ambíguo foi convertido em fato. G2 continua não homologada e não refutada.

## 7. Próxima etapa — AH.7.608

Investigar se é possível recuperar uma fonte gráfica de maior fidelidade (PDF vetorial, fonte TeX ou figura suplementar) e, em paralelo, preparar uma validação de consistência do template que rejeite qualquer tentativa de submissão enquanto houver campos obrigatórios nulos. Não criar fixture positiva baseada em dados inventados.
