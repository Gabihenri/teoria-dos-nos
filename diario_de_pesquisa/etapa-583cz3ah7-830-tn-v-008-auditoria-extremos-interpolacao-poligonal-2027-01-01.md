# AH.7.830 — auditoria formal dos extremos e da interpolação poligonal do TN-V-008

**Data:** 01/01/2027  
**Escopo:** Teoria dos Nós; Volume I, Capítulos 33–34.  
**Estado:** auditoria exata concluída quanto aos dados de fronteira e cruzamentos; interpolação PL relativa aos extremos ainda não construída nem homologada.

## 1. Objeto

Auditar se os dois painéis poligonais Before/After do SVG TN-V-008 admitem uma interpolação poligonal relativa aos extremos que possa ser usada para identificar a figura com a realização normal-form do movimento Reidemeister III do Capítulo 33.

A auditoria separa quatro obrigações: (i) correspondência dos extremos; (ii) parametrização comum; (iii) controle de cruzamentos durante a interpolação; (iv) extensão ambiente, eventualmente relativa à fronteira.

## 2. Dados exatos

Os caminhos foram lidos diretamente dos seis elementos SVG identificados por `riii-before/after-A/B/C`. Para comparar os painéis, o After foi transladado 800 unidades para a esquerda. A translação é apenas uma normalização de coordenadas entre painéis, não uma isotopia relativa aos extremos.

Os pares de extremos correspondentes, nessa normalização, são:

| Fio | Before inicial → final | After inicial → final |
|---|---|---|
| A | (120,250) → (600,275) | (120,370) → (600,370) |
| B | (120,190) → (560,430) | (120,190) → (600,470) |
| C | (120,430) → (600,165) | (120,430) → (600,155) |

Os extremos não coincidem ponto a ponto. Foi montado o sistema racional para uma única transformação afim (T(x,y)=(ax+by+c,dx+ey+f)) que enviasse simultaneamente os seis extremos Before aos seis extremos After. A matriz dos coeficientes tem posto 6 e a matriz aumentada tem posto 7. Logo, **não existe uma transformação afim global que alinhe os seis pares de extremos**.

Isso não exclui uma aplicação PL da fronteira: a ordem dos extremos é preservada nos dois lados. Na borda esquerda, a ordem vertical é B–A–C em ambos os painéis; na direita, C–A–B em ambos. Portanto, a condição combinatória necessária para uma correspondência monótona dos extremos na fronteira passa nesta auditoria. Uma extensão PL ao disco, contudo, ainda precisa ser construída explicitamente.

## 3. Cruzamentos e ordem

Reconstruindo os centros das poligonais e unindo somente os pequenos intervalos brancos que representam lacunas de sobre/baixo, as interseções racionais são:

| Painel | Par | Cruzamento |
|---|---|---|
| Before | A–B | (230,250) |
| Before | A–C | (450,250) |
| Before | B–C | (22800/67,20760/67) |
| After | A–B | (1250,370) |
| After | A–C | (1030,370) |
| After | B–C | (76360/67,20780/67) |

Cada par tem exatamente um cruzamento geométrico distinto em cada painel. As ordens dos eventos ao longo dos fios são invertidas entre Before e After, e a relação de sobrepassagem permanece A acima de B acima de C. O verificador usa aritmética racional exata; não usa tolerâncias de ponto flutuante.

## 4. O que a auditoria demonstra — e o que não demonstra

**Demonstrado nesta etapa:**
- leitura dos extremos e dos vértices dos seis caminhos publicados;
- ordem dos extremos preservada em cada lado da fronteira;
- inexistência de uma única transformação afim que alinhe todos os extremos;
- cruzamentos pairwise únicos e exatos no modelo poligonal reconstruído;
- compatibilidade combinatória dos dados Before/After com o padrão de Reidemeister III.

**Ainda não demonstrado:**
- uma parametrização comum, explícita e compatível com as subdivisões dos três fios;
- uma extensão PL da correspondência de extremos à região do diagrama;
- uma homotopia/interpolação poligonal com extremos fixos que exclua todos os cruzamentos extras em todo parâmetro intermediário;
- a extensão dessa interpolação a uma isotopia ambiente relativa à fronteira.

A diferença no número de vértices do fio A (três no Before, dois no After) também impede uma interpolação vértice a vértice sem uma subdivisão comum previamente especificada. Nos fios B e C, a igualdade do número de vértices, por si só, não fornece uma correspondência geométrica certificada.

## 5. Conclusão epistemológica

AH.7.830 é uma auditoria formal dos dados de extremos e cruzamentos, não uma prova de isotopia entre os painéis. A condição de ordem dos extremos é compatível com uma identificação PL de fronteira, mas a ausência de alinhamento afim global e a falta de uma extensão PL explícita impedem declarar construída a interpolação relativa aos extremos.

O modelo normal-form e a isotopia ambiente do Capítulo 33 permanecem válidos em seu próprio escopo. A identificação desse modelo com os caminhos específicos do TN-V-008 continua em aberto. Nenhuma conclusão é transferida para os movimentos I/II, para a colagem C15 ou para (Wh(C15)).

## 6. Verificação reproduzível

Verificador: `verificadores/tn_v_008_endpoint_interpolation_audit.py`. Ele lê o SVG, calcula as seis interseções com frações exatas, confere as ordens dos extremos e calcula os postos do sistema de alinhamento afim.

A CI dedicada 53189842166 concluiu com sucesso, homologando computacionalmente os certificados aritméticos e a integridade dos dados. Essa aprovação não homologa uma interpolação PL: a construção matemática relativa aos extremos ainda está ausente.
