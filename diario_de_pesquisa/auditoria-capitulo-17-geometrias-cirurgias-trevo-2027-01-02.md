# Auditoria do Capítulo 17 — geometrias das cirurgias no trevo

**Data:** 02/01/2027  
**Fonte:** docs/pesquisa/17-geometria-cirurgias-trevo.md  
**Classificação:** argumento consistente sob a convenção de Euler racional declarada; referências e compilação pendentes.

## 1. Base orbifold

Para inclinação primitiva (P\mu+Q\lambda), a distância à fibra (6\mu+\lambda) é (\Delta=|P-6Q|). Para (\Delta\geq1), a base é (S^2(2,3,\Delta)), omitindo o cone de ordem 1 quando (\Delta=1), e
(\chi_{orb}=1/\Delta-1/6). Logo é esférica para (1\leq\Delta\leq5), euclidiana para (\Delta=6) e hiperbólica para (\Delta\geq7).

## 2. Euler racional

Sob a convenção adotada no Capítulo 7, ( |e|=|P|/(6\Delta)) para (\Delta>0). Se (P=0) e a inclinação é primitiva, (Q=\pm1), portanto (\Delta=6). Assim (e\ne0) para (1\leq\Delta\leq5) e para (\Delta\geq7); em (\Delta=6), (e=0) precisamente quando (P=0).

## 3. Geometria tridimensional

Aplicando a classificação clássica das geometrias de Seifert:
- base esférica e (e\ne0): geometria esférica;
- base euclidiana e (e=0): geometria euclidiana;
- base euclidiana e (e\ne0): Nil;
- base hiperbólica e (e\ne0): (\widetilde{SL_2(\mathbb R)}).

A ressalva da fonte é essencial: base orbifold hiperbólica não implica geometria (\mathbb H^3) na variedade total. O caso (\Delta=0) é paralelo à fibra e deve permanecer separado; a classificação como redutível é importada do registro anterior, não demonstrada aqui.

## 4. Exemplos recalculados

- (1,0): Δ=1, χ=5/6, |e|=1/6, esférica.
- (5,1): Δ=1, χ=5/6, |e|=5/6, esférica.
- (5,2): Δ=7, χ=−1/42, |e|=5/42, (\widetilde{SL_2(\mathbb R)}).
- (0,1): Δ=6, χ=0, e=0, euclidiana.
- (12,1): Δ=6, χ=0, |e|=1/3, Nil.
- (6,1): Δ=0, caso separado.

Os valores coincidem com a tabela e com a lógica do script existente `simulacoes/geometria_cirurgias_trevo.py`.

## 5. Escopo computacional e decisão

O script usa frações exatas, testa primitividade e confere os exemplos; não prova a classificação geométrica geral. A geometria total é uma aplicação de teorema clássico de Seifert. O argumento está matematicamente consistente sob a convenção de (e) já auditada, mas a referência precisa para a classificação e a coerência das convenções entre capítulos devem ser confirmadas antes da liberação editorial. Conversão LaTeX de trabalho autorizada; compilação e inspeção visual pendentes.
