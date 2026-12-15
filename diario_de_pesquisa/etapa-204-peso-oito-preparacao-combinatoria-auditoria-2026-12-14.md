# Etapa 204 — Peso oito: preparação combinatória e auditoria de execução — 14/12/2026

## 1. Objetivo

Iniciar a camada (G_8/G_9) dos anéis borromeanos. Antes de tentar determinar o posto, corrigimos e registramos a errata de execução encontrada no script da Etapa 203. Não reutilizamos como fatos reproduzidos os postos e fatores de Smith daquela etapa: a correção sintática da expansão inversa, isoladamente, não reexecuta nem certifica toda a cadeia de cálculos.

## 2. Dimensão da componente de Lie livre

Pelo teorema de Witt, para três geradores:
[
dim L_n(3)=rac1nsum_{dmid n}mu(d)3^{n/d}.
]
Para (n=8), os divisores relevantes são (1,2,4,8), com (mu(1)=1), (mu(2)=-1), (mu(4)=mu(8)=0). Portanto:
[
dim L_8(3)=rac{3^8-3^4}{8}
=rac{6561-81}{8}
=oxed{810}.
]
A componente associativa homogênea de grau oito tem dimensão (3^8=6561).

## 3. Multiplicadores bilaterais necessários

Os relatores exatos (R_i) da apresentação Wirtinger reduzida começam no grau três em sua expansão de Magnus (f_i=E(R_i)-1). Para obter a componente de grau oito do ideal bilateral inicial, só podem contribuir multiplicadores (u f_i v) com:
[
|u|+|v|leq8-3=5.
]
Para cada relator, o número de pares de palavras (u,v) com comprimento total (d) é ((d+1)3^d). Assim:
[
sum_{d=0}^{5}(d+1)3^d
=1+6+27+108+405+1458
=oxed{2005}.
]
Para os três relatores, a enumeração completa exige:
[
oxed{3cdot2005=6015}
]
colunas.

Multiplicadores com comprimento total superior a cinco não podem contribuir em grau oito, pois cada (f_i) tem ordem inicial três.

## 4. Dimensões do espaço de restrições

As palavras de graus zero a sete totalizam:
[
sum_{d=0}^{7}3^d
=1+3+9+27+81+243+729+2187
=oxed{3280}.
]
Essas são as coordenadas das restrições de graus inferiores. A componente homogênea de grau oito possui 6561 coordenadas.

A matriz truncada completa terá, portanto, no máximo 6015 colunas, 3280 linhas inferiores e 9841 linhas quando empilhada com o bloco de grau oito. O cálculo deve ser esparso e exato; uma matriz densa racional nesta dimensão não é uma escolha segura.

## 5. Auditoria da correção da Etapa 203

A função que representa (E(m_i^{-1})) foi corrigida no commit `cd1fb0688231bfb33485ed2b3faf6e74e1902a02). A série geométrica:
[
1-X_i+X_i^2-cdots+(-1)^7X_i^7
]
foi testada, para cada um dos três geradores, multiplicando-a por (1+X_i) e truncando no grau sete. O produto reduz-se à unidade.

Isso verifica a correção local da expansão inversa. Não certifica a execução completa do script de peso sete, nem confirma independentemente os postos 280, 1054, 936 ou a forma de Smith anteriormente relatados. A Etapa 203 permanece com essa ressalva explícita.

## 6. Estado desta etapa

**Resultado demonstrado nesta preparação:** os parâmetros combinatórios necessários para o completamento em peso oito são:
- (dim L_8(3)=810);
- 6015 multiplicadores bilaterais;
- 3280 coordenadas de graus inferiores;
- 6561 coordenadas homogêneas de grau oito.

**Ainda não calculado:** posto das restrições inferiores, dimensão do ideal associativo inicial em grau oito, dimensão da interseção com (L_8(3)), levantamentos no fecho normal, forma de Smith e estrutura integral de (G_8/G_9).

Não se afirma nesta etapa qualquer valor para o posto de (G_8/G_9), nem ausência de torção.

## 7. Próxima tarefa

Etapa 205 — implementar e executar o completamento esparso exato de peso oito, validando primeiro as expansões dos relatores e a enumeração dos 6015 multiplicadores. Só depois calcular a interseção racional com a álgebra de Lie. A classificação integral dependerá de levantamentos explícitos e de um certificado de rede primitiva; não será inferida a partir do posto racional.
