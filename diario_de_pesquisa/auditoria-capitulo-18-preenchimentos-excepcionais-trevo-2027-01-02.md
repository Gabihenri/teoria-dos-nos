# Auditoria do Capítulo 18 — preenchimentos excepcionais do trevo

**Data:** 02/01/2027  
**Fonte:** `docs/pesquisa/18-preenchimentos-excepcionais-trevo.md`  
**Estado:** CORRIGIR antes de liberação editorial; conversão de trabalho pode prosseguir com ressalvas.

## Achados

1. **Critério lens:** a condição \(|P-6Q|=1\) e a identificação \(L(P,9Q)\) são atribuídas a Moser, mas a fonte deve explicitar de forma inequívoca as convenções de orientação e normalização de \(L(p,q)\). O texto já contém ressalva de orientação; manter essa cautela e não promover a identificação a equivalência orientada.
2. **Caso paralelo:** para \(\Delta=0\), primitividade implica \((P,Q)=\pm(6,1)\). A soma conexa indicada é compatível com a classificação clássica de Moser, mas as equivalências dos fatores lens devem permanecer qualificadas “até orientação”.
3. **Grupo fundamental:** a relação periférica \(\mu^P\lambda^Q=1\), com \(\lambda=\mu^{-6}z\), resulta em \(\mu^{P-6Q}z^Q=1\). A apresentação exibida na fonte contém erro tipográfico grave: `bmid` deve ser `b\mid` (ou a notação explícita `a^2=b^3\)). Corrigir antes da conversão final.
4. **Homologia:** \(H_1\cong\mathbb Z/|P|\) para \(P\ne0\), e \(H_1\cong\mathbb Z\) para \(P=0\), segue da longitude nula em homologia e da relação de preenchimento. A homologia cíclica não é critério suficiente para identificar um espaço lens.
5. **Código:** `simulacoes/preenchimentos_excepcionais_trevo.py` usa aritmética inteira, testa primitividade, Δ, o critério atribuído a Moser e a ordem de H1 nos exemplos. Não prova o teorema de Moser nem homeomorfismos.
6. **Referências:** Moser (1971) é a referência central. A fórmula de parâmetro lens deve ser conferida diretamente contra a convenção da publicação antes de fixar a forma final. Lickorish e Rolfsen requerem localizadores específicos para as afirmações gerais.

## Exemplos

- 5/1: Δ=1, parâmetro declarado L(5,9), H1=Z/5.
- 7/1: Δ=1, parâmetro declarado L(7,9), H1=Z/7.
- 1/0: Δ=1, S3, H1 trivial.
- 6/1: Δ=0, soma conexa indicada, H1=Z/6.
- 0/1: Δ=6, H1=Z; não é lens pelo critério de Moser.

## Decisão

A álgebra da apresentação e o cálculo homológico estão consistentes com as convenções dos capítulos 16–17. A notação da apresentação foi sinalizada para correção. A identificação lens e as convenções de orientação permanecem dependentes da conferência bibliográfica primária. Não declarar homologação integral, prova computacional ou inspeção visual.
