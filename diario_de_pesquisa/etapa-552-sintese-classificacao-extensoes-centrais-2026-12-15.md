# Etapa 552 — síntese comparativa da classificação das extensões centrais — 15/12/2026

## Objetivo

Consolidar os resultados das etapas 531–551 e verificar se a classificação por isomorfismo abstrato dos grupos fundamentais cobre todos os regimes primitivos da família de cirurgias no nó trevo. Distinguir os casos esférico, euclidiano e hiperbólico, manter explícito o caso excepcional (p=0), e não confundir isomorfismo de grupos com homeomorfismo de variedades.

## 1. Parâmetros e convenções

Para uma inclinação primitiva ((p,q)), com (gcd(p,q)=1), definimos
[
Delta=|p-6q|,qquad P=|p|.
]
O sinal (sin{pm1}) é definido por (p-6q=sDelta). A mudança simultânea ((p,q)mapsto(-p,-q)) não altera a inclinação não orientada nem a classe geométrica.

A etapa 547 demonstrou:
[
gcd(p,q)=1iffgcd(q,Delta)=1,
]
e, se (p=0), a primitividade força (Delta=6) e (q=pm1). Portanto, todos os casos (Delta
e6) têm (P>0).

## 2. Tabela comparativa dos regimes

| Regime | Quociente pela fibra central | Centro do grupo total | Dado que recupera (Delta) |
|---|---|---|---|
| (Delta=1) | trivial | grupo cíclico de ordem (P) | grupo é cíclico; ordem (P) |
| (2leDeltale5) | grupo triangular esférico de ordem (6,12,24,60) | cíclico de ordem (2P) | (|G|/|Z(G)|=6,12,24,60) |
| (Delta=6) | triangular euclidiano (Gamma(2,3,6)) | (mathbb Z) | quociente virtualmente (mathbb Z^2) |
| (Deltage7) | triangular hiperbólico (Gamma(2,3,Delta)) | (mathbb Z) | maior ordem de subgrupo finito não trivial é (Delta) |

As linhas esféricas são finitas; as linhas euclidiana e hiperbólica têm quociente central infinito. O quociente central distingue o caso euclidiano do hiperbólico: o primeiro é cristalográfico e virtualmente (mathbb Z^2), enquanto o segundo é um grupo triangular hiperbólico. No regime hiperbólico, como (Deltage7), a maior ordem de subgrupo finito é exatamente (Delta), pois os estabilizadores cônicos têm ordens (2,3,Delta).

Assim, dentro da família, (Delta) é recuperável abstratamente do grupo total. Uma vez recuperado:
- para (Delta=1), (P=|G|);
- para (2leDeltale5), (P=|Z(G)|/2);
- para (Deltage6) e (p
e0), (P=|G_{m ab}|), pela etapa 526;
- para (p=0), (G_{m ab}congmathbb Z), e a etapa 547 força (Delta=6), (q=pm1).

## 3. Classificação dentro de cada regime

### 3.1 Esférico: (1leDeltale5)

As etapas 531–533 calculam as extensões centrais finitas e os invariantes completos:
[
G_{p/q}cong G_{p'/q'}
iff
(Delta,P)=(Delta',P').
]
Para (Delta=1), os grupos são cíclicos de ordem (P). Para (2leDeltale5), a classe da extensão central é única até automorfismos do núcleo e a razão (|G|/|Z(G)|) recupera (Delta).

### 3.2 Euclidiano: (Delta=6)

A etapa 551 identifica
[
H^2(Gamma_6;mathbb Z)congmathbb Z_6oplusmathbb Z
]
e demonstra que a ação exterior no quociente e a inversão da fibra atuam conjuntamente por sinal. A órbita ({[e],-[e]}) é necessária e suficiente para equivalência das extensões centrais consideradas.

Para (P>0), as inclinações candidatas são
[
q_s=P/6-s,qquad s=pm1,
]
e são primitivas quando (6mid P) e (gcd(P/6-s,6)=1). Os dois sinais são simultaneamente admissíveis exatamente quando (36mid P); nesse caso, as órbitas são distintas. Se apenas um sinal é admissível, há uma única classe para os dados ((6,P)).

Para (p=0), a única inclinação primitiva é (q=pm1), que representa uma única inclinação não orientada e uma única classe ((1,0)). Ela não pertence à família (P>0).

### 3.3 Hiperbólico: (Deltage7)

As etapas 543 e 548–550 demonstram que o centro (mathbb Z) é característico, que (Delta) e (P) são recuperáveis e que a ação dos automorfismos relevantes sobre as classes da extensão é por sinal. A classificação cohomológica fornece a suficiência:
[
G_econg G_{e'}
iff [e']in{[e],-[e]}
]
sob as identificações canônicas da família.

As classes cirúrgicas primitivas são ((1,sP/g)), com (g=gcd(6,Delta)). Quando ambos os sinais são admissíveis, (g=3) ou (6), e as órbitas são distintas. Portanto os dois grupos não são isomorfos.

## 4. Teorema global de classificação da família

Sejam (G_{p/q}) e (G_{p'/q'}) grupos fundamentais de cirurgias primitivas no nó trevo, segundo as convenções de apresentação e orientação fixadas no diário. Então:
[
oxed{
G_{p/q}cong G_{p'/q'}
}
]
se e somente se:
1. (Delta=|p-6q|=Delta'=|p'-6q'|);
2. (P=|p|=|p'|);
3. quando (Deltage6) e (P>0), as classes de extensão correspondem à mesma órbita conjunta por sinal.

Para (1leDeltale5), a terceira condição é automática dentro do par ((Delta,P)). Para (Delta=6,P=0), existe somente a inclinação primitiva não orientada (0/(pm1)). Para (Delta=6,P>0) e (Deltage7), a condição de órbita é exatamente a distinção descrita nas etapas 550 e 551.

A necessidade das condições 1–2 decorre dos invariantes abstratos acima. A necessidade e suficiência da condição 3 decorrem da caracteristicidade do centro, da ação dos automorfismos do quociente e da classificação de extensões centrais por (H^2).

## 5. Auditoria das fronteiras e exceções

- (Delta=0): impossível para inclinação primitiva, pois (p=6q) implicaria (gcd(p,q)=|q|=1), mas então (p=pm6) e a apresentação de cirurgia fica no caso degenerado fora da família de preenchimentos hiperbólicos/esféricos usada nesta classificação. Não o incluir no teorema sem análise topológica própria.
- (Delta=1): grupo cíclico; tratar separadamente para não aplicar a fórmula (2P) do centro.
- (2leDeltale5): quocientes finitos esféricos.
- (Delta=6,p=0): caso euclidiano excepcional, com (q=pm1) e abelianização infinita.
- (Delta=6,p
e0): caso euclidiano com fibra central infinita; usar as classes da etapa 551.
- (Deltage7): caso hiperbólico.

A primeira linha exige correção importante: (Delta=0) não é automaticamente impossível por primitividade. De fato, (p=6q) e (gcd(p,q)=1) força (q=pm1), (p=pm6). Portanto existe uma inclinação primitiva com (Delta=0), que foi excluída da família anterior e requer tratamento próprio. Por essa razão, o teorema global desta etapa é explicitamente restrito a (Deltage1); (Delta=0) permanece fora e em aberto.

## 6. Verificação computacional

O verificador associado:
- enumera inclinações primitivas em uma faixa finita;
- confirma que (p=0) ocorre primitivamente apenas em (Delta=6,q=pm1);
- detecta explicitamente os casos (Delta=0), em vez de descartá-los;
- confirma as congruências e condições de primitividade para (Delta=6);
- verifica a condição de coexistência dos dois sinais (36mid P);
- testa os critérios de sinais hiperbólicos e a disjunção de órbitas para (g=3,6);
- verifica a partição esférico/euclidiano/hiperbólico para (Deltage1).

A rotina é uma auditoria aritmética finita. Os teoremas de cohomologia, Bieberbach, classificação de extensões e caracterização dos centros são argumentos matemáticos independentes e permanecem citados nas etapas de origem.

## 7. Limites e ressalvas

1. O resultado classifica grupos fundamentais abstratos dentro da família de cirurgias e das convenções de apresentação especificadas; não classifica homeomorfismos das variedades.
2. O caso (Delta=0), com a inclinação primitiva representada por ((p,q)=(6,1)) ou ((-6,-1)), exige análise separada e não está coberto pelo teorema.
3. As referências bibliográficas são preliminares e precisam de auditoria editorial antes de qualquer submissão.
4. Não há alegação de originalidade, prioridade ou completude da literatura.
5. A conclusão desta etapa fecha somente a trilha de classificação das extensões; não encerra o estudo de teoria dos nós.

## Conclusão

A trilha das extensões centrais fica consolidada para todos os regimes com (Deltage1): esférico, euclidiano e hiperbólico, incluindo a exceção primitiva (p=0,Delta=6). A classificação global depende de ((Delta,P)) e, nos regimes não esféricos com (P>0), da órbita de sinal da classe cohomológica. O caso (Delta=0) foi identificado como lacuna real e permanece explicitamente fora do teorema, evitando uma falsa afirmação de cobertura total.

## Próxima etapa

Etapa 553: estudar a inclinação primitiva excepcional (Delta=0), determinar a variedade preenchida, seu grupo fundamental e sua posição na classificação global. Somente depois iniciar a auditoria visual e algébrica dos movimentos de Reidemeister, nó trivial, enlace de Hopf e invariantes de Alexander e Jones.

## Homologação

CI aprovada: execução `49621656899`, job `verify` concluído com `success`.
