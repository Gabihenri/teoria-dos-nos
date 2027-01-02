# Auditoria do Capítulo 21 — equivalência simples e torção de Whitehead

**Data:** 02/01/2027  
**Fonte:** `docs/pesquisa/21-equivalencia-homotopica-simples-whitehead.md`  
**Estado:** matematicamente coerente em seus exemplos; requer precisão bibliográfica e ressalva de orientação.

## 1. Definições

A definição de `Wh(π)=K₁(Z[π])/<±g>` está correta. A torção de uma equivalência homotópica é definida via complexo de cadeias do cilindro de mapeamento levantado ao recobrimento universal. O critério de Whitehead — equivalência simples se e somente se a torção é zero — é o resultado clássico aplicável a complexos CW finitos.

A frase sobre expansões elementares deve explicitar que a célula livre aparece com coeficiente unitário na fronteira, e que a equivalência simples é uma composição finita de expansões/colapsos elementares (ou formulação equivalente por equivalências celulares simples).

## 2. Critérios para espaços lens

Sob a convenção de (L(p,q)) declarada, os critérios apresentados são:
- equivalência homotópica: (qq'\equiv\pm m^2\pmod p), para alguma unidade (m);
- equivalência simples: (q'\equiv\pm q^{\pm1}\pmod p).

A auditoria confirma a aritmética do exemplo (p=7,q=1,q'=2): (1\cdot2\equiv2^2\pmod7), portanto o critério homotópico é satisfeito; (2\notin\{1,6\}), portanto o critério simples falha. Para (q=2,q'=4), (4\equiv2^{-1}\pmod7), logo o critério simples é satisfeito.

**Ressalva:** os critérios devem ser citados com referência que fixe exatamente a convenção de orientação e a noção de equivalência (orientada ou não). A formulação no texto é não orientada; evitar estender automaticamente a equivalência simples à versão orientada sem declarar sinais e graus.

## 3. Código

`simulacoes/equivalencia_lens.py` verifica coprimalidade e as duas congruências para parâmetros finitos. Os asserts são coerentes com os exemplos descritos. O programa não constrói mapas, não calcula a classe em (Wh(C_p)) e não prova os teoremas gerais.

## 4. Correções editoriais

- Consolidar a referência duplicada a Milnor (1966).
- Distinguir o teorema de Whitehead da classificação específica dos espaços lens.
- Qualificar a linha “homeomorfismo implica equivalência simples” com a categoria/triangulação e o teorema de invariância simples pertinente.
- Não afirmar que a torção de Reidemeister escalar, isoladamente, é o mesmo elemento de (Wh(\pi)); a distinção feita na fonte está correta.

## 5. Decisão

A dedução aritmética do exemplo é correta e a distinção entre torção de Whitehead e torção de Reidemeister está bem colocada. Conversão LaTeX de trabalho permitida, mas a referência precisa para os critérios homotópico e simples e as convenções de orientação devem ser fechadas antes da liberação editorial. O cálculo explícito de (\tau(f)) permanece em aberto, conforme declarado.
