# Etapa 583-CZ.3-AH.7.337 — decomposição exata da fibra superior

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** AH.7.335 e classe de mutações exaustivamente examinada em AH.7.336.

## 1. Pergunta

A fibra superior de cardinalidade nove é formada apenas pelas coberturas internas levantadas pela fatia externa (J), ou existem representantes adicionais que usam outros índices externos? E qual é a relação exata entre o número de vértices essenciais e a cardinalidade da fibra superior?

## 2. Decomposição para a testemunha AH.7.335

Na testemunha base, (I={1,2,3,4}), (J={5,6}) (máscaras (I=15), (J=48)). As coberturas internas são:
[
mathcal K_J={7,8,9,10,11,12,13,14,15}.
]
As coberturas essenciais são:
[
mathcal E_J={8,9,10,11,12,13,14}.
]
A fibra superior integral é:
[
Phi^{-1}(Z)={55,56,57,58,59,60,61,62,63}.
]
E vale a igualdade de conjuntos:
[
oxed{Phi^{-1}(Z)={Lcup J:Linmathcal K_J}.}
]
Logo a aplicação (Lmapsto Lcup J) é uma bijeção entre coberturas internas e representantes da fibra superior. Não existem representantes superiores adicionais com outra escolha de índices externos.

A cardinalidade nove decompõe-se como:
[
|Phi^{-1}(Z)|=|mathcal K_J|
=|mathcal E_J|+2=7+2.
]
Os dois vértices de fronteira são (L=7) e (L=15), que não pertencem ao conjunto de vértices essenciais segundo a definição de toggling do gerador redundante.

## 3. Extensão à classe local de AH.7.336

O verificador AH.7.337 reexecuta a enumeração completa de 36.051 famílias da vizinhança AH.7.336. Para cada uma das 26 famílias sobreviventes, calcula independentemente:
- a fibra superior completa, por enumeração dos 1024 subconjuntos;
- todas as coberturas internas para o mesmo (I,J);
- os vértices essenciais e os rótulos residuais.

Em todas as 26:
[
|Phi^{-1}(Z)|=|mathcal K_J|=9,
qquad
|mathcal E_J|=7,
]
e:
[
oxed{Phi^{-1}(Z)={Lcup J:Linmathcal K_J}.}
]
Assim, todas as famílias sobreviventes têm exatamente dois vértices de cobertura não essenciais:
[
|mathcal K_Jsetminusmathcal E_J|=2.
]
Nenhuma família sobrevivente tem representantes da fibra superior fora da fatia (J) levantada a partir das coberturas internas.

## 4. Lema estrutural e limite

**Lema de levantamento (condicional).** Para uma família fixa com índices internos (I), fatia externa (J), união superior (Z), e
[
mathcal K_J={Lsubseteq I:igcup_{rin Lcup J}B_r=Z},
]
se toda representação (Ssubseteq{1,ldots,n}) de (Z) satisfaz (Scap Iinmathcal K_J) e (Ssetminus I=J), então:
[
Phi^{-1}(Z)={Lcup J:Linmathcal K_J}
quad	ext{e}quad
|Phi^{-1}(Z)|=|mathcal K_J|.
]
A prova é a bijeção direta: a hipótese fornece que todo representante pertence ao lado direito; toda cobertura (L) produz um representante (Lcup J); a decomposição em índices internos/externos é única.

**Cuidado:** a condição do lema é uma hipótese de saturação da fatia externa. Unicidade de (J) quando todos os índices internos (I) estão presentes, por si só, não implica essa saturação para toda representação de (Z). O verificador AH.7.337 confirma a saturação por enumeração para a testemunha AH.7.335 e para as 26 famílias locais, mas não a prova universalmente.

Portanto, a relação (9=7+2) é certificada na classe finita examinada, não estabelecida para todas as famílias admissíveis. Uma fibra superior de cardinalidade dez continua em aberto fora dessa classe.

## 5. Verificação

Arquivos:
- `scripts/verify_stage583cz3ah7_337_upper_fibre_decomposition.py`
- `scripts/tests/test_stage583cz3ah7_337_upper_fibre_decomposition.py`
- `.github/workflows/verify-stage583cz3ah7-337.yml`

O verificador repete a enumeração de 36.051 mutações, testa os 1.024 subconjuntos em cada família e compara a fibra superior com a elevação da família de coberturas internas. A homologação CI valida a enumeração e as afirmações finitas desta etapa, não uma identidade universal.

## 6. CI e homologação

A execução GitHub Actions [50037513717](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50037513717) concluiu com sucesso. O enumerador de 36.051 famílias e os quatro testes passaram.

**AH.7.337 homologada pela CI.** A homologação cobre a decomposição exata nas 26 famílias da vizinhança local AH.7.336; não promove a hipótese de saturação da fatia externa a teorema universal.
