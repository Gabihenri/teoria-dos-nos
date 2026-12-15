# Etapa 439 — redução das palavras periféricas à apresentação de Wirtinger — 15/12/2026

## Objetivo
Aplicar às seis palavras baseadas da Etapa 438 as 670 substituições elementares de Tietze registradas no certificado da Etapa 318 e, em seguida, as marcações cíclicas de Nielsen da Etapa 330.

## Distinção lógica
O certificado Stage 318 foi produzido para outro alvo (a palavra da Etapa 314) e classifica a redução desse alvo como inconclusiva. Nesta etapa, não importamos essa conclusão. Reutilizamos exclusivamente a lista explícita de 670 substituições unitárias, que reduz a apresentação de 673 geradores aos três geradores g68, g665, g668. Cada uma das seis palavras é transformada pela sequência completa, e o verificador exige que nenhum outro gerador permaneça.

Depois, cada palavra é transportada pela marcação de Nielsen correspondente à componente já identificada: T1↔m2, T2↔m1, T3↔m3.

## Testes
Para cada par periférico, o certificado registra a palavra inicial, a palavra após as 670 substituições, a palavra final em m1,m2,m3, sua redução cíclica e testes de conjugação no grupo livre com o meridiano positivo e com a longitude preferencial e sua inversa.

## Limites
Conjugação livre é um teste suficiente, não necessário, para conjugação no grupo apresentado. Se as palavras não forem conjugadas livremente, isso não prova que não sejam conjugadas no grupo de Borromean: as relações de Wirtinger podem permitir conjugação adicional. A próxima etapa deverá usar explicitamente o quociente pelas relações e construir conjugadores ou certificados de inconclusividade.

**Status:** verificado pela execução 49531778200.


## Execução verificada

- GitHub Actions run [49531778200](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49531778200), job `verify-stage439`: **success**.
- As 670 substituições foram reproduzidas nas seis palavras. Todas terminaram no alfabeto \(g_{68},g_{665},g_{668}\), e as três marcações de Nielsen produziram palavras apenas em \(m_1,m_2,m_3\).
- Correspondência de componentes: fronteira 1 → (m_2), fronteira 2 → (m_1), fronteira 3 → (m_3).
- Meridianos finais:
  - Fronteira 1: \(m_3m_2^{-1}m_1m_2m_1^{-1}\).
  - Fronteira 2: \(m_1\) exatamente.
  - Fronteira 3: \(m_3m_1m_3^{-1}m_2m_1^{-1}\).
- Nenhum dos meridianos das fronteiras 1 e 3 é conjugado livremente ao meridiano nomeado; o da fronteira 2 é igual a (m_1). Isso não é uma falha da correspondência: os caminhos-base da árvore global podem introduzir conjugação que só se simplifica usando os relatores do grupo.
- Nenhuma das três palavras longitudinais é conjugada livremente à longitude preferencial nem à sua inversa. A comparação precisa ocorrer no quociente de Wirtinger, não no grupo livre.

**Conclusão:** a redução algébrica está completa, mas a identificação periférica baseada ainda não foi concluída. A ausência de conjugação livre é inconclusiva no grupo apresentado.

## Próxima etapa

Etapa 440: buscar conjugadores no grupo de Borromean usando explicitamente os dois relatores independentes (e a redundância do terceiro), com redução por relações e certificados de cada transformação. A busca deve produzir conjugadores verificáveis ou declarar inconclusiva; não inferir igualdade apenas da abelianização.
