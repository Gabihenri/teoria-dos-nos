# Etapa 583-CZ.3-AH.7.458-C15 — transgressão de grau um na sequência de Cartan–Leray

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`  
**Verificador:** `verificadores/ah7458_c15_transgressao_grau1.py`

## 1. Objetivo

A AH.7.457-C15 calculou a página E2, mas deixou os diferenciais em aberto. Nesta etapa determinamos o primeiro diferencial potencialmente não nulo que sai da linha (q=1):
[
d_2^{0,1}:E_2^{0,1}=H^1(T^4;mathbb Z)^{C_2}
longrightarrow E_2^{2,0}=H^2(C_2;mathbb Z)congmathbb Z/2.
]

## 2. A classe de extensão

O grupo de Bieberbach é uma extensão
[
1longrightarrow T_ilongrightarrowGamma_i
longrightarrow C_2longrightarrow1.
]
Escolhendo o levantamento (r_i:xmapsto H_ix+a_i/2) do gerador de (C_2), temos
[
r_i^2=a_iin T_i.
]
A classe de extensão é representada por (a_i) em
[
(T_i)^{C_2}/(I+H_i)T_i.
]
Para um covetor integral invariável (lambdain(T_i^*)^{C_2}), a transgressão é o emparelhamento da classe de extensão com (lambda):
[
d_2^{0,1}(lambda)=lambda(a_i)pmod2.
]
A fórmula é independente da escolha do levantamento: substituir (a_i) por (a_i+(I+H_i)b) altera o valor por (2lambda(b)), que é zero módulo 2.

## 3. Bases invariantes e cálculo

Uma base integral de ((T_i^*)^{C_2}=ker(H_i^T-I)), nas coordenadas da AH.7.457, é:

[
egin{array}{c|cc|c}
 & lambda_1&lambda_2&a_i\ hline
M_1&(1,0,1,0)&(0,3,0,1)&(0,0,1,0)\
M_2&(3,0,2,0)&(0,1,0,1)&(0,1,0,0)\
M_3&(3,-1,2,0)&(0,1,0,1)&(0,1,0,0)
end{array}
]

Os valores de transgressão são:
[
egin{array}{c|cc}
 &d_2(lambda_1)&d_2(lambda_2)\ hline
M_1&1&0\
M_2&0&1\
M_3&1&1
end{array}
quad	ext{em }mathbb Z/2.
]
Logo, para cada uma das três variedades, (d_2^{0,1}) é sobrejetivo e tem núcleo livre de posto um. Geradores para os núcleos são, respectivamente,
[
(0,3,0,1),qquad(3,0,2,0),qquad
(3,-1,2,0)+(0,1,0,1).
]

## 4. Consequências rigorosas

A sobrejetividade implica
[
E_3^{2,0}=0,
]
pois (E_2^{2,0}congmathbb Z/2) é atingido por (d_2^{0,1}). Além disso,
[
E_3^{0,1}=ker d_2^{0,1}congmathbb Z.
]
Portanto, uma das duas classes invariantes de grau um do toro não sobrevive como classe de borda (p=0) na sequência espectral; apenas uma combinação integral primitiva permanece em (E_3^{0,1}).

Isto é compatível com (H^1(M_i;mathbb Z)congmathbb Z^2) somente após considerar também o termo (E_infty^{1,0}) e os demais termos/filtrações: a presente etapa não pretende, isoladamente, reconstruir todo (H^1). A conclusão imediata e segura é a descrição do diferencial e dos seus núcleo e imagem.

## 5. Limites

O cálculo acima determina (d_2^{0,1}), mas não todos os diferenciais (d_2^{p,q}), nem os diferenciais posteriores, extensões aditivas ou produtos cup integrais. A sequência é multiplicativa, porém não se extrapola a fórmula em grau um para todos os termos sem verificar compatibilidade e representantes.

**Demonstrado:** a transgressão (d_2^{0,1}) é o emparelhamento com (a_i) módulo 2; é sobrejetiva nos três casos; seu núcleo tem posto dois e índice dois; (E_3^{2,0}=0).

**Em aberto:** demais diferenciais, extensões e anel integral. Não se faz alegação de originalidade ou prioridade.
