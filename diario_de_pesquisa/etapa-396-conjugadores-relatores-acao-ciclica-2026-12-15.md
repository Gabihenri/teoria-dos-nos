# Etapa 396 — Conjugadores dos relatores sob a permutação cíclica — 15/12/2026

## Pergunta

Sob a permutação livre \(\sigma(m_1)=m_2\), \(\sigma(m_2)=m_3\), \(\sigma(m_3)=m_1\), quais são as imagens dos relatores de Wirtinger e dos relatores de fecho da apresentação candidata? Elas são conjugadas aos relatores seguintes ou aos seus inversos?

## Método

Implementamos redução livre e redução cíclica em \(F_3\). Para cada par de palavras \(U,V\), o verificador procura um conjugador explícito \(q\) tal que
\[
V=q^{-1}Uq,
\]
ou testa a mesma condição com \(V^{-1}\). Todo conjugador encontrado é verificado por substituição direta nas palavras reduzidas. Não se usa igualdade em grupo quociente nem uma heurística de comprimento.

As entradas são as apresentações certificadas nas Etapas 329 e 373.

## Resultado: apresentação de Wirtinger

As três imagens são literalmente iguais aos relatores seguintes:
\[
\sigma(R_1)=R_2,\qquad
\sigma(R_2)=R_3,\qquad
\sigma(R_3)=R_1.
\]
Em todos os casos, o conjugador é a palavra identidade. As palavras reduzidas foram comparadas termo a termo. Além disso, \(\sigma^3\) fixa cada palavra exatamente.

Logo, a apresentação de Wirtinger é preservada pela permutação cíclica literal dos três meridianos, e o conjunto de relatores é permutado ciclicamente sem necessidade de conjugação.

## Resultado: relatores de fecho da apresentação candidata

Para os relatores \(r_1,r_2,r_3\) derivados do fecho da trança, nenhum dos três pares
\[
\sigma(r_1),r_2;\quad
\sigma(r_2),r_3;\quad
\sigma(r_3),r_1
\]
é conjugado livremente, e tampouco o inverso do relator-alvo é conjugado à imagem. O verificador não encontrou conjugadores; a decisão é exata pelo critério de conjugação em grupo livre via reduções cíclicas.

Isso **não** mostra que a apresentação candidata não tenha uma ação de ordem três. O certificado da Etapa 373 identifica outra ação natural: o automorfismo de Artin \(\gamma\), com \(\gamma^3=\beta\), que induz ordem três após o preenchimento Borromeano. A permutação literal \(\sigma\) das letras não é esse automorfismo, e não deve ser usada como substituta.

## Consequência para a comparação marcada

A parte de Wirtinger da simetria C₃ está agora explícita em palavras livres: \(\sigma\) permuta exatamente os três relatores. Na apresentação candidata, a ação relevante é \(\gamma\), não a permutação literal das letras.

A próxima etapa deve comparar as duas ações no grupo marcado, usando a identificação entre as apresentações e testando se o diagrama de ações comuta, possivelmente até conjugação interna:
\[
\Phi\circ\sigma\quad\text{versus}\quad\gamma\circ\Phi.
\]
A igualdade deve ser testada nos geradores e nas relações, distinguindo igualdade em grupo livre de igualdade no quociente. Não se presume que o diagrama comute.

## Limitações

- Não se concluiu que as duas ações são conjugadas ou equivalentes.
- Não se provou igualdade dos fechos normais das duas apresentações sob a permutação literal.
- Não se compararam nesta etapa os sistemas periféricos.
- O teste negativo para \(\sigma(r_i)\) é apenas um teste de conjugação individual em \(F_3\), não um teste de pertencimento ao fecho normal gerado pelos três relatores.

## Reprodutibilidade

- Script: `scripts/borromean_stage396_cyclic_relator_conjugators.py`.
- Certificado: `certificados/borromean_stage396_cyclic_relator_conjugators.json`.
- Workflow: `.github/workflows/borromean-stage396.yml`.
- CI: execução [49514836163](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49514836163) concluída com `success`.

**Classificação:** identidade exata de permutação dos relatores de Wirtinger; obstrução à conjugação individual sob a permutação literal na apresentação candidata; comparação correta das ações \(\sigma\) e \(\gamma\) ainda em aberto.
