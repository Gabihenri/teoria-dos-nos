# Etapa 583-CZ.3-AH.7.525-C15 — não trivialidade e independência das classes de Bockstein

**Data:** 31/12/2026  
**Verificador:** `verificadores/ah7525_c15_bockstein_class_independence.py`  
**Workflow:** [AH.7.525-C15](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53056092416)

## 1. Objetivo

Certificar que as reduções módulo dois dos cociclos globais de Bockstein construídos em AH.524 representam classes não nulas e independentes, usando os ciclos UCT-Tor explícitos de AH.516. Esta etapa acrescenta um certificado de não trivialidade e independência em cohomologia, sem alegar que as classes geram todo o grupo.

## 2. Identidade cochain-level

Para um caráter \(\chi:\Gamma\to\mathbb F_2\), seja \(\widetilde\chi\) seu levantamento binário. O cociclo integral é
\[
b_\chi(g,h)=\frac{\widetilde\chi(g)+\widetilde\chi(h)-\widetilde\chi(gh)}2.
\]
Logo, como cochains inteiras,
\[
2b_\chi=\delta\widetilde\chi.
\]
Assim, a classe integral \([b_\chi]\) é anulada por 2. Sua redução módulo dois é \(\chi\smile\chi\).

## 3. Certificado de não trivialidade

Se \(C\) é um ciclo bar integral módulo dois obtido reduzindo um ciclo de AH.516, a avaliação
\[
\langle [b_\chi]\bmod 2,[C]\rangle
=\sum_{(g,h)} C(g,h)b_\chi(g,h)\pmod2
\]
é invariante sob cobordos. Portanto, uma avaliação não nula prova que a classe cohomológica reduzida não é zero.

As matrizes calculadas foram:
- M1: linhas \((0,0,1,0)\), \((0,0,0,1)\), posto 2;
- M2: linha \((0,0,1)\), posto 1;
- M3: linha \((0,0,1)\), posto 1.

O posto igual ao número de ciclos Tor testados mostra que as classes detectadas por essas avaliações são independentes no subespaço gerado pelos representantes considerados. A não nulidade de cada linha também está certificada.

## 4. Classificação

**Demonstrado por identidade cochain-level:** \(2b_\chi=\delta\widetilde\chi\), portanto cada classe integral de Bockstein tem ordem que divide 2.

**Verificado computacionalmente:** avaliações exatas, matrizes e postos sobre \(\mathbb F_2\), bem como a independência das classes detectadas pelos ciclos listados.

**Consequência cohomológica:** as reduções módulo dois correspondentes são não nulas e independentes, pois emparelham de modo não degenerado com os ciclos explícitos nas coordenadas certificadas.

**Ainda em aberto:** se essas classes, junto das reduções de classes integrais e dos demais cociclos, geram todo \(H^2(\Gamma;\mathbb F_2)\); a construção de representantes para as direções restantes; a identificação completa de cobordos.

## 5. Limites e Whitehead

O certificado usa os ciclos UCT-Tor específicos construídos em AH.516; não prova que esses ciclos constituem uma base completa de \(H_2(\Gamma;\mathbb F_2)\). Não se extrapola o posto das avaliações para uma dimensão global sem esse resultado. A classe de Whitehead em C15 continua não determinada.

## 6. Dependências

AH.500 (UCT), AH.516 (ciclos Tor), AH.521 (Frobenius), AH.524 (cociclos globais de Bockstein).

## 7. Próximo passo

Construir representantes de grau dois provenientes das classes de Cartan–Leray que sobrevivem às diferenciais, e identificar explicitamente quais classes do termo \(E_\infty\) correspondem a cociclos globais independentes das classes de Bockstein.
