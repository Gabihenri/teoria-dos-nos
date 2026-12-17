# Etapa 583-CZ.3-AH.7.372 — invariância topológica sob refinamentos comuns

**Data:** 17/12/2026  
**Branch:** `research/ah7-372-subdivision-invariance`.

## Pergunta

A escolha mínima (N=\operatorname{lcm}(n,m)) é conveniente, mas não deve ser confundida com uma condição topológica. Testamos se escolhas maiores de (N), ainda múltiplos comuns dos comprimentos das fronteiras, alteram a topologia da superfície colada.

## Lema combinatório

Subdividir uma aresta celular em (r) arestas introduz (r-1) vértices e (r-1) arestas, sem alterar o número de faces. Portanto
[
\Delta V=\Delta E=r-1,\qquad \Delta\chi=0.
]
A subdivisão preserva as componentes de fronteira. Logo preserva (chi), (b) e, para superfícies conexas orientáveis, o gênero obtido de
[
\chi=2-2g-b.
]

Para ciclos de comprimentos (n,m), qualquer (N) múltiplo comum e não inferior a ambos permite a costura. O mínimo continua sendo (operatorname{lcm}(n,m)), mas não é o único refinamento admissível.

## Verificações computacionais

Foram adicionados testes para (N=12,24,36,60):

1. Disco quadrangular + disco triangular: em todos os casos, (chi=2), (b=0), (g=0).
2. Anel + disco triangular, colando a fronteira externa do anel: em todos os casos, (chi=1), (b=1), (g=0).
3. O padrão mínimo por MMC permanece o default.
4. Alvos que não são múltiplos comuns, ou são menores que o mínimo, são rejeitados.

## Conclusão e limites

A evidência algébrica e computacional sustenta invariância dos dados topológicos testados sob refinamento adicional. A etapa **não** prova que as cellulações rotuladas produzidas para valores distintos de (N) sejam literalmente isomorfas. A equivalência apropriada é por subdivisões comuns / homeomorfismo PL, cuja construção explícita de mapas entre as cellulações será objeto de etapa posterior.

Também não reconstrói ainda o mapa ribbon ((D,\alpha,\sigma)) nem associa a costura a um diagrama de nó específico.

## Arquivos

- `scripts/verify_stage583cz3ah7_371_common_boundary_subdivision.py` (extensão com `target_length` opcional).
- `scripts/tests/test_stage583cz3ah7_372_subdivision_invariance.py`.
- `.github/workflows/verify-ah7-372-subdivision-invariance.yml`.

**CI homologada:** execução GitHub Actions `50188169253` concluída com sucesso; verificador AH.7.371 aprovado e 16 testes passaram em 0,15 s. A homologação é computacional e restrita aos casos e invariantes declarados; revisão matemática e integração continuam pendentes.
