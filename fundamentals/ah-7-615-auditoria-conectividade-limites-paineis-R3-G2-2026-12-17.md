# AH.7.615 — auditoria de conectividade e limites da leitura dos painéis R3

**Data:** 17/12/2026  
**Fonte primária:** Carmi–Cohen, arXiv:2606.22410v1, imagens oficiais `exceptional_1.png`, `exceptional_2.png`, `exceptional_3.png`.

## 1. Reinspeção direta das imagens

Os três arquivos foram abertos diretamente na origem oficial nesta etapa. A leitura confirma que:
- `exceptional_1.png` e `exceptional_2.png` são dois desenhos esquemáticos do entorno do movimento R3;
- `exceptional_3.png` mostra a configuração simplificada após o R1;
- os rótulos 1–4 aparecem nos dois primeiros desenhos;
- uma strand aproximadamente vertical e outras curvas orientadas compõem os traços locais.

Os desenhos são esboços manuscritos, não diagramas vetoriais com convenção explícita de cruzamento (interrupção do traço, ponte, over/under codificado ou tabela de incidência). Por isso, não é legítimo converter automaticamente toda interseção aparente de tinta em crossing topológico.

## 2. Reconstrução de conectividade: o que é legível

A orientação indicada pelas setas permite acompanhar alguns trechos de curvas, mas não determina sozinha:
- se duas linhas que se encontram visualmente se cruzam transversalmente ou apenas se tocam no esboço;
- qual linha passa por cima;
- se um traço interrompido é uma terminação, ocultação gráfica ou continuação fora do recorte;
- qual é a fronteira exata da região onde a isotopia deve ser suportada.

A strand vertical parece continuar de um extremo da imagem ao outro, mas dentro do destaque verde ela aparece em segmentos separados por espaços e cruzamentos aparentes. A associação desses segmentos à mesma componente é plausível pelo alinhamento e pelas setas, porém não basta para fixar a incidência nos crossings.

Os quatro números 1–4 identificam ramos desenhados, não os seis portos formais do disco. Atribuir os extremos verticais como portos adicionais é uma hipótese razoável, não uma transcrição definida pela figura.

## 3. Grafo candidato e impossibilidade de certificação

Uma abstração prudente é manter seis ramos candidatos:
[
B_1,B_2,B_3,B_4,V^+,V^-.
]
Os rótulos (B_i) são observáveis; (V^+,V^-) denotam apenas os trechos vertical superior e inferior. Não os identificamos ainda como seis portos de um único disco, nem declaramos arestas entre vértices de crossing.

A tabela de incidência necessária para o verificador R3 permanece indeterminada:

| Dado combinatório | Estado |
|---|---|
| Três strands A, B, C identificadas de ponta a ponta | unknown |
| Um crossing para cada par AB, AC, BC | unknown |
| Incidência de cada ramo nos três crossings | unknown |
| Ordem over/under em cada crossing | unknown |
| Ordem cíclica dos seis portos | unknown |
| Bijeção de portos antes/depois | unknown |
| Sinais orientados dos crossings | unknown |
| Ausência de crossings adicionais no disco | unknown |

Não há base para gerar um JSON de certificado nem para executar os verificadores com dados inventados.

## 4. Correção de cautela sobre AH.7.614

As coordenadas normalizadas registradas em AH.7.614 devem ser tratadas estritamente como estimativas visuais preliminares, não reproduzíveis como medições calibradas. A fonte consultada não forneceu, nesta auditoria, um arquivo de metadados com dimensões nativas ou uma especificação de escala. Além disso, o contorno verde é irregular/ilustrativo e não é uma fronteira topológica definida.

Portanto:
- não usar aquelas coordenadas como input de verificador;
- não inferir ordem cíclica por ordenação angular desses pontos;
- não usar proximidade de coordenadas para estabelecer identidade de strands;
- qualquer refinamento exige baixar e arquivar os bytes originais, calcular hash, registrar dimensões com ferramenta de imagem e documentar o método de anotação.

Esta ressalva não apaga AH.7.614; limita corretamente o seu estatuto probatório.

## 5. Conclusão

A leitura dos painéis confirma a intenção diagramática de uma operação local R3 seguida de R1, conforme a descrição textual dos autores. A imagem permite identificar ramos e orientações gerais, mas não contém informação visual inequívoca suficiente para recuperar de modo independente o grafo de crossings completo, o over/under e a estrutura de fronteira.

**Veredito:** G2 continua não homologada e não refutada. A lacuna central não é falta de mais coordenadas aproximadas; é falta de uma codificação inequívoca da incidência e da informação de cruzamento.

## 6. Próximo passo recomendado

Procurar os arquivos-fonte vetoriais/TeX ou material suplementar que possa conter uma representação mais precisa dos desenhos. Se isso não estiver disponível, solicitar esclarecimento aos autores sobre a convenção de over/under e a delimitação dos discos locais. Em paralelo, manter os verificadores prontos, mas sem instanciar um certificado de G2 até que a transcrição seja independente e verificável.
