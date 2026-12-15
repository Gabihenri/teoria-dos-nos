# Etapa 411 — auditoria da longitude do eixo sob as marcações certificadas — 15/12/2026

## Pergunta

A Etapa 410 certificou um isomorfismo entre os grupos apresentados, mas isso não garante que a longitude do eixo da trança candidata seja identificada com a translação do eixo geométrico original. Esta etapa transporta as duas palavras para a mesma base e compara primeiro suas classes em abelianização.

## Dados de entrada

- Etapa 373: no exterior do fecho da trança junto com seu eixo, o sistema periférico candidato é \(\mu_A=t\) e \(\lambda_A=L=x_1x_2x_3\), sob as convenções registradas no certificado.
- Etapa 338: a translação primitiva do eixo geométrico original é
  \[
  h=m_1m_2m_1^{-1}m_3m_1,
  \]
  com classe de homologia \((1,1,1)\).
- Etapa 329: a transformação inversa de Nielsen envia \(m_1\mapsto g_{665}\), \(m_2\mapsto g_{68}^{-1}g_{665}\), \(m_3\mapsto g_{668}^{-1}\).
- Etapa 410: a marcação que certifica a igualdade dos fechos normais também inverte o terceiro meridiano candidato. Portanto, para o transporte da palavra \(L\), usamos
  \[
  x_1\mapsto g_{665},\quad
  x_2\mapsto g_{68}^{-1}g_{665},\quad
  x_3\mapsto g_{668}.
  \]
- Etapa 330 fornece as três marcações cíclicas da apresentação semissimplicial para os meridianos de Wirtinger.

## Cálculo exato

A longitude candidata transportada à base de Tietze é:
\[
L\longmapsto g_{665}g_{68}^{-1}g_{665}g_{668}.
\]

Sob as três marcações cíclicas da Etapa 330, obtemos:

| Marcação | Palavra de \(L\) na base de Wirtinger | Abelianização |
|---|---|---|
| 1 | \(m_1m_2m_3^{-1}\) | \((1,1,-1)\) |
| 2 | \(m_2m_3m_1^{-1}\) | \((-1,1,1)\) |
| 3 | \(m_3m_1m_2^{-1}\) | \((1,-1,1)\) |

Em contraste:
\[
[h]=(1,1,1),\qquad [h^{-1}]=(-1,-1,-1).
\]

Assim, em nenhuma das três marcações cíclicas a longitude candidata tem a mesma classe de homologia de \(h\) ou de \(h^{-1}\). Como conjugação não altera abelianização, nenhuma dessas três marcações identifica a longitude orientada candidata com a translação original, nem mesmo permitindo inverter a orientação do eixo.

## Interpretação e limites

Este é um resultado negativo preciso, mas restrito: a marcação de grupo da Etapa 410, composta com qualquer uma das três marcações cíclicas certificadas na Etapa 330, não preserva o vetor de ligação orientado da longitude do eixo.

O cálculo não prova que inexista outra isomorfia do grupo que preserve os sistemas periféricos. Também não exclui que uma inversão de orientação de um dos componentes do fecho da trança, ou uma escolha geométrica diferente de marcação, resolva a discrepância. Não é uma obstrução para os pares não orientados sem uma análise adicional das convenções de orientação.

O meridiano candidato \(t\) merece tratamento separado: ele é o gerador do grupo do exterior de quatro componentes \(F_3\rtimes_\beta\mathbb Z\). O preenchimento usado para obter o grupo Borromeano impõe \(t=1\); portanto, o grupo preenchido já não contém a informação de conjugação periférica desse meridiano. Comparar \(t\) com o meridiano do eixo original exige trabalhar nos grupos dos exteriores não preenchidos e construir a identificação da extensão, não apenas no grupo do enlace Borromeano.

**Conclusão:** as marcações certificadas atuais não identificam os sistemas periféricos orientados. A igualdade dos grupos abstratos da Etapa 410 permanece válida; a equivalência periférica e a isotopia dos pares de enlaces continuam em aberto.

## Reprodutibilidade

- Script: `scripts/borromean_stage411_axis_longitude_peripheral_marking.py`.
- Certificado: `certificados/borromean_stage411_axis_longitude_peripheral_marking.json`.
- Workflow: `.github/workflows/borromean-stage411.yml`.
- CI final: [49520296694](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49520296694), `success`.
- Um run concorrente anterior falhou ao publicar o mesmo certificado por conflito add/add durante o rebase. A publicação foi serializada com `concurrency`, o certificado foi limpo e relido, e o run final terminou com sucesso.

**Classificação:** obstrução homológica à compatibilidade periférica orientada para as três marcações cíclicas testadas; não é obstrução absoluta a toda isomorfia nem prova de não-equivalência dos pares não orientados.
