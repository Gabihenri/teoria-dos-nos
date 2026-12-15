# Etapa 390 — Produtos de conjugados e interação em grau seis — 15/12/2026

## Objetivo
Verificar se produtos de conjugados distintos dos relatores de Wirtinger geram contribuições não aditivas até grau cinco na expansão de Magnus.

## Argumento estrutural
Todos os relatores considerados têm logaritmo de Magnus sem componentes de graus 1 e 2; portanto pertencem à terceira etapa da filtração. A conjugação preserva a filtração, logo quaisquer conjugados também começam em grau pelo menos 3.

Para (u,v\in\gamma_3(F)), temos
[
[u,v]\in[\gamma_3(F),\gamma_3(F)]\subseteq\gamma_6(F).
]
Assim, a fórmula BCH para o produto de dois conjugados mostra que o logaritmo do produto coincide com a soma dos logaritmos até grau 5. A primeira interação cruzada possível é grau 6.

## Verificação exata
O script usa a álgebra associativa truncada em grau 6 sobre os racionais e examina 12 conjugados explícitos: para cada um dos três relatores (R_1,R_2,R_3), o próprio relator e suas conjugações pelos três geradores.

Foram verificadas:
- 48 combinações de pares de conjugados provenientes de relatores distintos;
- 48 produtos correspondentes;
- ausência de termos nos comutadores até grau 5;
- igualdade do termo de grau 6 com o colchete dos termos iniciais de grau 3;
- aditividade do logaritmo dos produtos até grau 5.

Em todos os pares verificados, o comutador começa no grau 6 e a componente de grau 6 coincide com o colchete dos termos iniciais.

## Conclusão limitada
Produtos de conjugados distintos não acrescentam novas interações não aditivas até grau 5: nesse intervalo, seus logaritmos simplesmente se somam. Isso explica por que não se espera que a mera multiplicação de conjugados elimine as três dimensões residuais encontradas nas etapas anteriores.

A conclusão não resolve o problema das syzygies com coeficientes variáveis, nem determina o ideal inicial completo do fecho normal. Também não prova igualdade ou desigualdade dos fechos normais ou dos grupos.

## Reprodutibilidade
O certificado guarda os 48 testes de pares, perfis de grau e conferência da fórmula de grau 6. O workflow Stage 390 executa o script em Python 3.12.
