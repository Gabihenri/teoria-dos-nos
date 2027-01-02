# AH.7.885 — isotopia PL explícita dos seis arcos e auditoria de orientação

**Data:** 02/01/2027  
**Objeto:** TN-V-008, painéis before/after, fios A, B e C.  
**Estado:** **HOMOLOGADA** após auditoria geométrica e CI 53226088409 (success).

## 1. Pergunta e dependências

A etapa constrói isotopias PL explícitas, relativas aos extremos marcados, entre cada arco SVG e o arco PL-alvo da forma normal no disco comum. A etapa não tenta construir um único homeomorfismo planar que transporte simultaneamente os três fios. A ponte ao tangle espacial usa os resultados prévios AH.858 e AH.882: levantamento em alturas constantes disjuntas e isotopias de disco relativas à fronteira.

## 2. Auditoria dos arcos

O verificador verificadores/tn_v_008_explicit_arc_isotopy.py forma a subdivisão comum exata dos parâmetros dos arcos físicos e alvos. A rotina assert_simple_arc foi acrescentada e passou para os seis arcos. Ela exclui:
- arestas nulas;
- auto-interseções não adjacentes;
- toques e overlaps colineares entre arestas não adjacentes;
- retrocesso/overlap entre arestas adjacentes colineares.

A primeira versão do teste classificava todos os pares colineares como suspeitos, mesmo quando separados. A CI 53225981133 revelou esse falso positivo no par de arestas (5,7) do arco A do painel before. O teste foi corrigido para comparar intervalos exatos numa coordenada não constante. A CI de correção 53226088409 passou.

Além da simplicidade individual, o verificador testa todas as interseções entre arco-fonte e arco-alvo. Em cada um dos seis pares, a interseção é exatamente o conjunto dos dois extremos marcados. A união dos dois arcos forma, portanto, uma lente poligonal simples.

## 3. Triangulação e aplicação PL

Cada lente é triangulada exatamente por ear clipping. O total verificado é 69 triângulos. A fronteira de referência é construída por duas cadeias racionais da circunferência unitária, com abscissas estritamente crescentes; a verificação de convexidade estrita exclui degenerações. A triangulação abstrata é reutilizada na lente física e no polígono convexo de referência.

Em cada triângulo, os determinantes físicos e de referência são não nulos. Mais importante para a auditoria suspensa: os sinais são uniformes dentro de cada uma das duas realizações de cada lente. A CI imprimiu:

| Painel/fio | Sinal físico | Sinal de referência | Sinal da aplicação afim |
|---|---:|---:|---|
| before A | +1 | −1 | −1 (reversora) |
| before B | −1 | −1 | +1 (preservadora) |
| before C | +1 | −1 | −1 (reversora) |
| after A | +1 | −1 | −1 (reversora) |
| after B | −1 | −1 | +1 (preservadora) |
| after C | +1 | −1 | −1 (reversora) |

O sinal da aplicação afim é o sinal do quociente dos determinantes (a inversão do quociente não altera seu sinal). Como os sinais físico e de referência são constantes em todos os triângulos de cada lente, a aplicação PL tem orientação global constante: quatro aplicações são reversoras e duas preservadoras. **A reversão não é uma obstrução:** um homeomorfismo de disco pode preservar ou reverter orientação. A condição necessária para a construção é que o sinal seja não nulo e constante em todos os triângulos, o que foi verificado. Assim, a aplicação afim por triângulos é um homeomorfismo PL de disco em cada caso.

## 4. Isotopia explícita e extremos fixos

No disco de referência, a família
\[
\gamma_s(x)=(x,(1-s)u(x)+s\,l(x)),\qquad 0\leq s\leq1,
\]
interpola as cadeias superior e inferior. Ela é um gráfico PL estritamente monótono em x, não degenera e mantém os dois extremos. Com a aplicação PL fixa H, a família H(gamma_s) fornece uma isotopia PL explícita entre o arco-fonte e o arco-alvo, fixando os dois extremos marcados.

A saída da CI confirma os seis pares, a triangulação, a homeomorfia PL e a isotopia relativa aos extremos. Total: 69 triângulos.

## 5. Extensão ao tangle espacial

A isotopia de cada arco é relativa aos extremos. A extensão ambiente não é inferida de uma suposta equivalência planar global. Ela usa a estrutura espacial previamente verificada:
- AH.858 certifica os levantamentos com alturas constantes distintas z(A)=2, z(B)=1, z(C)=0 e a regularidade do levantamento;
- AH.882 certifica a ponte PL no disco comum e explica a extensão das três isotopias de disco, fixas na fronteira, em colares de alturas disjuntos.

Como os suportes estão em faixas de altura disjuntas, as extensões podem ser realizadas independentemente e compostas. O resultado é uma isotopia ambiente do tangle TN-V-008 relativa à fronteira do cilindro e aos seis extremos marcados. Não é um homeomorfismo planar comum para os três fios; a dependência da altura preserva a obstrução planar AH.861.

## 6. CI e classificação epistemológica

- CI 53226088409: **success**.
- Verificador: verificadores/tn_v_008_explicit_arc_isotopy.py.
- Aritmética: racional/exata; sinais de orientação decididos exatamente; triangulação PL combinatória.
- **Demonstrado no escopo TN-V-008:** isotopia PL relativa aos extremos para cada um dos seis arcos; composição com AH.858/AH.882 dá isotopia ambiente do tangle relativa à fronteira.
- **Verificado computacionalmente:** simplicidade, interseções, triangulações, não degeneração e sinais dos mapas em todos os triângulos.
- **Não alegado:** homeomorfismo planar único para os três fios, novidade do teorema de isotopia de arcos, ou resolução de AH.854, C15 ou Wh(C15).

A divergência dos sinais foi auditada e interpretada corretamente como orientação reversora de quatro homeomorfismos PL, não como falha de homeomorfia. Com isso, a condição que havia suspendido a homologação está resolvida. **AH.7.885 fica homologada.**
