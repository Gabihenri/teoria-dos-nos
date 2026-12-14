# Cálculo local da graduação de interseção em \widetilde{Kh}

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** identidade local verificada diretamente na convenção da Seção 6; aplicação ao twist global pendente.

## 1. Convenção correta

Na Seção 6.1 de *Thin links and Conway spheres*, a orientação do campo normal no recobrimento é escolhida de modo oposto à convenção da Seção 4. Por isso, para \(\widetilde{\operatorname{Kh}}\), valem:
\[
\delta(x')-\delta(x)=-2e(\varphi)
\]
(Lema 6.1) e
\[
\delta(\bullet)=\delta(y)-\delta(x)-\frac12+2e(\varphi)
\]
(Lema 6.2).

A fórmula com \(+\frac12-2e(\varphi)\) pertence à convenção da Seção 4 e não deve ser usada para o cálculo de Khovanov na Seção 6.

## 2. Domínio local da Figura 16(b)

Para um domínio básico associado a uma interseção, a fonte descreve um disco de multiplicidade \(+1\) com \(i+3\) cantos convexos. Pela fórmula de Euler measure, nesse caso:
\[
e(\varphi)=\frac{1-i}{4}.
\]
Substituindo no Lema 6.2:
\[
\begin{aligned}
\delta(\bullet)
&=\delta(y)-\delta(x)-\frac12
  +2\left(\frac{1-i}{4}\right)\\
&=\delta(y)-\delta(x)-\frac12+\frac{1-i}{2}\\
&=\boxed{\delta(y)-\delta(x)-\frac{i}{2}}.
\end{aligned}
\]
É exatamente a expressão obtida pelos autores a partir do rótulo do diferencial \(S^i\) ou \(D^{i/2}\).

## 3. O que se pode concluir

A conta local está fechada e serve como verificação independente do sinal. Ela não fornece, sem uma identificação explícita dos geradores, o deslocamento global da componente especial sob \(D\). Para isso, é necessário:
- identificar o par de geradores \((x,y)\) que define cada interseção;
- determinar o domínio de conexão após transportar curva e parametrização;
- somar as medidas de Euler dos domínios básicos, respeitando multiplicidades e cantos;
- verificar também os rótulos dos diferenciais e a graduação quântica.

A medida de Euler é aditiva, e os quadrados puncturados podem ser preenchidos sem contribuição à medida, conforme a prova dos Lemas 6.1–6.4. Isso permite decompor domínios maiores em peças locais, mas não autoriza supor que o domínio transportado seja igual ao original.

## 4. Auditoria de consistência

- Fórmula correta para Khovanov: \(\delta(\bullet)=\delta(y)-\delta(x)-1/2+2e(\varphi)\).
- Domínio básico: \(e=(1-i)/4\).
- Resultado: \(\delta(\bullet)=\delta(y)-\delta(x)-i/2\).
- A fórmula de graduação de HFT da Seção 4 não deve ser misturada com a convenção de Khovanov da Seção 6.
- Nenhuma conclusão de estabilização ou não estabilização de \(\mathbf s_2(0)\) é deduzida aqui.

## 5. Fonte primária

Kotelskiy, A.; Watson, L.; Zibrowius, C. “Thin links and Conway spheres”. *Compositio Mathematica* 160 (2024), Seção 6.1, Lemas 6.1–6.2 e prova após a Figura 16. DOI: https://doi.org/10.1112/S0010437X24007152.
