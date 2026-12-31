# Etapa 583-CZ.3-AH.7.416 — involução padrão e inversão do gerador em Wh(C_p)

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Pergunta

As etapas 404 e 415 mostraram, para os pares estudados, que os multiplicadores admissíveis (a=2) e (a=-2) produzem a mesma classe de Whitehead. Aqui se identifica o mecanismo algébrico geral que pode explicar essa igualdade, sem confundir uma afirmação sobre o grupo de Whitehead com uma afirmação automática sobre quaisquer mapas celulares.

## 2. Automorfismo induzido

Seja (C_p=langle tmid t^p=1angle). A inversão do gerador,
[
iota:C_plongrightarrow C_p,qquad tlongmapsto t^{-1},
]
induz por functorialidade um automorfismo
[
iota_*:operatorname{Wh}(C_p)longrightarrowoperatorname{Wh}(C_p).
]
No anel de grupo, essa aplicação é precisamente a involução padrão
[
overline{sum_g n_g g}=sum_g n_g g^{-1},
]
e, em matrizes, a involução correspondente é conjugação-transposição.

## 3. Teorema aplicável

Para grupos cíclicos finitos, (operatorname{Wh}(C_p)) é livre de torção. Além disso, a involução padrão em (operatorname{Wh}(G)), para (G) abeliano, é trivial quando (operatorname{Wh}(G)) é livre de torção: cada classe admite representante unitário simétrico. Portanto, para (C_p),
[
oxed{iota_*=operatorname{id}_{operatorname{Wh}(C_p)}}.
]

A afirmação sobre a involução padrão é registrada, por exemplo, no Lema 1.1 de T. Inoue, *The restriction maps from dihedral group to cyclic group*. A ausência de torção de (operatorname{Wh}(C_p)) também é conhecida para grupos cíclicos finitos; para (p) primo ímpar, seu posto é ((p-3)/2).

## 4. Consequência e hipótese necessária

Se duas equivalências celulares (f_+) e (f_-), com grupos fundamentais identificados, estiverem relacionadas de modo que a torção de uma seja a imagem da outra pelo automorfismo induzido (tmapsto t^{-1}), então
[
	au(f_-)=iota_*(	au(f_+))=	au(f_+).
]
Assim, a igualdade das classes é consequência estrutural da trivialidade da involução padrão — **desde que** a relação entre os mapas e as identificações de grupos fundamentais tenha sido estabelecida.

Apenas trocar o rótulo do multiplicador (a) por (-a) não basta, por si só, para concluir que duas construções celulares arbitrárias estejam relacionadas dessa maneira. É necessário controlar as identificações, convenções de orientação, bases e a naturalidade da torção.

## 5. Compatibilidade com os cálculos existentes

Nos casos concretos já registrados:
- (C_7): etapas 403–404, mesma classe para (a=2) e (a=5=-2pmod7);
- (C_{11}): etapas 405–409 e 413–415, mesma classe para (a=2) e (a=9=-2pmod{11});
- (C_{13}): etapas 410–412 e 415, mesma classe para (a=2) e (a=11=-2pmod{13}).

Nas etapas 415, a relação foi verificada de forma ainda mais explícita: os representantes residuais satisfazem
[
F_3^{(-2)}(zeta_p)=zeta_p^k F_3^{(2)}(zeta_p)
]
com (k=7) para (p=11) e (k=9) para (p=13). A potência de (zeta_p) é uma unidade trivial na passagem a (operatorname{Wh}(C_p)). Isso é uma verificação direta adicional para os mapas construídos, não uma substituição da hipótese de naturalidade acima.

## 6. Conclusão e limites

**Resultado teórico:** a involução padrão atua trivialmente em (operatorname{Wh}(C_p)) para grupos cíclicos finitos. Logo, sempre que a troca (aleftrightarrow-a) corresponda efetivamente à aplicação induzida (tmapsto t^{-1}) sobre a torção, as classes coincidem.

**Não demonstrado nesta etapa:** que toda escolha de mapas celulares de lens spaces com multiplicadores opostos esteja automaticamente relacionada por essa operação, independentemente das convenções. Também não se conclui que mapas associados a multiplicadores não relacionados por sinal tenham a mesma torção.

**Próxima lacuna:** formular e provar, no modelo Davis–Kirk usado no repositório, a relação entre os mapas celulares dos multiplicadores (a) e (-a), acompanhando explicitamente as bases e os isomorfismos dos grupos fundamentais. Não se reabrem os cálculos já concluídos em C7, C11 ou C13.
