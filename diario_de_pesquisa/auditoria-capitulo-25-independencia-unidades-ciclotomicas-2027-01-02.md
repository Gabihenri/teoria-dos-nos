# Auditoria e conversão do Capítulo 25 — independência multiplicativa

**Data:** 02/01/2027  
**Fonte real localizada:** `docs/pesquisa/25-independencia-unidades-ciclotomicas.md`  
**Localização:** entrada 25 em `docs/pesquisa/index.md`; listagem Git recursiva de `docs/pesquisa/` confirma o arquivo. O `indice-mestre.md` da raiz contém o estado global do livro, mas não substitui o índice específico da coleção de pesquisa.  
**Verificador:** `simulacoes/certificado_independencia_unidades.py`  
**Decisão:** conversão LaTeX de trabalho integrada; conteúdo matemático preservado com ressalvas.

## 1. Resultado matemático auditado

A fonte define (\alpha=\zeta_7+\zeta_7^{-1}), (\beta=\zeta_7^2+\zeta_7^{-2}), com (\beta) conjugada de (\alpha). As três imagens absolutas de (\alpha) são isoladas por intervalos racionais:
[
1.2469<a_1<1.2470,quad
0.4450<a_2<0.4451,quad
1.8019<a_3<1.8020.
]
A fonte atribui (a_1) a (f(x)=x^3+x^2-2x-1) e (a_2,a_3) a (g(x)=-x^3+x^2+2x-1), com verificações racionais de sinais nos extremos.

A matriz logarítmica é
[
M=\begin{pmatrix}\log a_1&\log a_2\\\log a_2&\log a_3\end{pmatrix},
qquad D=\log(a_1)\log(a_3)-(\log(a_2))^2.
]
O script usa séries de (\operatorname{artanh}), resto explícito e aritmética `Fraction` para produzir um intervalo racional de (D), exigindo extremo superior negativo. Isso certifica (D<0), logo independência multiplicativa.

## 2. Consequência e limite

Como o posto de unidades de (K^+) é dois, duas unidades multiplicativamente independentes geram subgrupo de índice finito. A fonte não prova índice um. A conversão mantém explícito que não se demonstrou uma base fundamental e que a comparação integral com (Wh(C_7)), assim como as coordenadas de uma torção celular específica, permanece pendente.

## 3. Verificador

O script existente foi inspecionado. Usa intervalos racionais e série com resto majorado, sem depender de arredondamento de ponto flutuante para o sinal de (D). Não foi alterado o conteúdo do script. A homologação computacional permanece condicionada à CI correspondente; esta auditoria não a substitui.

## 4. Referências

Washington, Neukirch, Cohen e Bass, citados na fonte, são referenciados na conversão. Cohen apoia o contexto de aritmética computacional; Bass, a relação entre unidades e grupos de Whitehead. A conferência final de BibTeX/citações depende do novo artefato LaTeX.

## 5. Estado editorial

- **EXATO/CERTIFICADO NA FONTE:** isolação racional das imagens, limite racional para (D), (D<0).
- **DEMONSTRADO:** independência multiplicativa de (\alpha,\beta).
- **CONSEQUÊNCIA CLÁSSICA:** subgrupo gerado tem índice finito.
- **NÃO DEMONSTRADO:** índice um/base fundamental.
- **EM ABERTO:** comparação integral com (Wh(C_7)) e torção de uma equivalência celular específica.

**Ressalvas globais:** AH.854 permanece não homologada; a colagem original C15 e (Wh(C_{15})) permanecem em aberto; o livro não está submetido.
