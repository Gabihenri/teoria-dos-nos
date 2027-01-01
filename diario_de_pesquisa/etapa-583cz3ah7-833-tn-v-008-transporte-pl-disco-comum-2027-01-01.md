# AH.7.833 — transporte PL exato das seis poligonais ao disco-modelo comum

**Data:** 01/01/2027  
**Escopo:** Teoria dos Nós; continuação da AH.7.832 / TN-V-008.  
**Estado:** transporte PL exato das seis poligonais para um único disco-modelo, com subdivisão em todas as interseções com os raios do leque. A isotopia entre os dois sistemas de fios continua em aberto.

## 1. Objetivo

As cartas da AH.832 identificavam os seis extremos, mas ainda não transportavam os segmentos internos. A AH.833 realiza esse transporte sem substituir a imagem PL por segmentos interpolados aproximados.

## 2. Método exato

Em cada colar, cada segmento de fio é intersectado com todos os raios do leque que partem do centro interior para os vértices da fronteira. Os parâmetros de interseção são calculados em \(\mathbb Q\), incluídos os parâmetros 0 e 1, ordenados e usados para subdividir o segmento.

Cada subsegmento fica contido em um triângulo do leque. Seus extremos são enviados por coordenadas baricêntricas à peça correspondente do disco-modelo de 18 vértices. Como a aplicação é afim em cada triângulo, a imagem de cada subsegmento é exatamente o segmento entre as imagens dos extremos. A concatenação fornece a imagem PL exata de cada fio.

O procedimento é aplicado independentemente aos painéis Before e After, usando o mesmo disco-modelo e os mesmos seis vértices marcados.

## 3. Certificados

O verificador:
- lê as seis poligonais diretamente do SVG;
- calcula todas as interseções segmento-raio com frações exatas;
- subdivide os segmentos em todos os pontos de troca de triângulo;
- calcula imagens baricêntricas exatas;
- confirma que os extremos de cada fio coincidem com os vértices marcados comuns;
- confirma um único cruzamento geométrico para cada par de fios em cada painel do disco-modelo.

A verificação de cruzamentos é feita após o transporte PL efetivo, e não inferida apenas da ordem dos extremos.

## 4. Interpretação

Agora os dois sistemas de fios estão expressos no mesmo disco-modelo, com a mesma fronteira marcada. Isso elimina a necessidade de comparar coordenadas de dois colares distintos e fornece os dados exatos para estudar uma deformação relativa à fronteira.

O resultado não constrói uma isotopia. A igualdade dos dados de fronteira e a preservação dos cruzamentos em cada extremidade temporal não excluem cruzamentos adicionais durante uma interpolação arbitrária. Nenhuma interpolação linear de vértices é assumida.

## 5. Próxima etapa

AH.834: formular a deformação no disco-modelo como problema semialgébrico por intervalos de parâmetros. Determinar se existe uma isotopia PL dos três arcos, relativa aos seis extremos, que mantém exatamente o padrão de cruzamentos e a ordem de alturas. Se o certificado de existência não puder ser obtido, registrar uma obstrução explícita ou restringir a conclusão ao transporte PL dos extremos temporais.
