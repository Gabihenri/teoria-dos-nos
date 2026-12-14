# Reach de arcos: fórmula com extremidades e comparação com \(\sigma\) — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Projeto:** Teoria dos Nós  
**Estado:** auditoria da fórmula de reach para arcos concluída nesta etapa.

## Resultado

A fonte primária Cantarella–Fu–Kusner–Sullivan, *Ropelength criticality*, Geometry & Topology 18 (2014), Seção 2, contempla explicitamente curvas compactas \(C^1\) com fronteira, cujas componentes são arcos ou círculos.

A definição de cone tangente distingue pontos interiores (reta tangente) e extremos (semirreta tangente para dentro). O cone normal é o plano normal no interior e um semiespaço fechado nos extremos.

O Corolário 2.5 fornece
\[
\operatorname{reach}(L)=\inf_{x\ne y}r^*(x,y),
\]
em que \(r^*\) incorpora uma correção especial de extremidade. O Lema 2.6 recupera o raio de curvatura como limite de \(r(x,y)\) quando \(y\to x\), em pontos com segunda derivada.

## Comparação com a estimativa do projeto

A separação \(\sigma(\ell_0)\) minimiza a distância sobre pares determinados pela diferença dos parâmetros. O reach minimiza raios de círculos tangentes sob uma condição de cone normal. Um minimizador de \(\sigma\) pode ocorrer na fronteira da restrição paramétrica e não ser um par crítico da distância.

Por isso, não há justificativa para afirmar \(\sigma=2\,\mathrm{reach}\), nem para substituir automaticamente \(\sigma/4\) por uma constante multiplicada pelo reach.

## Próxima questão

Investigar se uma perturbação normal pequena, construída dentro da vizinhança tubular de raio menor que reach, produz isotopia relativa para arcos com extremos e colares controlados. É necessário distinguir proximidade em Hausdorff, proximidade \(C^1\) parametrizada e deslocamento normal; essas hipóteses não são intercambiáveis.
