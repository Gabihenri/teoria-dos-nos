# Auditoria algébrica do grau residual — família de torções do trevo

**Data:** 17/12/2026  
**Escopo:** reprodução exata da consequência algébrica de uma recorrência residual reportada na auditoria independente de Barnett e comparação com o limiar de Lemma 5.8 de Carmi–Cohen v1.  
**Status:** aritmética/JVP reproduzidos independentemente e CI aprovada; derivação da recorrência a partir do diagrama e identificação geométrica com (Q_\rho) ainda não homologadas por nós.

## 1. Afirmações primárias do manuscrito

Carmi–Cohen definem (B_{\mathrm{host}}) usando a sombra host **pré-plantio**, com o crossing-semente ainda contado. Para uma sombra com (n) crossings e (\ell) componentes,
[
B_{\mathrm{host}}=3n+\ell-1.
]
O overhead alegado é (11), logo
[
\widehat B=B_{\mathrm{host}}+11.
]
O Lema 5.8 afirma, sob (C1)–(C4) uniformemente na família host,
[
G_r(Q_\rho)\quad\text{para todo inteiro }r>\widehat B+2,
]
onde (G_r(Q_\rho)) significa (f_r=0) em **todos** os vértices do cubo residual, não apenas nos dois vértices da face especial (F_Z).

Para um host de trevo mínimo, (n=3,\ell=1), portanto
[
B_{\mathrm{host}}=9,\qquad \widehat B=20,
]
e o Lema 5.8 implicaria (f_r=0) para todo (r\geq23) em cada vértice de (Q_\rho).

Fonte primária: Carmi–Cohen, arXiv:2606.22410v1, §5.1.1, Remark 5.7 e Lemma 5.8, especialmente linhas 1174–1190 e 1528–1532 da versão HTML.

## 2. Recorrência residual reportada

A auditoria de Caleb Barnett apresenta, para uma família marcada de torções anti-paralelas baseada no trevo,
[
V_1=x^2+x^6-x^8,
]
e, para (L\geq3) ímpar,
[
V_L=x^4V_{L-2}+C(x),\qquad
C(x)=x^2-x^4+x^6-x^8.
]

**Separação de evidência:** esta recorrência e a identificação da família com a construção residual são relatadas pela auditoria externa. Nesta etapa, reproduzimos sua consequência algébrica exata, mas ainda não derivamos a recorrência diretamente do diagrama nem reconstruímos independentemente o tangle/PD marcado. Não tratar a recorrência como se já fosse uma derivação geométrica nossa.

## 3. Consequência algébrica exata

Escreva (L=2m+1). Iterando a recorrência,
[
V_L=x^{4m}(x^2+x^6-x^8)
+C(x)\sum_{j=0}^{m-1}x^{4j}.
]
O maior expoente da primeira parcela é (4m+8=2L+6), com coeficiente (-1). A segunda parcela tem grau no máximo (4m+4), estritamente menor. Portanto o termo (-x^{2L+6}) é único no maior expoente.

Na base JVP, (p=x-x^{-1}) e (x^2=px+1). Para (N\geq1), a expansão de (x^N) em (\mathbb Z[p]\{1,x\}) tem coeficiente de (x) monico de grau (N-1). Isso segue por indução de
[
x^N=p x^{N-1}+x^{N-2}.
]
Como todos os demais monômios de (V_L) têm expoente menor, segue que
[
\deg_p V_L=2L+5,\qquad b_{2L+5}(V_L)=-1.
]
Em particular, para (L=23),
[
\deg_p V_{23}=51,\qquad f_{51}(V_{23})=(0,-1)^T\neq0.
]

## 4. Comparação condicional com o Lema 5.8

Se a família acima for de fato o cubo residual (Q_\rho) da máquina plantada no host mínimo de trevo, e se a realização geométrica satisfizer uniformemente (C1)–(C4), então o Lema 5.8 exige (f_{51}=0), pois (51\geq23). A recorrência fornece (f_{51}=(0,-1)^T). Há, portanto, incompatibilidade entre:
1. a recorrência residual e sua identificação com um vértice de (Q_\rho);
2. a aplicação de (C1)–(C4) ao host de trevo;
3. a conclusão universal do Lema 5.8.

A contradição atinge o **pacote intermediário de compressão residual** (Proposition 5.12 + Theorem 5.6 + Lemma 5.8), caso todas as identificações sejam confirmadas. Ela não é um contraexemplo ao teorema de detecção do unknot e não demonstra que o polinômio de Jones falha em detectar o unknot.

O argumento não usa a hipótese adicional de anulação do host exigida pelo Theorem 5.10. A desigualdade (L>\widehat B+2) também não é necessária para esta comparação com o Lema 5.8.

## 5. Verificação computacional independente realizada nesta etapa

Arquivos:
- `scripts/verify_residual_twist_degree_obstruction.py`
- `scripts/tests/test_residual_twist_degree_obstruction.py`
- `.github/workflows/verify-residual-twist-degree-obstruction.yml`

O verificador:
- itera exatamente a recorrência fornecida como hipótese;
- converte cada (x^N) para a base (1,x) sobre (\mathbb Z[p]), usando (x^2=px+1);
- calcula os vetores (f_q=(a_q,b_q));
- calcula o limiar (B_{\mathrm{host}},\widehat B) a partir de (n,\ell);
- marca o conflito como **condicional**, sem afirmar a identificação geométrica.

A CI `50146907428`, job `154633885521`, foi aprovada: **6 testes executados, todos aprovados**. Commits:
- script: `8e7d9d32125cf39fe461184a992a35060d039c1a`;
- testes: `f02664811461275424c6dfce0283b15c75dea40f`, com correção do fixture (L=3) em `5a8080487703bf9b02519be7f18a0cb8aa21854f`;
- workflow: `71f585b44e5668e45f29c6e571ed2ba786848515`.

**O que a CI certifica:** a implementação e a aritmética da recorrência como entrada. **O que não certifica:** a derivação da recorrência por skein a partir do diagrama, o mapa de portos, nem a identificação do vértice all-positive com (Q_\rho).

## 6. Próximas verificações necessárias

1. Reconstruir o diagrama do trevo marcado e identificar explicitamente o crossing-semente e a orientação anti-paralela.
2. Derivar (V_1) e a recorrência (V_L=x^4V_{L-2}+C(x)) diretamente da relação de skein e dos movimentos RII/R1 indicados, registrando a convenção de Jones e a orientação.
3. Produzir uma transcrição planar independente (PD ou tangle code) para (L=1,3,5), e comparar seus polinômios com a recorrência.
4. Verificar que a família de comprimento (L) é realmente o vértice all-positive do (Q_\rho) correspondente ao mesmo host pré-plantio.
5. Auditar quais condições geométricas entre (C1)–(C4) falham, se a incompatibilidade for confirmada. Não atribuir a falha a G2 sem evidência separada.

## 7. Fontes

- Carmi–Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, §5.1.1, Remark 5.7, Theorem 5.6 e Lemma 5.8: https://arxiv.org/html/2606.22410v1.
- Caleb Barnett, *Carmi–Cohen obstruction: exact claim and dependency review*, 03/11/2026, §§1–5: https://raw.githubusercontent.com/barnettcaleb1/jones-unknot-research/main/archive/work/paper/carmi-cohen-obstruction/claim-review.md. Trata-se de auditoria independente não equivalente a revisão por pares.
