# Etapa 328 — Palavras periféricas na base de Tietze — 15/12/2026

## Objetivo

Reverter as 670 eliminações de Tietze da Etapa 318 e reescrever as palavras do meridiano e da longitude da cúspide na apresentação reduzida de três geradores. O cálculo deve ser feito no grupo livre, sem usar os relatores restantes para simplificar indevidamente as palavras.

## Método

O script `scripts/borromean_stage328_peripheral_words_tietze_coordinates.py` percorre as substituições de Tietze em ordem inversa. Cada gerador eliminado é expandido até restarem apenas

[
g_{68},quad g_{665},quad g_{668}.
]

As palavras iniciais vêm de `certificados/borromean_peripheral_pi1_words.json`, na mesma árvore geradora da apresentação semissimplicial.

## Resultado exato

A palavra meridiana, inicialmente com dois geradores, reduz-se a um único gerador:

[
\boxed{\mu_s=g_{665}.}
]

A palavra longitudinal reduz-se a:

[
\boxed{
\lambda_s=
g_{68}^{-1}g_{665}g_{668}g_{665}^{-1}g_{68}g_{668}^{-1}.
}
]

O comprimento livre é 6. A expressão foi verificada exatamente após a expansão de todas as 670 substituições. Ela admite a fatoração exata como comutador:

\[
\lambda_s=[g_{68}^{-1}g_{665},g_{668}],
\qquad [a,b]=aba^{-1}b^{-1}.
\]

A identidade é livre: tomando \(a=g_{68}^{-1}g_{665}\) e \(b=g_{668}\), a expansão reproduz exatamente as seis letras.

A CI [49484488754](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49484488754) concluiu com sucesso.

Certificado: `certificados/borromean_stage328_peripheral_words_tietze_coordinates.json`.
Verificador: `scripts/borromean_stage328_peripheral_words_tietze_coordinates.py`.

## Consequência para a identificação marcada

O meridiano da cúspide coincide, na base reduzida, com um dos três geradores restantes, \(g_{665}\). Isso simplifica bastante a busca por um mapa marcado: basta descobrir como \(g_{665}\) e os dois outros geradores se relacionam com os meridianos de Wirtinger.

Mas não se pode chamar \(g_{665}\) de \(m_1\), \(m_2\) ou \(m_3\) sem construir essa correspondência. Os três geradores da apresentação reduzida continuam sem marcação diagramática.

A longitude também não é, nessa base, uma palavra curta de comutador. Sua forma exata de seis letras deve ser preservada ao procurar uma transformação de Nielsen ou uma aplicação entre apresentações.

## Limites

1. A redução usa apenas transformações de Tietze e redução livre; os relatores restantes não foram usados para identificar geradores.
2. Não foi construído um homomorfismo da apresentação semissimplicial para a apresentação de Wirtinger.
3. Não há correspondência entre \(g_{665}\) e um meridiano nomeado.
4. Não foi construído o caminho de basamento ambiente para o diagrama.

## Próxima etapa

Etapa 329: procurar uma transformação de Nielsen da base \((g_{68},g_{665},g_{668})\) que apresente os relatores semissimpliciais na forma da apresentação reduzida de Wirtinger. Começar por comparar as duas famílias de relatores no grupo livre, permitindo conjugação cíclica e inversão, e só depois usar as relações.
