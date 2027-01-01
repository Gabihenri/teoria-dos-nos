# AH.7.604-C15 — reversão de orientação e normalização do levantamento

**Data:** 01/01/2027

## Identidade de normalização

Para uma direção primitiva \(d\), usa-se o parâmetro \(s_d(x)=\langle x,d\rangle/\langle d,d\rangle\). A reversão \(d\mapsto-d\) satisfaz \(s_{-d}(x)=-s_d(x)\); portanto, um intervalo fechado \([a,b]\) transforma-se em \([-b,-a]\).

Se a âncora \(p\) é substituída por \(p+w\), com \(w\in\mathbb Z^4\), a translação inteira que alinha um ponto de outro segmento à nova reta-âncora muda por \(-w\), módulo translações paralelas inteiras na direção. A coordenada da âncora muda pela mesma parcela, que se cancela ao subtrair a origem do parâmetro. A identidade explica a invariância da união normalizada, sob a hipótese de que o alinhamento representa corretamente a classe de translações.

## Verificação computacional

O verificador percorre todas as classes finitas e todas as âncoras. Compara as uniões normalizadas para um conjunto de translações inteiras e verifica que a reversão da direção produz exatamente a reflexão dos intervalos \(t\mapsto-t\), com extremos reordenados. Todas as comparações usam frações racionais.

## Limites

A família de translações testada é finita. A identidade algébrica dá a justificativa geral para a normalização, mas a correção global da rotina de alinhamento e a completude da enumeração do 1-esqueleto toroidal continuam sendo questões separadas. A etapa não demonstra completude CW.

## Próximo passo

AH.605: provar e testar a compatibilidade da relação de equivalência de suportes com a inversão da direção e com as classes de segmentos orientados/não orientados.
