# Auditoria do Capítulo 19 — classificação dos espaços lens

**Data:** 02/01/2027  
**Fonte:** `docs/pesquisa/19-classificacao-espacos-lens.md`  
**Estado:** consistente em nível de enunciados e aritmética modular; referências primárias e convenções lens do Capítulo 18 exigem conferência final.

## Verificações

1. Na convenção adotada, para p≥2 e q,q' unidades módulo p, a equivalência orientada é q'≡q^{±1} (mod p); permitindo reversão de orientação, q'≡±q^{±1} (mod p). A fonte separa corretamente os dois casos.
2. O recobrimento universal S³ dá π₁(L(p,q))≅H₁(L(p,q);Z)≅Z/pZ. Esses invariantes não detectam q.
3. Para p=7, as órbitas não orientadas são {1,6} para q=1 e {2,3,4,5} para q=2; portanto L(7,1) e L(7,2) não são homeomorfos, mesmo sem orientação.
4. Aplicando o parâmetro de cirurgia do Capítulo 18: L(5,9) reduz a q=4 mod 5; L(7,9) reduz a q=2 mod 7. Os inversos e as órbitas reportadas estão corretos.
5. Se |P−6Q|=1, P não é divisível por 3. Com gcd(P,Q)=1, segue gcd(|P|,9Q)=1, então o parâmetro q_lens é unidade módulo |P|. O argumento da fonte é válido.
6. O script `simulacoes/classificacao_lens.py` verifica inversos, órbitas e exemplos modulares; não calcula torção de Reidemeister nem prova a classificação topológica.

## Ressalvas bibliográficas

A formulação de Massuyeau deve ser conferida no texto citado, incluindo a convenção exata para L(p,q) e a distinção entre homeomorfismo orientado e não orientado. A aplicação ao trevo depende da fórmula lens de Moser e de sua convenção de orientação, ainda pendente de confronto primário no Capítulo 18. Não comparar parâmetros de fontes distintas sem conversão explícita.

## Decisão

Não foram encontrados erros aritméticos nos exemplos examinados. O capítulo pode receber conversão LaTeX de trabalho, mas não deve ser considerado editorialmente liberado até a conferência das convenções e referências primárias. Código não constitui prova do teorema de classificação.
