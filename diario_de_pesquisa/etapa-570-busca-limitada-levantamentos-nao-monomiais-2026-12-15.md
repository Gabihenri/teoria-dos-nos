# Etapa 570 — busca limitada de levantamentos não-monomiais conjugados — 15/12/2026

## Objetivo

Testar se alguma das três correções de orientação da Etapa 412 pode ser realizada por um mapa do grupo de Wirtinger que envia cada meridiano a um conjugado de outro meridiano, permitindo conjugadores não triviais.

## Forma testada

Para índices cíclicos módulo 3, consideramos
\[
\phi(m_i)=w_i m_{i+1}^{\varepsilon_i}w_i^{-1},
\]
com sinais \((\varepsilon_1,\varepsilon_2,\varepsilon_3)\) iguais a
\((+1,-1,-1),(-1,+1,-1),(-1,-1,+1)\), precisamente as três correções de orientação da Etapa 412.

Cada \(w_i\) foi escolhido independentemente entre todas as palavras livres reduzidas nos três geradores e seus inversos, de comprimento no máximo 2. Há 37 palavras possíveis por conjugador.

## Método e verificação

Para cada candidato:
1. substituímos as imagens nos três relatores da apresentação de Wirtinger;
2. exigimos que as imagens dos relatores correspondam bijetivamente ao conjunto de relatores, admitindo conjugação cíclica ou inversão;
3. construímos a aplicação inversa correspondente e repetimos o teste;
4. calculamos a ação em abelianização.

O verificador e o certificado usam os dados de entrada das Etapas 329 e 412. A construção da aplicação inversa foi auditada e corrigida antes da execução homologada.

## Resultado

- 37 conjugadores reduzidos possíveis por meridiano;
- 37³ = 50.653 triplas por padrão de sinais;
- 3 padrões de sinais;
- **151.959 mapas candidatos testados**;
- **0** candidatos passaram simultaneamente os testes estritos dos relatores e da aplicação inversa;
- a ação em H1 é independente dos conjugadores e coincide com o ciclo assinado determinado pelos sinais.

CI corrigida aprovada: execução **49631662674**, job verify, conclusão success.

## Interpretação e limites

O resultado exclui somente os mapas da forma indicada, com conjugadores de comprimento até 2 e sob o critério estrito de que cada relator seja enviado individualmente a um conjugado cíclico de um relator ou de seu inverso.

Esse critério é suficiente para certificar candidatos, mas não é necessário para um automorfismo de uma apresentação: em geral, a imagem de um relator pode ser um produto de conjugados dos relatores. Portanto, a busca negativa **não prova** inexistência de automorfismo não-monomial. Também não resolve o transporte simultâneo das longitudes preferidas e dos caminhos periféricos baseados.

## Conclusão

A correção homológica não possui representante dentro da classe finita testada. A questão geral permanece aberta. A próxima investigação deve abandonar o teste excessivamente rígido de conjugação individual dos relatores e procurar certificados explícitos de pertencimento ao fecho normal, por produtos de conjugados (diagramas de van Kampen), mantendo a verificação da aplicação inversa. Em paralelo, deve-se comparar o transporte das palavras meridiana e longitudinal dos três toros periféricos.

## Homologação

- Verificador: scripts/borromean_conjugated_meridian_lift_stage570.py.
- Workflow: .github/workflows/borromean-conjugated-meridian-lift-stage570.yml.
- CI corrigida: run 49631662674, job verify, success.
- Commit da correção do inverso: 2e45e8447c90b72e446d05452f7775cf7e7c8b16.
