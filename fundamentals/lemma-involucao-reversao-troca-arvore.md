# Lema da involução de reversão de uma troca de árvore

## Enunciado

Seja (T) uma árvore geradora, (e\in T) uma aresta retida, (f\in T\setminus\{e\}) uma aresta retirada e (g\notin T) uma aresta inserida, com (T'=T-f+g) também árvore geradora. Defina a assinatura de incidência
[
\sigma(e,f,g)=
\bigl(|e\cap f|,|e\cap g|,|f\cap g|,|V(e)\cup V(f)\cup V(g)|\bigr)
=(a,b,c,u).
]
E defina
[
\Delta(T;e,f,g)=m_T(e)-m_{T'}(e).
]

A troca reversa ((T';e,g,f)) é válida e satisfaz:
[
\boxed{\sigma(e,g,f)=(b,a,c,u),\qquad
\Delta(T';e,g,f)=-\Delta(T;e,f,g).}
]

## Demonstração

Como (T'=T-f+g), a aresta (g) pertence a (T'), (f) não pertence a (T'), e
[
T'-g+f=T.
]
Logo a reversão é uma troca válida de árvore geradora, mantendo (e).

A assinatura reversa troca as duas primeiras coordenadas:
[
|e\cap g|=b,\quad |e\cap f|=a,
]
enquanto a interseção (f\cap g) e a união dos extremos permanecem iguais. Portanto (sigma(e,g,f)=(b,a,c,u)).

Por definição,
[
\Delta(T';e,g,f)=m_{T'}(e)-m_T(e)=-\Delta(T;e,f,g).
]
A operação é uma involução: aplicá-la duas vezes retorna à troca inicial. Não há ponto fixo, pois (f\ne g) (uma pertence à árvore inicial e a outra não). (square)

## Consequências para histogramas

Se (H_{a,b,c,u}(d)) é a frequência de variação (d) na classe de assinatura ((a,b,c,u)), então
[
\boxed{H_{b,a,c,u}(d)=H_{a,b,c,u}(-d).}
]
Em particular:
- se (a=b), o histograma da própria classe é simétrico em torno de zero e sua soma assinada é nula;
- se (a\ne b), as classes ((a,b,c,u)) e ((b,a,c,u)) têm o mesmo tamanho e histogramas refletidos.

O número total de trocas direcionadas válidas é par, e cada par reverso contém duas trocas distintas.

## Verificação na instância

A AH.478 identificou oito classes de incidência nas 828.696 trocas válidas. Quatro classes são auto-reversas e duas duplas são trocadas entre si. A AH.479 audita as igualdades dos histogramas e das contagens.

## Escopo

A involução é uma propriedade geral da reversão de trocas de base em árvores geradoras e do funcional de sensibilidade considerado. Não é um invariante de nó ou enlace, nem uma afirmação probabilística.
