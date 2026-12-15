# Etapa 186 — Auditoria e eliminação das relações de Wirtinger — 14/12/2026

## 1. Motivo da auditoria

A conferência visual da página 4 de Jean-Baptiste Meilhan, Exemplo 3.6, revelou que as três relações de conjugação que fecham a apresentação haviam sido transcritas com a orientação invertida nas Etapas 179 e 185. Esta etapa corrige as duas entradas e refaz a eliminação dos geradores auxiliares.

## 2. Apresentação de Wirtinger correta

A apresentação de seis geradores é:
\[
\begin{aligned}
n_1&=m_3m_1m_3^{-1},\\
n_2&=m_1m_2m_1^{-1},\\
n_3&=m_2m_3m_2^{-1},\\
m_2&=n_1^{-1}n_2n_1,\\
m_3&=n_2^{-1}n_3n_2,\\
m_1&=n_3^{-1}n_1n_3.
\end{aligned}
\]
Equivalentemente, os seis relatores podem ser escritos:
\[
\begin{aligned}
&m_3m_1m_3^{-1}n_1^{-1}=1,\quad
m_1m_2m_1^{-1}n_2^{-1}=1,\quad
m_2m_3m_2^{-1}n_3^{-1}=1,\\
&n_1^{-1}n_2n_1m_2^{-1}=1,\quad
n_2^{-1}n_3n_2m_3^{-1}=1,\quad
n_3^{-1}n_1n_3m_1^{-1}=1.
\end{aligned}
\]
A inversão da conjugação na segunda linha é essencial. A primeira linha, que define os meridianos auxiliares, não foi alterada.

## 3. Eliminação de Tietze

As três primeiras relações permitem eliminar \(n_1,n_2,n_3\):
\[
n_1=m_3m_1m_3^{-1},\quad
n_2=m_1m_2m_1^{-1},\quad
n_3=m_2m_3m_2^{-1}.
\]
Substituindo nas três relações restantes, obtemos:
\[
\pi_1(S^3\setminus B)=
\langle m_1,m_2,m_3\mid R_1,R_2,R_3\rangle,
\]
onde:
\[
\begin{aligned}
R_2={}&m_3m_1^{-1}m_3^{-1}m_1m_2m_1^{-1}
m_3m_1m_3^{-1}m_2^{-1},\\
R_3={}&m_1m_2^{-1}m_1^{-1}m_2m_3m_2^{-1}
m_1m_2m_1^{-1}m_3^{-1},\\
R_1={}&m_2m_3^{-1}m_2^{-1}m_3m_1m_3^{-1}
m_2m_3m_2^{-1}m_1^{-1}.
\end{aligned}
\]
Os relatores são palavras iguais a 1. A ordem \(R_2,R_3,R_1\) destaca a permutação cíclica: aplicando \(m_1\mapsto m_2\mapsto m_3\mapsto m_1\), \(R_2\) transforma-se em \(R_3\), e \(R_3\) em \(R_1\).

A eliminação é uma transformação de Tietze: cada gerador auxiliar é substituído pela palavra que a primeira linha da apresentação lhe atribui. Não se está tomando uma aproximação nilpotente; a apresentação reduzida é uma apresentação do mesmo grupo.

## 4. Verificação combinatória exata

O script scripts/borromean_wirtinger_tietze.py representa palavras do grupo livre como sequências de pares (gerador, expoente) e implementa redução por cancelamento adjacente. Ele verifica:
- a substituição dos três geradores auxiliares nas relações restantes;
- as três palavras reduzidas R1, R2, R3;
- que os relatores são permutados ciclicamente;
- que as expressões periféricas lambda_1=m_3^{-1}n_3, lambda_2=m_1^{-1}n_1, lambda_3=m_2^{-1}n_2 reduzem às palavras da Etapa 185.

A verificação computacional é uma checagem exata de manipulação de palavras livres. A validade topológica da apresentação vem da leitura diagramática de Wirtinger publicada.

## 5. O que a apresentação do grupo não registra sozinha

A apresentação reduzida descreve o grupo abstrato do complemento. As longitudes são dados periféricos: elementos específicos associados às curvas longitudinais no toro de fronteira de cada componente, representados com escolhas de caminhos de base.

Portanto, não se deve confundir o grupo abstrato, a escolha dos meridianos, as classes periféricas das longitudes e as palavras escolhidas para representá-las após fixar basamentos. As palavras da Etapa 185 foram lidas no diagrama e preservadas nesta eliminação. Não são recuperadas apenas por conhecer o grupo abstrato sem o sistema periférico.

## 6. Consequência para as etapas anteriores

A longitude da terceira componente
\[
\lambda_3=m_2^{-1}n_2=m_2^{-1}m_1m_2m_1^{-1}
\]
continua correta: ela usa a segunda relação da primeira linha, \(n_2=m_1m_2m_1^{-1}\), não a relação de conjugação que foi transcrita incorretamente.

As duas outras longitudes, obtidas pela permutação cíclica explicitamente indicada por Meilhan, também permanecem:
\[
\begin{aligned}
\lambda_1&=m_3^{-1}m_2m_3m_2^{-1},\\
\lambda_2&=m_1^{-1}m_3m_1m_3^{-1},\\
\lambda_3&=m_2^{-1}m_1m_2m_1^{-1}.
\end{aligned}
\]
Assim, as expansões de Magnus de grau dois e os invariantes triplos já calculados não são afetados por esta correção da segunda linha da apresentação.

## 7. Conclusão e classificação

- Demonstrado por transformação de Tietze: a eliminação dos três geradores auxiliares produz a apresentação de três geradores e três relatores escritos acima.
- Verificado computacionalmente: redução das palavras, comprimentos, permutação cíclica e expressões periféricas após substituição.
- Fundamentação topológica: apresentação de Wirtinger conforme o diagrama do Exemplo 3.6 de Meilhan.
- Correção registrada: Etapas 179 e 185 tiveram as três relações finais de conjugação corrigidas no próprio texto e receberam nota de errata.
- Limite: a apresentação abstrata, isoladamente, não determina o sistema periférico completo.

## 8. Referência

- J.-B. Meilhan, “Linking number and Milnor invariants”, arXiv:1812.03319, Exemplo 3.6, p. 4 do PDF. A imagem da página mostra o diagrama, os seis geradores e os seis relatores. https://arxiv.org/abs/1812.03319

Bibliografia preliminar e não exaustiva.

## 9. Próxima etapa

Etapa 187 — conferir as palavras de longitude como elementos periféricos no grupo apresentado: verificar a comutação entre meridiano e longitude de cada componente e distinguir uma igualdade de palavras de uma igualdade no grupo com as relações de Wirtinger.
