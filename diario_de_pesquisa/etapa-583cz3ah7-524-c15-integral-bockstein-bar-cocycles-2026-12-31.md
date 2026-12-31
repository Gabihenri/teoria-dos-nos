# Etapa 583-CZ.3-AH.7.524-C15 — cociclos globais de Bockstein no complexo bar normalizado

**Data:** 31/12/2026  
**Verificador:** `verificadores/ah7524_c15_integral_bockstein_bar_cocycles.py`  
**Workflow:** [AH.7.524-C15](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53055942579)

## 1. Objetivo

Construir representantes globais de grau dois associados ao Bockstein integral de cada caráter de \(H^1(\Gamma;\mathbb F_2)\), usando o grupo de Bieberbach completo em forma normal. O objetivo é passar da descrição abstrata de \(Sq^1\) a cociclos explícitos no complexo bar, sem confundir esses representantes com uma base de \(H^2\).

## 2. Construção

Seja \(\chi:\Gamma\to\mathbb F_2\) um homomorfismo e \(\widetilde\chi(g)\in\{0,1\}\) seu levantamento inteiro canônico. Defina
\[
 b_\chi(g,h)=
 \frac{\widetilde\chi(g)+\widetilde\chi(h)-\widetilde\chi(gh)}{2}
 \in\mathbb Z.
\]
O numerador é par porque \(\chi\) é homomorfismo. Além disso, a identidade
\[
 2b_\chi(g,h)=\widetilde\chi(g)+\widetilde\chi(h)-\widetilde\chi(gh)
\]
mostra que \(b_\chi\) é o cobordo racional de \(\widetilde\chi/2\). Como \(\delta^2=0\), segue \(\delta b_\chi=0\) como cociclo inteiro. Essa é precisamente a construção cochain-level do Bockstein associado à sequência \(0\to\mathbb Z\xrightarrow{2}\mathbb Z\to\mathbb F_2\to0\).

Para valores binários, verifica-se também
\[
 b_\chi(g,h)\bmod 2=\chi(g)\chi(h).
\]
Assim, a redução módulo dois do Bockstein coincide com o cociclo normalizado \(\chi\smile\chi=Sq^1(\chi)\).

## 3. Verificação e avaliações

O verificador executa a identidade inteira de cociclo em 46.656 triplas determinísticas por caráter, em cada modelo, e compara a redução módulo dois com o produto cup quadrático. A prova geral, contudo, vem da identidade de cobordo acima e da propriedade de homomorfismo dos caracteres; a amostragem é uma auditoria computacional complementar, não a fonte da validade global.

As avaliações nos ciclos UCT-Tor construídos na AH.516 reproduzem:
- M1: \((0,0,1,0)\) e \((0,0,0,1)\);
- M2: \((0,0,1)\);
- M3: \((0,0,1)\).

Logo, os representantes explícitos recuperam a detecção de Frobenius/Sq¹ registrada na AH.521.

## 4. Classificação e limites

**Construído matematicamente:** para cada caráter de grau um, um cociclo inteiro global \(b_\chi\) no complexo bar normalizado; sua redução módulo dois é o cociclo cup-square. A identidade de cociclo é global e algébrica.

**Verificado computacionalmente:** identidade em amostras determinísticas, igualdade com \(\chi\smile\chi\) módulo dois e avaliações nos ciclos Tor explícitos.

**Não obtido:** novos geradores independentes de \(H^2(\Gamma;\mathbb F_2)\) além da imagem de \(Sq^1\); cociclos que representem as direções UCT ainda não detectadas; cálculo completo do quociente cociclos/cobordos.

Esta etapa, portanto, constrói cociclos globais explícitos, mas não resolve a deficiência dimensional observada em AH.522–523. Em particular, não se conclui que esses cociclos gerem todo \(H^2\).

## 5. Situação de Whitehead

Nenhuma conclusão nova sobre a classe de Whitehead em C15 é autorizada por esta construção. A classe permanece não determinada.

## 6. Dependências e fontes internas

AH.514 (caracteres de grau um), AH.516 (ciclos UCT-Tor), AH.521 (detecção de Frobenius), AH.522–523 (auditoria do pareamento restrito).

## 7. Próximo passo

Construir candidatos globais de grau dois que não sejam apenas Bocksteins de caracteres nem produtos de classes de grau um. Para isso, será necessário explorar o modelo de Cartan–Leray e as extensões multiplicativas, produzindo cochains e verificações de cobordos compatíveis com a filtragem espectral.
