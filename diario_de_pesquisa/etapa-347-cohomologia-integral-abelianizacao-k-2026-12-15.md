# Etapa 347 — Cohomologia integral da abelianização de K — 15/12/2026

## Objetivo

Calcular exatamente \(H^1(C_3,K_{\mathrm{ab}})\), usando a apresentação de Reidemeister–Schreier e a ação induzida certificada na Etapa 346. O cálculo é integral: não se limita a coeficientes racionais ou a uma busca finita de palavras.

## Abelianização

A matriz de expoentes dos oito relatores tem forma normal de Smith com invariantes não nulos
\[
1,\;1,\;2.
\]
Portanto
\[
K_{\mathrm{ab}}\cong \mathbb Z^6\oplus\mathbb Z/2.
\]

A ação \(\sigma\) é transportada às coordenadas de Smith. O subgrupo de torção \(\mathbb Z/2\) é estável, e a ação no quociente livre \(\mathbb Z^6\) é representada por uma matriz integral \(F\) de ordem dividindo três.

## Cálculo da cohomologia

No quociente livre, definimos
\[
N=I+F+F^2,\qquad D=F-I.
\]
A identidade \(ND=0\) é verificada exatamente. A forma de Smith de \(N\) tem posto 2; assim, \(\ker N\) tem posto 4. Uma base integral do núcleo é extraída da transformação unimodular da forma de Smith.

As coordenadas de \(D(\mathbb Z^6)\) nessa base formam uma matriz \(C\) de tamanho \(4\times6\). Sua forma de Smith tem quatro invariantes iguais a 1. Logo a imagem de \(D\) coincide com todo o reticulado \(\ker N\):
\[
H^1(C_3,\mathbb Z^6)=\ker N/\operatorname{im}D=0.
\]

Na parte de torção \(\mathbb Z/2\), a cohomologia positiva de \(C_3\) é nula, pois a ordem 3 é invertível no grupo de torção. Pela sequência exata curta entre a torção, \(K_{\mathrm{ab}}\) e sua parte livre, conclui-se:
\[
\boxed{H^1(C_3,K_{\mathrm{ab}})=0.}
\]

## Consequência não abeliana

Toda classe de \(H^1(C_3,K)\) tem imagem trivial em \(H^1(C_3,K_{\mathrm{ab}})\). Portanto, por uma conjugação torcida que levanta o cobordo abeliano, cada classe admite representante em
\[
[K,K].
\]

Essa redução é genuína, mas não implica que \(H^1(C_3,K)\) seja trivial. A dificuldade restante está inteiramente na parte comutadora, não detectada pela abelianização.

## Arquivos e verificação

- Script: \texttt{scripts/borromean_stage347_integral_H1_kernel_abelianization.py}
- Certificado: \texttt{certificados/borromean_stage347_integral_H1_kernel_abelianization.json}
- Depende do certificado integral da Etapa 342 e da preservação explícita dos oito relatores na Etapa 346.
- A execução de CI deve reproduzir as formas de Smith, as bases integrais e a conclusão cohomológica.

**Classificação:** resultado algébrico integral condicionado à verificação automatizada independente na CI; redução de \(H^1(C_3,K)\) a cociclos representados no subgrupo comutador.
