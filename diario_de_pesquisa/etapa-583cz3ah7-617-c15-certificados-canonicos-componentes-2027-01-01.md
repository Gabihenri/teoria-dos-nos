# AH.7.617-C15 — certificados canônicos das componentes finitas

**Data:** 01/01/2027  
**Estado:** implementação registrada; homologação condicionada à CI.

## Objetivo

Construir um certificado exato para cada componente da união finita de intervalos de uma classe de suporte, sem depender da âncora usada para alinhar os levantamentos.

## Definição do certificado

Para cada componente, o certificado contém:
- o conjunto ordenado de identificadores dos segmentos participantes;
- os extremos racionais normalizados por translação, subtraindo o menor extremo global da classe;
- os identificadores dos segmentos que testemunham os extremos esquerdo e direito;
- as lacunas racionais normalizadas entre componentes;
- a lista dos intervalos de cada segmento, também normalizada.

O verificador recalcula o certificado usando cada segmento da classe como âncora e exige igualdade exata entre todas as representações.

## Critério de aprovação

A igualdade dos certificados para todas as âncoras alternativas, em cada classe de suporte e modelo finito, constitui a verificação computacional da independência da âncora nesta enumeração.

## Limites

O certificado é canônico apenas relativamente à família finita de segmentos enumerada. Não demonstra completude de todas as retas ou arestas no toro, nem fornece por si só uma decomposição CW global.

## Classificação

**Verificado computacionalmente, condicionado à CI:** construção e invariância dos certificados canônicos no conjunto finito testado.  
**Em aberto:** completude geométrica global da enumeração e identificação com arestas maximalmente imersas no quociente.
