# Etapa editorial 015 — Reidemeister III com suporte compacto e fronteira fixa

**Data:** 01/01/2027  
**Escopo:** somente Teoria dos Nós / Livro Volume I.  
**Estado:** demonstração analítica registrada; verificador atualizado e CI aprovada (run 53180242000).

## Construção

Partimos do modelo
\[
A(x)=(x,0,1),\quad B(x)=(x,x,0),\quad C_t(x)=(x,-x+t,-1),
\]
e de \(f(z)=z(z-1)/2\), com \(f(1)=f(0)=0\), \(f(-1)=1\).

Escolha uma função suave \(\theta:\mathbb R\to[0,1]\), igual a 0 para argumento ≤0 e igual a 1 para argumento ≥1. Defina
\[
\eta(x)=1-\theta((x^2-1/4)/2),\quad
\rho(y)=1-\theta((y^2-1)/3),\quad
\zeta(z)=1-\theta((z^2-1)/3).
\]
Então eta é 1 em |x|≤1/2 e 0 em |x|≥3/2; rho é 1 em |y|≤1 e 0 em |y|≥2; zeta é 1 em |z|≤1 e 0 em |z|≥2.

O campo
\[
V=\eta(x)\rho(y)\zeta(z)f(z)\,\partial_y
\]
é suave e tem suporte contido em K=[−3/2,3/2]×[−2,2]×[−2,2]. Seu fluxo F_t existe globalmente, é identidade fora de K e fixa a fronteira de K ponto a ponto. No sub-tangle |x|≤1/2, para |t|≤1/4, as trajetórias permanecem em |y|≤3/4; todos os cortes são iguais a 1 e o fluxo é exatamente:
- A fixo, pois f(1)=0;
- B fixo, pois f(0)=0;
- C_0(x) enviado a C_t(x), pois f(−1)=1.

Como o campo é autônomo, F_t^{-1}=F_{−t}. Isso fornece uma isotopia ambiente compactamente suportada e relativa à fronteira do bloco, realizando o movimento III no sub-tangle central. Os cruzamentos projetados seguem x_AB=0, x_AC=t e x_BC=t/2; para t<0 a ordem é AC<BC<AB e para t>0 é AB<BC<AC. A colisão tripla ocorre apenas na projeção crítica t=0; as alturas espaciais continuam distintas.

## Limites

- A prova vale para o modelo normal-form central e o bloco K.
- A correspondência exata com as poligonais do SVG TN-V-008 ainda não foi construída.
- A verificação computacional confere regiões de corte e identidades no sub-tangle; a existência do fluxo suave e sua inversa são justificados analiticamente.
- Não se transfere o resultado a Reidemeister I/II, à colagem C15 ou a Wh(C15).

## Arquivos

- Capítulo: `docs/pesquisa/33-modelo-espacial-explicito-reidemeister-III.md`.
- Verificador: `verificadores/reidemeister_III_spatial_isotopy.py`.
- Workflow: `.github/workflows/reidemeister-iii-spatial-isotopy.yml`; CI compactamente suportada **53180242000**, sucesso.
