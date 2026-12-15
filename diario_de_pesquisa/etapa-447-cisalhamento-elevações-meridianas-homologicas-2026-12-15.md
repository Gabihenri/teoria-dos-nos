# Etapa 447 — ambiguidade por cisalhamento da elevação meridiana homológica — 15/12/2026

## Motivação
A Etapa 434 escolheu, por Bezout, uma elevação primitiva da classe meridiana na aplicação (H_1(T_i;\mathbb Z)\to H_1(M;\mathbb Z)), junto com um gerador primitivo do núcleo. Isso produz uma base integral, mas não seleciona por si só a curva meridiana geométrica: qualquer soma da primeira classe com um múltiplo inteiro da classe do núcleo continua sendo uma elevação da mesma classe no núcleo compacto.

## Resultado algébrico
Sob a marcação global única da Etapa 445, as palavras das elevações meridianas são:
- Fronteira 1: (\mu_1=m_2\lambda_2), como igualdade no grupo livre.
- Fronteira 2: (\mu_2=m_1), como igualdade no grupo livre.
- Fronteira 3: (\mu_3=m_2\lambda_3m_3m_2^{-1}), como igualdade no grupo livre. Pela relação da Etapa 443, (\lambda_3) comuta com (m_3) no grupo apresentado; logo (\mu_3=m_2(m_3\lambda_3)m_2^{-1}) no quociente.

As relações da Etapa 443 certificam que cada (\lambda_j) comuta com (m_j). Assim, as expressões das fronteiras 1 e 3 exibem explicitamente um termo de cisalhamento longitudinal na elevação escolhida.

## Teorema de cisalhamento
Se ((\mu,\lambda)) é uma base de (H_1(T^2;\mathbb Z)) e a inclusão envia (\lambda\) a zero, então, para todo (k\in\mathbb Z), ((\mu+k\lambda,\lambda)) também é uma base integral e a primeira classe tem a mesma imagem em (H_1(M;\mathbb Z)). A matriz da mudança é
[
\begin{pmatrix}1&k\\0&1\end{pmatrix},
]
de determinante 1.

Portanto, a elevação de Bezout não pode ser identificada automaticamente com o meridiano geométrico.

## Verificação
Aguardando CI. O script reconstrói as três palavras, verifica os certificados de base integral e testa os cisalhamentos (k=-3,\ldots,3).

## Limites
- A etapa não determina ainda a inclinação meridiana geométrica nas fronteiras 1 e 3.
- Na fronteira 1, a longitude baseada é conjugada à inversa de (\lambda_2), mas ainda falta alinhar simultaneamente o conjugador do meridiano e o da longitude.
- Na fronteira 3, ainda falta identificar a longitude baseada com (\lambda_3) ou sua inversa.
- Não fornece as fatorizações de van Kampen dos comutadores da Etapa 446.

**Status:** aguardando CI.
