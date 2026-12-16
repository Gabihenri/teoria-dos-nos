# Etapa 583-AZ — auditoria independente da busca C⁷

**Data:** 15/12/2026  
**Objeto auditado:** Etapa 583-AY, execução [49673458490](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49673458490)  
**Código de busca:** `0973ca04d1433e875be296269f8d0b76f1f22959`  
**Certificado agregado:** artefato `16943399481`

## 1. Conferência do certificado publicado

O ZIP do artefato agregado foi baixado novamente. O SHA-256 observado foi:

```
ca0aea85fd3d9f6cb1d9a9d41c8e09baf7c94825f24919b22a5dd4b18e18d302
```

O JSON interno confirma três alvos, 16 shards por alvo, 48 shards no total, 1.258.837 valores de (p) e 1.413.673.951 consultas (c) por alvo. Declara 15.592.192 pares candidatos e zero acertos em cada alvo. O certificado agregado é um resumo; não contém os 48 registros individuais de shard.

## 2. Reconstituição independente dos conjuntos finitos

Uma implementação independente em Python reconstituiu a família de conjugadores reduzidos de comprimento até 3 e os três relatores informados no código:

- 187 conjugadores, incluindo a palavra vazia;
- 1.122 conjugados não triviais distintos antes de acrescentar a identidade;
- (|C|=1.123), contando a identidade;
- (|D_2|=|C C|=1.258.837);
- comprimento máximo em (C): 16;
- comprimento máximo em (D_2): 32.

Os dois cardinalidades centrais coincidem com os metadados usados pela busca. A inclusão da identidade em (C) é intencional no código e foi reproduzida na contagem de (D_2).

## 3. Auditoria algébrica da redução a três blocos (D_2)

Uma palavra em (C^7) pode ser agrupada como
[
w=c,p,r,q,qquad cin C,quad p,r,qin D_2,
]
pois cada um dos três blocos finais é produto de dois elementos de (C). Para cada par ((c,p)), a busca define
[
W_c=c^{-1}w,qquad q=(pr)^{-1}W_c
]
e testa se (qin D_2). Portanto, percorrer todos os (cin C), todos os (pin D_2) e todos os (rin D_2), com consulta exata de pertinência de (q), cobre todas as fatorações em sete fatores do domínio especificado.

## 4. Auditoria da poda por cancelamento

Para palavras reduzidas (p,r), seja (ell) o comprimento máximo de cancelamento entre o sufixo de (p) e o prefixo de (r). Escreva
[
p=u x,qquad r=x^{-1}v,qquad |x|=ell.
]
Então (pr=uv), e a consulta de índice começa pelo prefixo (x^{-1}) de (r). A implementação divide corretamente em dois casos:

1. **(u) não é prefixo de (W_c).** O cancelamento de ((uv)^{-1}W_c) é determinado por (m=operatorname{LCP}(u,W_c)). O limite de comprimento aplicado a (r) é exatamente o necessário para que a palavra resultante possa ter comprimento no máximo 32. O próximo símbolo de (r) é restringido para garantir que (ell) seja o cancelamento máximo, não apenas um cancelamento parcial.
2. **(u) é prefixo de (W_c).** Escrevendo (W_c=uz), o cancelamento adicional é (h=operatorname{LCP}(v,z)). A busca enumera os prefixos (z_{[0,h)}) no índice, exclui o próximo símbolo quando (h<|z|), e aplica o limite (|r|le ell+32-|z|+2h).

Essa decomposição justifica a poda por prefixo e comprimento: nenhum (r) que produza (qin D_2) pode ser descartado pelos limites descritos, desde que o índice contenha todos os prefixos de todos os elementos de (D_2). O código constrói esses prefixos para cada palavra de (D_2).

## 5. Teste diferencial independente do mecanismo de consulta

Foi implementada uma versão independente em Python da consulta indexada e comparada com força bruta sobre universos finitos sintéticos. Em 10.000 instâncias aleatórias, cada uma com palavras reduzidas, conjunto (D), consulta ((p,w)) e comparação do conjunto completo de (r) aceitos, a saída da consulta indexada coincidiu exatamente com a força bruta.

Esse teste é evidência de consistência da lógica de consulta, não substitui uma segunda execução integral dos 4.241.021.853 pares ((c,p)) no domínio real.

## 6. Limites desta auditoria

- Não foi reexecutada independentemente a busca integral de 4,24 bilhões de consultas.
- O JSON agregado não inclui os 48 resultados detalhados; esta auditoria não recalculou a soma dos candidatos shard a shard.
- O teste diferencial foi realizado em domínios sintéticos menores, não sobre o (D_2) completo.
- A validação confirma a redução algorítmica e as cardinalidades, mas não converte a conclusão finita em uma afirmação sobre o fecho normal completo.

## Conclusão

A auditoria independente não encontrou discrepância na construção de (C), na cardinalidade de (D_2), na redução de (C^7) a (C	imes D_2^3), nem na lógica de poda indexada examinada. O resultado de 583-AY permanece **coerente e sustentado para o domínio finito declarado**, mas a força probatória deve ser descrita com precisão: houve uma execução integral certificada, acompanhada agora por auditoria independente da formulação e por testes diferenciais menores — não por uma segunda execução integral independente.

Assim, os três alvos não pertencem a (C^7) para a família (C) de conjugados de raio no máximo 3, conforme a definição operacional deste estudo. Nada aqui decide a pertinência ao fecho normal completo, nem (C^8), nem conjugadores de raio maior.
