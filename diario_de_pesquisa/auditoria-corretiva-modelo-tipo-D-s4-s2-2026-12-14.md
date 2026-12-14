# Auditoria corretiva do modelo tipo D: s₄(∞) versus s₂(∞) — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** correção bibliográfica verificada na fonte primária; nenhuma ação graduada do twist foi calculada.

## 1. Resultado da auditoria

A leitura direta de Kotelskiy–Watson–Zibrowius, *Khovanov homology and strong inversions*, estabelece:

- Example 2.2: o tangle T₂ tem componente especial s₄(∞) e componente racional r₁(4).
- Figura 6: a estrutura tipo D exibida é a de s₄ₙ(∞), com n=1 no diagrama, isto é, s₄(∞).
- Figura 7 e Lema 2.5: o cálculo de Floer ilustrado é HF(a(0),s₄(∞)).
- A parametrização por dois arcos pontilhados determina os geradores e os caminhos que codificam diferenciais.
- A bigraduação depende da orientação do tangle; sem orientação, é definida apenas até shift global.

Fonte primária: *Khovanov homology and strong inversions*, Open Book Series 5 (2022), pp. 228–231, Example 2.2, Figuras 6–7 e Lema 2.5, DOI 10.2140/obs.2022.5.10.

## 2. Correção do registro anterior

A entrada intitulada “Modelo algébrico explícito para s₂ e graduação simétrica” continha atribuição incorreta: o exemplo publicado e a figura não eram de s₂, mas de s₄. O arquivo foi corrigido para identificar o objeto publicado como s₄(∞).

Consequentemente, não devemos usar os graus, geradores ou diferenciais daquela figura como se fossem um modelo de s₂. A contagem detalhada dos geradores e a transcrição de todas as setas também não serão reutilizadas sem uma leitura independente da figura original.

## 3. Redução útil para o problema do twist

O alvo da família é s₂ₙ(0). O modelo publicado s₄(∞) corresponde ao caso n=2 após a mudança de inclinação apropriada; ele não resolve o caso n=1.

Com J=[[0,-1],[1,0]] e D₀=[[1,2],[0,1]], a conjugação formal dá JD₀J⁻¹=[[1,0],[-2,1]]. Essa identidade matricial é uma redução de coordenadas, não uma construção da cadeia graduada que representa o mapping class.

Para usar o modelo de s₄(∞), ainda precisamos:
1. fixar a convenção de ação de matrizes na superfície;
2. identificar os arcos parametrizadores e a mudança de inclinação;
3. construir a ação do parabólico conjugado no tipo D;
4. obter uma equivalência explícita e homogênea, ou provar que não existe;
5. calcular o grau da equivalência em um gerador e verificar os demais.

## 4. Conclusões e limites

**Confirmado:** o exemplo T₂ e a Figura 6 fornecem um modelo tipo D de s₄(∞), com normalização simétrica.

**Corrigido:** a identificação anterior com s₂(∞) estava errada.

**Em aberto:** modelo tipo D explícito para s₂(∞); ação graduada do twist sobre s₄ ou s₂; shift absoluto.

A existência de um modelo tipo D graduado para a curva não determina por si só a ação do mapping class nesse modelo. O cálculo da ação continua sendo a etapa matemática central.

## Referência

Kotelskiy, A.; Watson, L.; Zibrowius, C., *Khovanov homology and strong inversions*, Open Book Series 5 (2022), §§2–3, DOI 10.2140/obs.2022.5.10. Texto: https://msp.org/obs/2022/5-1/obs-v5-n1-p10-p.pdf.
