# Etapa 583-CZ.3-AH.7.414 — comparação controlada das torções em C7, C11 e C13

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Objetivo e escopo

Comparar os três casos primos já documentados, sem reexecutar os mapas de cadeia, os argumentos de Minkowski ou as mudanças de base. A comparação usa exclusivamente as etapas 403–413 e seus verificadores inspecionados no branch `main`.

A etapa 413 corrigiu a primeira identidade de unidades em C11. Portanto, C11 volta a ser utilizável como dado comparativo, com coordenadas circulares ((-2,0,1,0)).

## 2. Dados consolidados

| Primo | Posto de Wh(C_p) | Base integral usada | Coordenadas da torção |
|---|---:|---|---|
| 7 | 2 | ((\eta_1,\eta_2)), com \(\eta_1=\alpha\beta^{-1},\ \eta_2=\beta^3\) | ((2,1)) |
| 11 | 4 | ((\alpha_1,\alpha_2,\alpha_3,\alpha_4)) | ((2,1,1,1)) |
| 13 | 5 | ((\alpha_1,\alpha_2,\alpha_3,\alpha_4,\alpha_5)) | ((2,1,1,1,1)) |

Para C11, a base circular padrão ((\varepsilon_2,\varepsilon_3,\varepsilon_4,\varepsilon_5)) fornece o vetor equivalente ((-2,0,1,0)). Para C13, a base ((\varepsilon_2,\ldots,\varepsilon_6)) fornece ((-2,0,1,0,0)).

## 3. O que a comparação permite afirmar

1. Os postos observados são (2,4,5), em concordância com o posto esperado ((p-1)/2) para os grupos cíclicos de ordens primas consideradas.
2. Nos casos C11 e C13, as bases α escolhidas dão vetores com primeira coordenada 2 e demais coordenadas 1.
3. Em C7, o vetor ((2,1)) foi expresso na base ((\eta_1,\eta_2)), não na família ((\alpha,\beta)). Como a transformação entre essas famílias não é unimodular (o segundo gerador contém a potência cúbica de \(\beta\)), não se deve tratar os três vetores como coordenadas na mesma convenção de base.
4. Os vetores circulares de C11 e C13 são diferentes em dimensão e dependem da ordenação escolhida das unidades circulares; a comparação válida é feita após declarar a base, não por inspeção isolada dos sinais.

## 4. Limites: nenhuma fórmula geral

Os três casos não provam que o padrão ((2,1,\ldots,1)) persista para todo primo. Além disso, os mapas escolhidos têm parâmetros de lens diferentes:
- C7: (L(7,1)\to L(7,2));
- C11: (L(11,1)\to L(11,3));
- C13: (L(13,1)\to L(13,10)).

Logo, uma eventual regularidade pode depender simultaneamente do primo, do parâmetro do espaço lens, do multiplicador do mapa e da base integral escolhida. Não há aqui demonstração de invariância sob essas escolhas.

## 5. Próxima lacuna matemática

O próximo teste não deve repetir a conversão de bases já fechada. Deve estudar a dependência da classe em relação aos multiplicadores admissíveis (a) nos casos C11 e C13, começando por enumerar as soluções da congruência de Davis–Kirk para cada par fixado e distinguindo:
- multiplicadores que definem mapas homotópicos distintos;
- mapas relacionados por automorfismos da cobertura;
- igualdade da classe de Whitehead após ação induzida no grupo de unidades.

Até essa análise, a regularidade observada é **padrão experimental em três exemplos**, não teorema nem conjectura universal formalizada.

## 6. Estado epistemológico

- C7: cálculo de torção e segundo multiplicador documentados nas etapas 403–404.
- C11: base circular corrigida e auditada na etapa 413; coordenadas consistentes.
- C13: base e coordenadas estabelecidas na etapa 412.
- Comparação: síntese aritmética dos resultados existentes, sem nova execução integral dos verificadores.
- CI remota: não executada nesta etapa.
- Fórmula geral: não estabelecida.
