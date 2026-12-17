# Diário — primeira formulação do polinômio de Alexander

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo
Iniciar a transição dos invariantes elementares (cruzamentos, writhe e número de enlace) para um invariante algébrico capaz de distinguir certos nós.

## Desenvolvimento
Foi registrada a definição do polinômio de Alexander de um nó por uma matriz de Seifert:
[
\Delta_K(t)=\det(V-tV^T),
]
tomada a menos de unidades (pm t^n) e, para nós, com representante simétrico normalizado por (Delta_K(1)=1).

Dois cálculos de referência foram documentados:
- Nó trivial: superfície disco, grupo (H_1=0), determinante da matriz vazia igual a 1.
- Tréfoil: matriz (V=[[1,0],[-1,1]]), determinante (t^2-t+1), representante simétrico (t^{-1}-1+t).

Como os polinômios diferem, o tréfoil não é o nó trivial.

## Cautelas
A fórmula do determinante não substitui a prova de independência da superfície de Seifert. A demonstração completa das transformações de matrizes permanece pendente. O polinômio de Alexander também não classifica completamente os nós; existem nós não triviais com polinômio igual a 1.

A formulação atual trata de nós, não ainda de enlaces com várias componentes. Não extrapolar diretamente as conclusões para Hopf ou Whitehead sem especificar a versão multivariável ou a normalização usada.

## Arquivos
- `fundamentals/alexander-polynomial-seifert-matrix.md`

## Próximas etapas
1. Auditoria bibliográfica das convenções e do teorema de invariância.
2. Verificação independente da matriz do tréfoil e do determinante.
3. Estudar nós não triviais com polinômio de Alexander igual a 1.
4. Só então avançar para a versão multivariável para enlaces, incluindo exemplos com número de enlace zero.

## Estatuto
Conteúdo clássico e cálculo elementar documentado. Nenhuma alegação de novidade. A CI não foi acionada porque esta etapa é expositiva; será criada verificação computacional quando o conjunto de convenções e exemplos estiver estabilizado.
