# AH.7.662 — padrão combinatório local para Reidemeister I

**Data:** 18/12/2026  
**Branch:** \`main\`

## 1. Questão

A AH.7.661 verificou a compatibilidade estrutural da interface de um patch, mas não reconhecia a configuração local de um movimento. Nesta etapa isolamos o caso mais simples: a forma combinatória de uma torção R1.

## 2. Padrão local

Considere um crossing com quatro germes em ordem cíclica
\[
(a,b,c,d).
\]
O patch R1 tem:
- um arco de retorno (o pequeno laço projetado) ligando dois germes adjacentes, por exemplo \(a\) e \(b\);
- os outros dois germes \(c,d\) conectados aos attachments exteriores de entrada e saída;
- um par over/under formado por germes opostos no crossing;
- sinal de crossing \(+1\) ou \(-1\).

A adjacência de \(a,b\) é essencial: o laço de R1 retorna ao crossing por setores adjacentes. Os germes restantes devem ser exatamente os dois ligados ao exterior. O par over deve ser oposto na rotação local, como exige um crossing transversal ordinário.

O patch sem crossing é o arco simples entre os mesmos dois attachments. O padrão com um crossing é a configuração diagramática que se pretende comparar com esse arco por uma remoção R1.

## 3. Implementação

Criados:
- \`scripts/verify_reidemeister_r1.py\`
- \`scripts/tests/test_reidemeister_r1.py\`

Estruturas:
- \`R1CurlPatch\`
- \`r1_curl_patch_errors\`

O verificador checa:
1. quatro halfedges distintos;
2. par over composto por halfedges opostos;
3. par de retorno composto por halfedges adjacentes;
4. attachments de entrada e saída distintos e nomeados;
5. correspondência exata entre os dois halfedges exteriores e os dois que não pertencem ao laço;
6. sinal de crossing válido.

## 4. Testes

A suíte verifica:
- aceitação do padrão adjacente/oposto;
- rejeição de par de retorno oposto;
- rejeição de par over não oposto;
- rejeição de sinal inválido;
- rejeição de halfedge exterior que não corresponde aos dois germes restantes.

O workflow de CI foi atualizado para executar essa suíte junto aos testes de transcrição, filtro global e interface de patches.

## 5. Limite: ainda não é certificado geométrico

O padrão acima é uma condição combinatória local necessária para um curl R1. Ele não contém coordenadas, uma incorporação planar, uma face que represente o disco local, nem uma verificação de ausência de interseções adicionais.

Também não constrói uma isotopia ambiente explícita entre o arco simples e o curl. Assim, o resultado **não demonstra por si só** que a configuração é realizável no disco nem que a remoção é uma transformação geométrica válida.

A próxima camada deve fornecer uma realização planar concreta e um algoritmo que verifique todas as interseções entre segmentos, a ordem dos attachments na fronteira do disco e a localização do crossing. Só depois será possível elevar o padrão combinatório a certificado geométrico.

## 6. Conclusão

A AH.7.662 transforma o filtro abstrato de R1 em um reconhecedor do padrão combinatório local de curl, com correspondência explícita dos attachments. O resultado é mais forte que a mera contagem global de crossings, mas permanece abaixo de uma prova geométrica ou de isotopia.

G2 continua sem homologação geométrica independente.
