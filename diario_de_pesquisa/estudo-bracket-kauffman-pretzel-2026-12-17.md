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
