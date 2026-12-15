# Etapa 368 — Código de Gauss orientado com sinais — 15/12/2026

## Objetivo

Resolver a ambiguidade de espelhamento do diagrama Borromeano transcrito de Meilhan e fixar os sinais dos seis cruzamentos sem inferência visual não documentada.

## 1. Dados utilizados

Foram combinados três certificados anteriores:
- palavras de Gauss cíclicas com encontros por cima/por baixo (Etapa 288);
- regra local 3D de meridianos positivos e conjugação de Wirtinger (Etapa 294);
- enumeração das duas estruturas de rotação esféricas possíveis (Etapa 289).

A Etapa 294 fixa a convenção:
[
\varepsilon=-p\,\operatorname{sign}\det(t_O,t_U),
]
com (p=+1) para a normal de projeção voltada ao leitor. A estrutura de rotação selecionada é a máscara 56, e a máscara 7 é o espelho.

## 2. Sinais orientados

Definimos explicitamente o sinal de cruzamento usado neste certificado por
[
s(C)=\operatorname{sign}\det(t_O,t_U).
]
Com (p=+1), segue diretamente:
[
s(C)=-\varepsilon(C).
]
Como os expoentes de conjugação são
[
(+1,+1,+1,-1,-1,-1),
]
os sinais resultantes são
[
oxed{(-1,-1,-1,+1,+1,+1)}
]
na ordem (C_1,\ldots,C_6).

Esta definição explícita evita ambiguidade com convenções externas de writhe, que podem inverter o sinal conforme a orientação escolhida para o plano de projeção.

## 3. Verificação dos números de ligação

As incidências do diagrama mostram que cada par de componentes tem exatamente dois cruzamentos:
- (L_1,L_3): (C_1,C_6), sinais (-1,+1);
- (L_1,L_2): (C_2,C_4), sinais (-1,+1);
- (L_2,L_3): (C_3,C_5), sinais (-1,+1).

Assim, para cada par:
[
lk(L_i,L_j)=\frac12\sum_{C\text{ entre }L_i,L_j}s(C)=0.
]
A verificação recupera exatamente a matriz de ligações nula do subenlace Borromeano. Isso constitui uma checagem independente de consistência entre a calibração local 3D, a ordem cíclica dos encontros e os dados topológicos de primeira ordem.

## 4. Resultado

Fica determinado um código de Gauss orientado e assinado para o diagrama Borromeano de três componentes, na convenção explícita acima. A ambiguidade de espelhamento combinatória é resolvida pela regra local de meridianos positivos.

## 5. Limites

Este avanço não acrescenta o eixo fixo (A) ao diagrama. Ainda não existe:
- diagrama de quatro componentes certificado;
- isotopia marcada entre o diagrama Borromeano e o enlace geométrico com eixo;
- identificação do componente knot-strand com (m_1,m_2,m_3);
- apresentação baseada de string link de quatro componentes;
- expansão de Magnus de uma longitude envolvendo o eixo.

Portanto, não calculamos novos invariantes de Milnor envolvendo (A), nem afirmamos ter reconstruído o tipo isotópico completo do enlace quociente.

## Reprodutibilidade

- Script: `scripts/borromean_stage368_signed_gauss_code.py`
- Certificado: `certificados/borromean_stage368_signed_gauss_code.json`
- Workflow: `.github/workflows/borromean-stage368.yml`

**Classificação:** sinais dos seis cruzamentos derivados da regra local 3D e verificados algebricamente; reconstrução de quatro componentes permanece em aberto.

## Verificação CI

A execução [49502294397](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49502294397) terminou com `success`. O certificado assinado foi gerado e relido do branch `main`; os três números de ligação calculados são zero, e a estrutura de rotação selecionada é a máscara 56.
