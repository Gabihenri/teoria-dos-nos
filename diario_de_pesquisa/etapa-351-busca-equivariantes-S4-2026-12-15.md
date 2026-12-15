# Etapa 351 — Busca exaustiva de quocientes equivariantes em \(S_4\) — 15/12/2026

## Pergunta

A abelianização não detecta cociclos. Testamos se há um quociente finito não abeliano de \(K\) obtido por uma representação
\[
\rho:G\longrightarrow S_4
\]
equivariante em relação a uma ação interna de ordem três. Isto é, para algum \(\tau\in S_4\) de ordem 3,
\[
\rho(\sigma(x))=\tau\rho(x)\tau^{-1}
\]
nos três geradores de \(G\).

## Enumeração completa no alvo \(S_4\)

O verificador enumera:
- os \(24^3=13\,824\) envios possíveis dos três geradores de \(G\) em \(S_4\);
- os oito elementos não identidade de ordem 3 que podem servir como \(\tau\);
- os dois relatores de \(G\);
- a condição de equivariância nos três geradores.

Foram encontradas 48 duplas \((\rho,\tau)\) que satisfazem simultaneamente os relatores e a equivariância.

Para cada dupla, calculamos a imagem dos nove geradores de Schreier de \(K\), fechamos o subgrupo gerado em \(S_4\) e testamos a comutatividade de todos os pares de elementos.

Distribuição:
- 32 casos: \(\rho(K)=1\);
- 16 casos: \(\rho(K)\cong C_3\);
- zero casos: imagem não abeliana de \(K\).

Portanto, nesta classe exata de representações,
\[
\boxed{\text{não existe imagem não abeliana de }K\text{ em }S_4
\text{ com ação induzida internamente por }C_3.}
\]

## Interpretação e limites

É um resultado negativo de enumeração finita completa, não uma prova de inexistência de quocientes não abelianos em geral.

Não foram cobertos:
- outros grupos finitos-alvo;
- automorfismos de ordem 3 externos de \(S_4\) (aqui todos os automorfismos considerados são conjugação por \(\tau\));
- representações equivariantes em que a ação no alvo não é interna;
- a cohomologia não abeliana \(H^1(C_3,K)\) em si.

O resultado elimina \(S_4\), sob a hipótese de equivariância interna especificada, como fonte de um quociente não abeliano útil para detectar cociclos. Não determina o número de componentes singulares.

## Certificação

- Script: \texttt{scripts/borromean_stage351_S4_equivariant_search.py}
- Certificado: \texttt{certificados/borromean_stage351_S4_equivariant_search.json}
- Entrada da apresentação ambiente: certificado da Etapa 340.
- Entrada da apresentação de Schreier: certificado da Etapa 342.
- Execução: workflow Python, com enumeração exaustiva e fechamento de subgrupos em \(S_4\).

**Próximo passo:** ampliar a busca para outros grupos finitos, mas privilegiando grupos com automorfismos de ordem 3 e imagens de \(K\) não abelianas. Uma busca em \(A_5\) ou em grupos de ordem \(p^3\) exige tratar tanto ações internas quanto externas, sem extrapolar o resultado de \(S_4\).
