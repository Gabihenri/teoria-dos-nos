# Auditoria do Capítulo 10 — triangulação de toro perfurado

**Data:** 02/01/2027  
**Fonte:** `docs/pesquisa/10-malha-triangulada-superficie-genero-um.md`  
**Classificação:** CORRIGIR ANTES DA LIBERAÇÃO EDITORIAL; cálculo combinatório consistente, construção espacial do trevo explicitamente não estabelecida.

## Verificação

O script `simulacoes/malha_toro_perfurado.py` constrói o toro periódico 4×4, dividido em 32 triângulos, e remove o interior de uma face. Os dados declarados são:
[
V=16,quad E=48,quad F=31,quad chi=V-E+F=-1.
]
A face removida deixa três arestas de fronteira. O verificador testa incidências 1/2, conectividade, ciclo de fronteira, orientações opostas nas arestas internas e gênero:
[
b=1,qquad chi=2-2g-bquadLongrightarrowquad g=1.
]
A construção e as contagens são coerentes com um toro perfurado triangulado.

## Ressalva topológica decisiva

A fronteira triangular dessa malha não é o nó trevo. A triangulação estabelece apenas o tipo topológico abstrato de uma superfície compacta, conexa, orientável, de gênero um e uma borda. Não fornece uma realização PL da superfície de Seifert do trevo, nem uma equivalência PL explícita com o ribbon graph do Capítulo 9. A fonte registra corretamente essa limitação; ela deve permanecer no manuscrito.

## Script e apresentação

O código também deixa explícita a limitação da visualização/OBJ. O teste de orientação verifica cancelamento das orientações induzidas em arestas internas. A malha 4×4 tem 16 vértices e 48 arestas antes da remoção; retirar uma face aberta mantém vértices e arestas e reduz F em uma unidade.

## Decisão

Conversão LaTeX de trabalho autorizada, com ressalvas integrais. Não chamar a malha de superfície espacial do trevo. Compilação, inspeção visual, auditoria do OBJ e revisão bibliográfica permanecem pendentes. Sem alegação de originalidade ou prioridade.
