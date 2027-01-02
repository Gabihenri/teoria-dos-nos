# Cirurgias de Dehn no trevo: fibragem de Seifert, equações e geometria

## 1. Convenções e objeto de estudo

Considere o exterior X = S³ \ int N(K) do trevo destro K = T(2,3). Fixamos a base periférica meridiano–longitude preferida (μ, λ) e uma inclinação primitiva
\[
\alpha=P\mu+Q\lambda,\qquad \gcd(P,Q)=1.
\]
A fibra regular da fibragem de Seifert tem classe periférica, na convenção do trevo destro e da base periférica preferida; essa inclinação é explicitamente identificada por Hanselman, Rasmussen e Watson (2022, p. 951; DOI 10.1112/plms.12473).
\[
f=6\mu+\lambda.
\]
O preenchimento de Dehn X(α) é obtido anexando um toro sólido de modo que seu meridiano seja identificado com α.

A interseção geométrica mínima entre classes primitivas aμ+bλ e cμ+dλ no toro é
\[
\Delta_T((a,b),(c,d))=|ad-bc|.
\]
Em particular, a distância entre a inclinação de cirurgia e a fibra é
\[
\boxed{\Delta=|P-6Q|.}
\]
A primitividade de (P,Q) é indispensável: sem ela, o vetor não representa uma curva simples essencial no toro.

## 2. Equações da base orbifold e do Euler racional

Para Δ≥1, a base orbifold do preenchimento é S²(2,3,Δ), omitindo o cone de ordem 1 quando Δ=1 (Moser, 1971, Proposição 3.1). Sua característica de Euler orbifold é
\[
\boxed{\chi_{\mathrm{orb}}=\frac12+\frac13+\frac1\Delta-1
=\frac1\Delta-\frac16.}
\]
Na convenção de invariantes de Seifert usada no diário,
\[
e=b-\sum_i\frac{\beta_i}{\alpha_i},
\]
a normalização dos invariantes na Etapa 558 e o cotejo de convenções e exceções na Etapa 557 sustentam
\[
\boxed{|e|=\frac{|P|}{6\Delta}}\qquad(\Delta>0).
\]
O sinal de e depende das convenções de orientação e de seção; por isso, a tabela usa |e| quando o sinal não é necessário.

A classificação da geometria total exige considerar conjuntamente χ_orb e e, mediante o teorema de geometrização para variedades de Seifert; esta seção não pretende fornecer essa classificação. O sinal de χ_orb, isoladamente, classifica a geometria da base orbifold, não toda a variedade preenchida.

## 3. Regimes geométricos

| Distância Δ | χ_orb | Tipo da base orbifold | Observação |
|---:|---:|---|---|
| 1 | 5/6 | esférica; o cone de ordem 1 é omitido | A fibra anexada é regular |
| 2 | 1/3 | esférica | Base S²(2,3,2) |
| 3 | 1/6 | esférica | Base S²(2,3,3) |
| 4 | 1/12 | esférica | Base S²(2,3,4) |
| 5 | 1/30 | esférica | Base S²(2,3,5) |
| 6 | 0 | euclidiana | Caso euclidiano |
| ≥7 | <0 | hiperbólica | Base hiperbólica |

O caso Δ=0 deve ser separado: a cirurgia é paralela à fibra e não corresponde a uma base S²(2,3,0). Moser (1971, Proposição 4) identifica, na notação de cirurgia do artigo, a soma conexa L(3,2) # L(2,3) para o trevo K(3,2). A conversão auditada da inclinação do projeto é p_M=Q e q_M=-P; quando Δ=0 e (P,Q) é primitivo, (P,Q)=±(6,1), que corresponde ao caso σ=0 de Moser. A identificação dos fatores deve ser lida com a convenção de orientação de Moser; não se afirma aqui uma identificação orientada adicional. A Etapa 557 registra a redutibilidade.

## 4. Exemplos calculados

Para cada inclinação, calculamos
\[
\Delta=|P-6Q|,\qquad
\chi_{\mathrm{orb}}=\frac1\Delta-\frac16,\qquad
|e|=\frac{|P|}{6\Delta}
\]
quando Δ>0.

| (P,Q) | Δ | χ_orb | |e| | Regime |
|---:|---:|---:|---:|---|
| (1,0) | 1 | 5/6 | 1/6 | esférico |
| (5,1) | 1 | 5/6 | 5/6 | esférico |
| (5,2) | 7 | -1/42 | 5/42 | hiperbólico na base |
| (0,1) | 6 | 0 | 0 | euclidiano na base |
| (6,1) | 0 | não se aplica | não se aplica | paralelo à fibra; caso separado |

Esses exemplos são avaliações exatas das fórmulas, não uma enumeração de todos os preenchimentos.

## 5. Diagrama lógico do preenchimento

```mermaid
flowchart TD
    A["Exterior do trevo X"] --> B["Escolher inclinação primitiva Pμ + Qλ"]
    B --> C["Calcular Δ = |P − 6Q|"]
    C --> D{"Δ"}
    D -->|"0"| E["Preenchimento paralelo à fibra"]
    D -->|"1 a 5"| F["Base orbifold esférica"]
    D -->|"6"| G["Base orbifold euclidiana"]
    D -->|"7 ou mais"| H["Base orbifold hiperbólica"]
    F --> I["Combinar χ_orb e Euler racional e"]
    G --> I
    H --> I
```

## 6. Modelo espacial do trevo

O trevo T(2,3) pode ser parametrizado como uma curva fechada sobre um toro de revolução:
\[
\begin{aligned}
x(t)&=(R+r\cos(3t))\cos(2t),\\
y(t)&=(R+r\cos(3t))\sin(2t),\\
z(t)&=r\sin(3t),
\end{aligned}
\qquad 0\le t\le2\pi,
\]
com R>r>0. A escolha R=2, r=1 produz um embedding regular do toro e permite visualizar o padrão de enrolamento (2,3).

A parametrização é uma representação geométrica do nó toroidal. Ela não é uma simulação de cirurgia de Dehn, não calcula a variedade preenchida e não prova a classificação dos preenchimentos. O script simulacoes/trevo_toroidal_3d.py desenha a curva em 3D, o toro de suporte e uma projeção planar. Pode ser executado localmente:

```bash
python -m pip install numpy matplotlib
python simulacoes/trevo_toroidal_3d.py --output trevo-toroidal-3d.png
```

O gráfico 3D serve para inspecionar a curva e suas projeções. Cruzamentos aparentes na projeção devem ser interpretados com a coordenada de profundidade; a imagem, por si só, não certifica isotopia nem identifica automaticamente os sinais dos cruzamentos.

## 7. O que as equações permitem concluir

- Δ mede a interseção mínima da inclinação de preenchimento com a fibra regular.
- χ_orb determina se a base orbifold é esférica, euclidiana ou hiperbólica.
- e é um dado adicional da fibragem; a geometria total não deve ser inferida apenas do sinal de χ_orb.
- Δ=0 é um regime especial, não um cone de ordem zero.
- A identificação da fibra 6μ+λ depende da convenção periférica e da orientação do trevo destro.

## 8. Estado epistemológico e fontes internas

**Auditado contra literatura:** a fibra regular 6μ+λ, confirmada por Hanselman–Rasmussen–Watson (2022, p. 951), e a conversão das convenções de Moser para a multiplicidade |P-6Q| e o caso redutível Δ=0, conforme a Etapa 557.

**Identidades algébricas:** as fórmulas de χ_orb e |e| são avaliadas exatamente nos exemplos da tabela.

**Visualização computacional:** a parametrização representa o trevo toroidal T(2,3); não é evidência de classificação de cirurgias.

**Dependências internas:** Etapas 518–524, 557 e 558; scripts trefoil_seifert_dehn_audit_stage557.py e trefoil_seifert_central_cross_audit_stage558.py.

## Referências

- L. Moser, “Elementary surgery along a torus knot”, Pacific Journal of Mathematics 38 (1971), no. 3, 737–745. Proposições 3.1 e 4.
- J. Hanselman, J. Rasmussen e L. Watson, “Heegaard Floer homology for manifolds with torus boundary: properties and examples”, Proceedings of the London Mathematical Society 125 (2022), no. 4, 879–967, exemplo do trevo, p. 951, DOI: 10.1112/plms.12473.
- L. Nicolaescu, “Seiberg-Witten invariants of lens spaces”, Canadian Journal of Mathematics 53 (2001), 780–808, DOI: 10.4153/CJM-2001-032-7.
