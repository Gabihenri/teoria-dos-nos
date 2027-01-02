# Auditoria do Capítulo 24 — subcampo ciclotômico real de Q(zeta_7)

**Data:** 02/01/2027  
**Fonte real:** `docs/pesquisa/24-unidades-ciclotomicas-reais.md`  
**Verificador:** `simulacoes/unidades_ciclotomicas_reais.py`  
**Decisão:** CORRIGIR antes de liberação integral; conversão LaTeX de trabalho integrada.

## 1. Corpo e grau

Para (K=\mathbb Q(\zeta_7)), ( [K:\mathbb Q]=\varphi(7)=6). A conjugação complexa tem ordem dois e o subcampo fixo (K^+=\mathbb Q(\zeta_7+\zeta_7^{-1})) tem grau 3. É totalmente real e cíclico sobre (mathbb Q). Dirichlet dá posto (r_1+r_2-1=3-1=2).

## 2. Polinômio mínimo e discriminante

A recorrência (S_0=2,S_1=x,S_{n+1}=xS_n-S_{n-1}) produz (S_n(\alpha)=\zeta_7^n+\zeta_7^{-n}). A fatoração
[
S_7(x)-2=(x-2)(x^3+x^2-2x-1)^2
]
foi verificada simbolicamente pelo script, com coeficientes inteiros. Como (\alpha\ne2), o polinômio mínimo é (f=x^3+x^2-2x-1).

O discriminante do polinômio é exatamente (49). Para condutor primo 7, o discriminante do subcampo real também é (7^{(7-3)/2}=49), pela fórmula padrão para o subcampo real de um corpo ciclotômico de condutor primo. Assim o índice de (\mathbb Z[\alpha]) em (\mathcal O_{K^+}) é um, e (\mathcal O_{K^+}=\mathbb Z[\alpha]). O manuscrito LaTeX explicita a distinção entre discriminante polinomial e discriminante do corpo, em vez de inferir a igualdade sem justificativa.

## 3. Unidades

O termo constante (-1) do polinômio mônico cúbico dá (N(\alpha)=1). Como (\beta=\zeta_7^2+\zeta_7^{-2}=\alpha^2-2) é conjugada de (\alpha), também tem norma um. Ambas são unidades ciclotômicas explícitas.

A identidade aditiva/polinomial (\beta=\alpha^2-2) não é uma relação multiplicativa entre unidades e não demonstra dependência ou independência multiplicativa.

## 4. Mapa logarítmico e regulador

O posto de unidades é dois. As três coordenadas logarítmicas somam zero por norma unitária. O determinante numérico obtido para (\alpha,\beta), sob a convenção de omitir a terceira coordenada, tem módulo aproximadamente (0.525454682123). O cálculo é de ponto flutuante. Não é certificado por intervalos e não prova índice um.

A classificação correta é: covolume candidato do subgrupo gerado, condicionado à independência linear dos vetores; regulador total somente se o par for provado uma base fundamental. A fonte não faz essa afirmação e a conversão mantém a ressalva.

## 5. Unidades ciclotômicas versus base fundamental

O teorema de Dirichlet determina o posto, não uma base explícita. Mesmo que duas unidades tenham imagens logarítmicas não colineares, ainda é necessário calcular o índice do subgrupo na rede completa. O capítulo não afirma que (\alpha,\beta) formam base fundamental e não identifica automaticamente a rede de unidades reais com (\operatorname{Wh}(C_7)).

## 6. Referências

Foram incorporadas entradas BibTeX para Washington, Cohen, Neukirch e Bass, correspondentes às obras citadas na fonte. A bibliografia deve receber conferência editorial final de edição, paginação e correspondência entre afirmações e teoremas específicos. A referência de Bass é relevante à conexão entre teorema das unidades e grupos de Whitehead; não substitui uma prova explícita de índice neste caso.

## 7. Verificador

O script confirma exatamente a recorrência/fatoração polinomial e a identidade (\beta=\alpha^2-2). A avaliação dos embeddings e o determinante logarítmico são numéricos. Portanto, a verificação computacional não certifica independência multiplicativa nem base fundamental.

## 8. Estado editorial

- **EXATO:** grau 3, fatoração da recorrência, polinômio mínimo, discriminante polinomial 49, normas unitárias.
- **CLÁSSICO CITADO:** discriminante do corpo (d_{K^+}=49) e (\mathcal O_{K^+}=\mathbb Z[\alpha]).
- **NUMÉRICO:** determinante logarítmico aproximado.
- **EM ABERTO:** prova independente de (\alpha,\beta), índice da rede, base fundamental e comparação integral com (\operatorname{Wh}(C_7)).

**Ressalvas globais:** AH.854 permanece não homologada; a colagem original C15 e (\operatorname{Wh}(C_{15})) permanecem em aberto; o livro não está submetido.
