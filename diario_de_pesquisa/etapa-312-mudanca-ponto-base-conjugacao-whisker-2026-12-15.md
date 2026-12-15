# Etapa 312 — Mudança de ponto-base e conjugação pelo whisker — 15/12/2026

## Convenção
Escrevemos a concatenação de caminhos da esquerda para a direita. Seja (x) o ponto-base externo do diagrama, (p) o vértice 0 na superfície cuspídea e (w:x\to p) um caminho de transporte. Para um laço periférico \(\alpha\) baseado em (p), o laço transportado a (x) é
\[
W(\alpha)=w\,\alpha\,w^{-1}.
\]

## Mudança do caminho dentro do toro
Se substituímos o caminho na superfície por (w'=w\delta), com \(\delta\) um laço baseado em (p) no toro, obtemos
\[
W'(\alpha)=w\,\delta\,\alpha\,\delta^{-1}\,w^{-1}.
\]
Como
\[
\pi_1(T^2,p)\cong\mathbb Z^2
\]
é abeliano, \(\delta\alpha\delta^{-1}=\alpha\) em \(\pi_1(T^2,p)\). Portanto essa alteração interna não muda a classe transportada. Em particular, os representantes \(\mu_s,\lambda_s\) comutam na periferia.

## Mudança do whisker externo
Se \(\gamma\) é um laço baseado em (x) no complemento e mudamos o whisker para
\[
w'=\gamma w,
\]
então
\[
W'(\alpha)
=\gamma\,w\alpha w^{-1}\,\gamma^{-1}
=\gamma W(\alpha)\gamma^{-1}.
\]
O mesmo \(\gamma\) conjuga simultaneamente os dois geradores periféricos. Assim, a imagem do grupo periférico fica determinada apenas até conjugação enquanto o whisker externo não for fixado.

## Verificação computacional
O script `scripts/borromean_semisimplicial_whisker_conjugation.py` implementa palavras reduzidas em grupos livres e a forma normal abeliana no grupo periférico. Verifica:
- a relação comutativa de \(\mu_s,\lambda_s\) após impor a relação abeliana de \(\pi_1(T^2)\);
- a invariância sob mudança do caminho dentro do toro;
- a fórmula de conjugação simultânea sob mudança do whisker externo;
- que conjugação externa não é formalmente trivial em um modelo de grupo livre.

O modelo livre é apenas teste algébrico da fórmula; não é identificado com \(\pi_1\) do complemento Borromeano.

## Conclusão e limite
A ambiguidade de caminho dentro do toro não é a obstrução principal: a periferia é abeliana. A informação ausente é o whisker externo, ou equivalentemente a classe de transporte do ponto-base do diagrama até o vértice 0 no complemento. Sem esse caminho, a identificação de palavras com \(m_1,m_2,m_3\) permanece não certificada.

Não calculamos um elemento \(\gamma\) concreto, não construímos geometricamente (w), e não atribuímos \(\mu_s\) a um meridiano nomeado.

## Próxima etapa
Etapa 313: examinar a triangulação completa do núcleo compacto e suas inclusões para localizar um caminho explícito do ponto-base externo ao vértice periférico. Se os dados atuais não codificarem esse ponto externo, documentar exatamente qual vértice/arco adicional ou identificação com o diagrama é necessário; não substituir a ausência por uma conjugação arbitrária.
