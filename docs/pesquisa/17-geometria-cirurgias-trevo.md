# Geometria das cirurgias no trevo: da base orbifold à variedade preenchida

## 1. A distinção essencial

O capítulo 7 calculou a base orbifold dos preenchimentos de Dehn do exterior do trevo positivo. Devemos distinguir a geometria bidimensional da base orbifold da geometria tridimensional da variedade de Seifert preenchida. O sinal da característica de Euler orbifold classifica a primeira, mas não determina sozinho a segunda.

Fixamos uma inclinação primitiva
\[
\alpha=P\mu+Q\lambda,\quad \gcd(P,Q)=1,
\]
e a fibra regular \(f=6\mu+\lambda\). Sua distância é
\[
\Delta=|P-6Q|.
\]

## 2. Base orbifold

Para \(\Delta\geq1\), a base é
\[
B=S^2(2,3,\Delta),
\]
omitindo o cone de ordem 1 quando \(\Delta=1\). Portanto,
\[
\chi_{\rm orb}(B)=\frac12+\frac13+\frac1\Delta-1
=\frac1\Delta-\frac16.
\]
A base é esférica para \(1\leq\Delta\leq5\), euclidiana para \(\Delta=6\) e hiperbólica para \(\Delta\geq7\).

## 3. Euler racional da fibragem

Na convenção registrada no capítulo 7 e nas auditorias das Etapas 557–558,
\[
|e|=\frac{|P|}{6\Delta},\qquad \Delta>0.
\]
Para \(1\leq\Delta\leq5\), temos \(e
e0\): se P fosse zero, a primitividade daria \(|Q|=1\), logo \(\Delta=6\), contradição.

Para \(\Delta=6\), \(e=0\) equivale a \(P=0\), e a primitividade dá \((P,Q)=(0,\pm1)\), a longitude preferida ou sua orientação oposta. Nos demais casos com \(\Delta=6\), \(e
e0\). Para \(\Delta\geq7\), também necessariamente \(e
e0\).

## 4. Geometria tridimensional

Pela classificação geométrica clássica das variedades fechadas orientáveis de Seifert, os pares \((\chi_{\rm orb},e)\) conduzem aos regimes:

| Distância | Base orbifold | Euler racional | Geometria 3D |
|---:|---|---|---|
| \(1\leq\Delta\leq5\) | Esférica | \(e
e0\) | Esférica \(S^3\) |
| \(\Delta=6, P=0\) | Euclidiana | \(e=0\) | Euclidiana \(E^3\) |
| \(\Delta=6, P
e0\) | Euclidiana | \(e
e0\) | Nil |
| \(\Delta\geq7\) | Hiperbólica | \(e
e0\) | \(\widetilde{\mathrm{SL}}_2(\mathbb R)\) |

A base hiperbólica não implica geometria \(\mathbb H^3\) para a variedade total. Aqui a geometria Seifert é \(\widetilde{\mathrm{SL}}_2(\mathbb R)\).

O caso \(\Delta=0\) permanece separado: a inclinação é paralela à fibra e não corresponde a uma base \(S^2(2,3,0)\). O registro da Etapa 557 classifica esse preenchimento como redutível; este capítulo não rederiva essa classificação.

## 5. Exemplos exatos

| \((P,Q)\) | \(\Delta\) | \(\chi_{\rm orb}\) | \(|e|\) | Geometria 3D |
|---:|---:|---:|---:|---|
| \((1,0)\) | 1 | \(5/6\) | \(1/6\) | Esférica |
| \((5,1)\) | 1 | \(5/6\) | \(5/6\) | Esférica |
| \((5,2)\) | 7 | \(-1/42\) | \(5/42\) | \(\widetilde{\mathrm{SL}}_2(\mathbb R)\) |
| \((0,1)\) | 6 | 0 | 0 | Euclidiana |
| \((12,1)\) | 6 | 0 | \(1/3\) | Nil |
| \((6,1)\) | 0 | — | — | Caso paralelo à fibra |

## 6. Diagrama de decisão

```mermaid
flowchart TD
 A["Inclinação primitiva Pμ + Qλ"] --> B["Δ = |P − 6Q|"]
 B --> C{"Δ"}
 C -->|"0"| D["Caso paralelo à fibra; analisar separadamente"]
 C -->|"1 a 5"| E["χorb > 0, e ≠ 0: geometria esférica"]
 C -->|"6"| F{"P = 0?"}
 F -->|"Sim"| G["χorb = 0, e = 0: E³"]
 F -->|"Não"| H["χorb = 0, e ≠ 0: Nil"]
 C -->|"7 ou mais"| I["χorb < 0, e ≠ 0: SL̃₂(R)"]
```

## 7. Verificador exato

O script `simulacoes/geometria_cirurgias_trevo.py` usa inteiros e frações exatas para calcular \(\Delta\), \(\chi_{\rm orb}\), \(|e|\) e a classe geométrica prevista. Verifica a primitividade dos pares e os exemplos da tabela.

O código não demonstra a classificação geométrica geral de Seifert: essa parte é um teorema clássico aplicado. Também não substitui a auditoria das convenções periféricas e dos invariantes de Seifert.

## 8. Estado epistemológico

- **Fórmulas algébricas:** avaliadas exatamente no verificador.
- **Classificação da base:** consequência do sinal de \(\chi_{\rm orb}\).
- **Geometria total:** aplicação da classificação clássica das geometrias de Seifert, usando simultaneamente \(\chi_{\rm orb}\) e \(e\).
- **Caso \(\Delta=0\):** mantido separado conforme o registro interno da Etapa 557.
- **Limite:** execução do código não constitui prova de classificação geométrica.

## Referências

- L. Moser, “Elementary surgery along a torus knot”, *Pacific Journal of Mathematics* 38 (1971), 737–745.
- P. Orlik, *Seifert Manifolds*, Lecture Notes in Mathematics 291, Springer, 1972.
- W. P. Thurston, *Three-Dimensional Geometry and Topology*, Vol. 1, Princeton University Press, 1997.
