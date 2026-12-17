# Segunda revisão adversarial do certificado planar de RII — 17/12/2026

## Escopo

Continuação da revisão do verificador `scripts/verify_planar_rii_bigon.py`, antes de qualquer uso como certificado de uma transcrição dos diagramas de G1 (`L=3`). O objetivo desta rodada foi verificar se a estrutura fornecida é de fato uma rotação planar consistente, e não apenas uma lista de faces que contém um bigon candidato.

## Problemas adicionais identificados

1. **Dart repetido na rotação:** a construção de `sigma` usava um dicionário. Se o mesmo dart aparecesse em mais de uma lista de rotação, a atribuição posterior sobrescreveria a anterior. A igualdade entre os conjuntos de chaves e `darts` poderia continuar verdadeira e ocultar a duplicação.
2. **Planaridade não certificada:** a presença de uma face de duas arestas não prova que o mapa inteiro fornecido é planar. Uma rotação combinatória pode descrever uma imersão em superfície de gênero positivo e ainda conter a face local procurada.
3. **Verificação global insuficiente em mapas desconexos:** mesmo a identidade global `V−E+F=2` pode mascarar um componente não planar compensado por outro componente. A checagem precisa ser feita componente por componente.

## Correções

O verificador agora:

- registra a origem de cada dart e rejeita qualquer dart listado mais de uma vez nas rotações;
- exige cobertura exata dos darts do emparelhamento pelas rotações;
- calcula as faces pela permutação induzida pela rotação e pelo emparelhamento;
- encontra as componentes conexas do mapa;
- verifica, para cada componente, `V−E+F=2`, condição de uma imersão celular na esfera;
- mantém a condição anterior de que a face de comprimento dois seja especificamente delimitada pelos crossings candidatos A/B.

A condição de Euler é usada aqui como verificação do mapa de rotação fornecido. Não substitui a inspeção da fidelidade da transcrição em relação ao desenho do artigo.

## Regressões adicionadas

Foram acrescentados dois testes:

- `test_rejects_duplicate_dart_in_rotation`: repete um dart em uma segunda lista de rotação e exige rejeição;
- `test_rejects_nonplanar_disconnected_component`: acrescenta ao certificado válido um componente K₃,₃ com rotação de gênero um. O componente K₃,₃ tem `V=6`, `E=9`, `F=3`, logo `V−E+F=0`, e deve ser rejeitado mesmo estando desconectado do bigon A/B válido.

O conjunto contém agora nove testes, incluindo os seis casos originais e a regressão do bigon alheio C/D introduzida na rodada anterior.

## Execução local

Foi executado `python -m unittest discover -s scripts/tests -v` sobre uma cópia local do conteúdo atual do verificador e dos testes recuperados do branch `main`:

- **9 testes executados; 9 aprovados.**
- Tempo observado: 0,005 s.

Isso é uma execução local reproduzida nesta auditoria, não uma execução GitHub Actions. Nenhum status de CI foi inferido.

## Limites científicos

O verificador continua sendo um verificador de certificados fornecidos. Ele não lê figuras, não infere crossings, não decide quais arcos correspondem aos fios do artigo e não prova isotopia relativa à fronteira. Em particular, não foi produzida nesta etapa uma transcrição dos crossings de G1 para `L=3`.

**Decisão:** a ferramenta está mais robusta contra certificados combinatórios malformados e mapas não planares. G1 e G4 permanecem pendentes de certificação geométrica independente; nenhuma conclusão de refutação ou validação da Proposition 5.12 decorre desta melhoria.

## Próxima etapa

Usar uma figura-fonte em resolução suficiente para transcrever o caso `L=3` sem interpolar dados ausentes: identificar os quatro portos, cada crossing, a ordem cíclica dos semiarcos, os strands, o overstrand e os sinais. Só então submeter cada bigon candidato ao verificador, mantendo uma trilha explícita figura → transcrição → certificado → sequência RII/R1 → comparação de portos.
