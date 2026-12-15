# Etapa 394 — Origem das 27 separações em grau seis — 15/12/2026

## Pergunta

As 27 novas dimensões residuais de cada direção observadas na Etapa 393 podem ser atribuídas, de modo explícito, às diferenças entre os termos de grau seis dos pares correspondentes de relatores? As diferenças são independentes? O padrão respeita a simetria cíclica marcada?

## Método

Recalculamos as expansões exponenciais de Magnus até grau seis para os três relatores de Wirtinger (R_i) e para os inversos dos relatores candidatos (r_i^{-1}). Para cada par correspondente, comparamos as colunas bilaterais
[
u,igl(r_i^{-1}-1igr),v
-
u,igl(R_i-1igr),v
]
para todos os 27 pares de monômios ((u,v)) com (|u|+|v|=2), em três letras.

Todos os cálculos foram feitos sobre (mathbb Q), com coeficientes racionais exatos. O script separa as coordenadas homogêneas por grau e calcula postos exatos em cada bloco.

## Resultados

Para cada um dos três pares (R_i) versus (r_i^{-1}), obtivemos o mesmo perfil:

| Grau homogêneo | Posto das 27 diferenças |
|---|---:|
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 27 |

Os postos cumulativos até cada grau são, portanto, (0,0,0,27). Em particular:

1. as 27 diferenças emparelhadas desaparecem integralmente nos graus 3, 4 e 5;
2. todas aparecem pela primeira vez no grau 6;
3. as 27 classes são linearmente independentes no bloco homogêneo de grau 6;
4. o resultado ocorre separadamente para (R_1/r_1^{-1}), (R_2/r_2^{-1}) e (R_3/r_3^{-1}).

Isso identifica a origem precisa das 27 dimensões adicionais observadas em cada quociente residual na Etapa 393: elas são as discrepâncias de grau seis das 27 colunas bilaterais com multiplicadores quadráticos correspondentes. O resultado é mais forte que uma mera diferença de dimensões, pois fornece os 27 vetores explícitos em cada par.

Não somamos os três blocos para afirmar que as 81 diferenças sejam conjuntamente independentes; essa questão não foi calculada nesta etapa.

## Simetria e marcação

Os três pares apresentam perfis de posto idênticos, compatíveis com a simetria cíclica dos três meridianos. Entretanto, a permutação literal simultânea (0\mapsto1\mapsto2\mapsto0) dos símbolos nos vetores escolhidos não transporta exatamente nenhum dos 27 representantes do primeiro par para o representante correspondente do par seguinte.

Esse teste literal não é o teste correto de equivariância completa. A ação original (sigma) na apresentação de Wirtinger permuta ciclicamente os meridianos, mas as imagens dos relatores podem envolver conjugação e a base de representantes depende da escolha de pivôs. Portanto, o resultado negativo da comparação palavra a palavra **não** prova quebra da simetria. A verificação correta deve transportar as diferenças pela ação marcada (sigma), incluindo os conjugadores induzidos, e comparar as classes no quociente apropriado.

## Conclusão

A origem das 27 novas separações por par está localizada exatamente no grau homogêneo seis. Os 27 vetores correspondentes aos multiplicadores bilaterais quadráticos são independentes em cada um dos três pares de relatores. A igualdade dos perfis é compatível com a simetria C₃; a equivariância dos vetores, sob a ação marcada e com conjugação, permanece como tarefa seguinte.

## O que não foi demonstrado

O cálculo é finito, racional e truncado até o grau seis. Não prova que os ideais bilaterais completos sejam distintos, que os fechos normais sejam diferentes, ou que os grupos sejam não isomorfos. Também não estabelece, por si só, a conjugação das ações no grupo Borromeano nem a identificação periférica entre os modelos.

## Reprodutibilidade

- Script: `scripts/borromean_stage394_origin_degree6_separations.py`.
- Certificado: `certificados/borromean_stage394_origin_degree6_separations.json`.
- Workflow: `.github/workflows/borromean-stage394.yml`.
- CI: execução da Etapa 394 concluída com `success`.

**Classificação:** resultado exato no truncamento de Magnus até grau seis; simetria dimensional compatível, equivariância marcada ainda não certificada.
