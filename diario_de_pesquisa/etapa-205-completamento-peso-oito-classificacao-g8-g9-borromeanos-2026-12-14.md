# Etapa 205 — Completamento exato em peso oito e classificação de \(G_8/G_9\) — 14/12/2026

## 1. Resultado

O completamento esparso de Magnus em peso oito foi executado com aritmética racional exata. A interseção do ideal inicial associativo com a componente de Lie livre tem dimensão 429. Levantamentos no fecho normal e a forma normal de Smith excluem torção. Concluímos:
\[
\boxed{G_8/G_9\cong\mathbb Z^{381}.}
\]

A conclusão refere-se à apresentação Wirtinger reduzida dos anéis borromeanos fixada na Etapa 186 e usa a comparação racional de Quillen da Etapa 200.

## 2. Completamento bilateral

Pelo teorema de Witt:
\[
\dim L_8(3)=\frac{3^8-3^4}{8}=810.
\]
Como cada relator \(f_i=E(R_i)-1\) começa no grau três, os multiplicadores bilaterais relevantes são exatamente \(u f_i v\), com \(|u|+|v|\leq5\):
\[
3\sum_{d=0}^{5}(d+1)3^d=6015.
\]
As coordenadas de graus zero a sete totalizam 3280. Os postos racionais exatos calculados foram:
\[
\operatorname{rank}(A)=1054,\qquad
\operatorname{rank}\binom AB=3754.
\]
Portanto:
\[
\dim J_8=3754-1054=2700.
\]

A base de Lyndon de \(L_8(3)\) contém 810 elementos. Ao acrescentá-la à matriz truncada, o posto combinado, descontadas as coordenadas inferiores, é 3081. Assim:
\[
\dim(J_8\cap L_8)=2700+810-3081=429.
\]
O posto racional do quociente é \(810-429=381\).

## 3. Levantamentos integrais

As 24 palavras de peso cinco da Etapa 201 foram reconstruídas a partir dos relatores exatos. Suas expansões de Magnus foram recalculadas até grau oito: em todas, os termos abaixo do grau cinco desaparecem e o termo de grau cinco coincide com o vetor de Lie correspondente.

Tomando comutadores sucessivos com os três meridianos, obtêm-se 72, 216 e 648 palavras do fecho normal em pesos seis, sete e oito. Pela filtragem de augmentação, o termo inicial de \([m_k,W]\), quando \(W\) começa em peso \(q\), é \([X_k,w_q]\) em peso \(q+1\). Portanto os 648 vetores de peso oito são relações integrais efetivas.

Na base integral de Lyndon, a matriz desses 648 vetores tem dimensão \(810\times648\), posto 429 e forma normal de Smith com exatamente 429 fatores invariantes não nulos, todos iguais a 1:
\[
d_1=\cdots=d_{429}=1.
\]
A rede de relações é primitiva.

## 4. Conclusão integral

A comparação racional de Quillen identifica o núcleo racional da aplicação para a oitava camada com \(J_8\cap L_8(3;\mathbb Q)\), de dimensão 429. A rede dos levantamentos está contida no núcleo integral, tem esse mesmo espaço racional e é primitiva pelo certificado de Smith. Logo coincide com o núcleo integral, sem torção residual:
\[
\boxed{G_8/G_9\cong\mathbb Z^{381}.}
\]

## 5. Reprodutibilidade

O script scripts/borromean_g8_filtered_completion.py reconstrói os relatores, enumera os 6015 multiplicadores, calcula os postos por eliminação esparsa sobre \(\mathbb Q\), enumera as 810 palavras de Lyndon, verifica as 24 expansões de peso cinco, constrói os 648 levantamentos e calcula a forma de Smith sobre \(\mathbb Z\). A eliminação usa Fraction; SymPy é usado para a forma de Smith. Não há ponto flutuante.

Saída:
- multiplicadores: 6015;
- postos: 1054 e 3754;
- dimensão associativa inicial: 2700;
- dimensão de Lie: 810;
- posto combinado (após eliminar graus inferiores): 3081;
- interseção de Lie: 429;
- levantamentos de peso oito: 648;
- posto da rede: 429;
- fatores de Smith não nulos iguais a 1: 429;
- posto livre do quociente: 381.

## 6. Limites e próxima etapa

Não se afirma que a ausência de torção persista em pesos superiores. Também não foi impressa uma base explícita de 381 classes Lyndon sobreviventes em coordenadas originais; a forma de Smith certifica a liberdade do quociente, não essa listagem.

Etapa 206 — iniciar peso nove, repetir o completamento bilateral integral e não presumir a estrutura da camada seguinte.
