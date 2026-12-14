# Raio geométrico explícito de estabilidade — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Projeto:** Teoria dos Nós  
**Estado:** cota suficiente demonstrada para preservar embeddings; extensão ambiente relativa ainda sob auditoria.

## Avanço

Foi obtida uma estimativa explícita para a estabilidade de um arco parametrizado pelo comprimento de arco, com curvatura limitada por \(\kappa\).

Definiu-se
\[
\ell_0=\min\{L,\pi/(6\kappa)\}
\]
para \(\kappa>0\), e \(\ell_0=L\) quando \(\kappa=0\). Para pares de parâmetros afastados, definiu-se
\[
\sigma(\ell_0)=
\min_{|s-u|\geq\ell_0}\|a(s)-a(u)\|>0,
\]
com convenção \(\sigma=+\infty\) se não houver pares no conjunto.

A cota suficiente encontrada foi
\[
\varepsilon_*=\min\{1/4,\sigma(\ell_0)/4\}.
\]

Sob perturbação \(C^1\) menor que essa cota, respeitando colares e interioridade, a interpolação linear é uma família de embeddings próprios.

## Estrutura da prova

- Trechos curtos: a curvatura limitada controla a rotação da tangente; a projeção das tangentes interpoladas sobre a tangente inicial permanece positiva.
- Trechos afastados: a separação mínima \(\sigma\) impede que a perturbação aproxime os pontos até identificá-los.
- Regularidade: a derivada da interpolação permanece não nula.
- Fronteira: colares fixos e interioridade preservada mantêm a família na classe de arcos próprios.

## Ressalva importante

A conclusão demonstrada diretamente é isotopia de embeddings de arcos. A passagem para isotopia ambiente que fixa toda a fronteira requer uma versão relativa do teorema de extensão de isotopia para subvariedades próprias/neat. A referência geral de Hirsch foi localizada, mas a hipótese específica de fronteira/colar ainda precisa ser verificada diretamente. Não declarar a conclusão ambiente como fechada antes dessa auditoria.

## Próximo passo

Auditar a extensão relativa; em paralelo, comparar a separação \(\sigma\) com alcance tubular (*reach*) e espessura (*thickness*), e formular a versão PL.
