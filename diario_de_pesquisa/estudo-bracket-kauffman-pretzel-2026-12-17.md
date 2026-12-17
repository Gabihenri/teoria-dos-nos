# Diário — cálculo exato do bracket de Kauffman de P(-3,5,7)

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Fonte
Díaz e Manchón, “Pretzel knots up to nine crossings”, arXiv:2011.09943 (2020), Seção 2, Teorema 1, fornece fórmula fechada do bracket de Kauffman de qualquer diagrama pretzel.

## Resultado independente
A fórmula foi implementada com aritmética exata de Laurent (expoente inteiro → coeficiente inteiro), sem SymPy nem bibliotecas externas. Para (P(-3,5,7)):
[
langle P(-3,5,7)angle
=A^{23}-A^{11}-A^7-A^{-1}+A^{-5}+A^{-13}+A^{-17}+A^{-25}.
]
A amplitude dos expoentes em A é 48; como (A=t^{-1/4}), a amplitude em t do Jones é 12. O fator de normalização pelo writhe só desloca os expoentes e não altera a amplitude.

## Estatuto
- **Cálculo exato:** bracket completo.
- **Dedução:** span do Jones = 12; portanto Jones não é constante 1.
- **Pendente:** obter writhe para uma orientação explicitamente desenhada e registrar o Jones normalizado completo. Não confundir bracket com Jones.

## Arquivos
- `fundamentals/kauffman-bracket-pretzel-minus3-5-7.md`
- `scripts/verify_pretzel_kauffman_bracket.py`
- `scripts/tests/test_pretzel_kauffman_bracket.py`
- `.github/workflows/verify-pretzel-kauffman-bracket.yml`


## Conclusão da normalização do Jones

Landvoy, Seção 3, Figura 7 e Lema 3.1, fornece a orientação e o writhe. Para as três entradas ímpares ((-3,5,7)), a orientação admissível ((+1,-1,-1)) dá
[
w= (+1)(-1)(-3)-(-1)(-1)(5)+(+1)(-1)(7)=-9.
]
A normalização ((-A)^{-3w}langle Dangle), com (A=t^{-1/4}), foi aplicada após dividir o bracket pela contribuição (delta=-A^{-2}-A^2) do unknot. Isso produz o Jones de nó normalizado (V_1(\bigcirc)=1):
[
V_1(t)=t^{-1}-t^{-2}+2t^{-3}-t^{-4}+t^{-5}-t^{-7}
+t^{-8}-2t^{-9}+t^{-10}-t^{-11}+t^{-12}.
]
Span de (V_1): 11. Na convenção de link usada por Díaz–Manchón, (V=-(t^{-1/2}+t^{1/2})V_1), com span 12. Esta distinção de normalização resolve a aparente diferença entre os spans.

**Estado:** cálculo exato do Jones completo concluído; verificação CI desta extensão em andamento.

## Homologação da normalização

- Workflow: `Verify normalized Jones polynomial P(-3,5,7)`
- Run: `50133775284` — **success**.
- Etapas de cálculo e testes unitários concluídas com sucesso.
- A CI verifica o bracket, a divisão exata por (delta), o writhe (w=-9), o polinômio (V_1(t)) e seu span 11.
