# Etapa 583-CZ.3-AH.7.415 — segundo multiplicador admissível e invariância da classe em C11 e C13

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Enumeração completa dos multiplicadores

Para os mapas fixados nas etapas 405 e 410, a condição de Davis–Kirk é (q'a^2\equiv1\pmod p).

- C11, (q'=3): (3a^2\equiv1\pmod{11}), isto é, (a^2\equiv4\pmod{11}). As únicas soluções são (a=2,9=-2\pmod{11}).
- C13, (q'=10): (10a^2\equiv1\pmod{13}), isto é, (a^2\equiv4\pmod{13}). As únicas soluções são (a=2,11=-2\pmod{13}).

A enumeração é completa porque cada congruência reduz a (a^2=4) em um corpo primo ímpar, cujas únicas raízes são (2) e (-2).

## 2. Segundo mapa em C11

Para (a=9), mantendo (r'=4), uma solução integral é
[
F_1^{(9)}=1+t+t^4+t^5+t^8.
]
Tomando augmentação 1, a solução residual usada é
[
F_3^{(9)}=t-t^3+t^5+t^8-t^{10}.
]
As verificações exatas em (R=\mathbb Z[t]/(t^{11}-1)) são
[
(t^4-1)F_1^{(9)}=t^9-1,
\qquad
(t-1)F_3^{(9)}=(t^9-1)F_1^{(9)}.
]
A augmentação de (F_3^{(9)}) é 1, e um inverso integral é
[
(F_3^{(9)})^{-1}
=t^{10}-t^9+t^8-t^7+t^6+t^3-t^2+t-1.
]
No anel ciclotômico,
[
F_3^{(9)}(\zeta_{11})=\zeta_{11}^{7}F_3^{(2)}(\zeta_{11}).
]
Como a raiz da unidade representa classe trivial em (operatorname{Wh}(C_{11})), os dois mapas produzem a mesma classe de Whitehead. Portanto, as coordenadas permanecem ((2,1,1,1)) na base α da etapa 413, ou ((-2,0,1,0)) na base circular.

## 3. Segundo mapa em C13

Para (a=11), mantendo (r'=4), uma solução integral é
[
F_1^{(11)}=1+t^3+t^4+t^7+t^8+t^{12}.
]
Uma solução residual de augmentação 1 é
[
F_3^{(11)}=1-t^2+t^4-t^6+t^8+t^9-t^{11}.
]
Em (R=\mathbb Z[t]/(t^{13}-1)), verificam-se
[
(t^4-1)F_1^{(11)}=t^{11}-1,
\qquad
(t-1)F_3^{(11)}=(t^{11}-1)F_1^{(11)}.
]
A augmentação é 1, e um inverso integral é
[
(F_3^{(11)})^{-1}
=t^{12}-t^{11}+t^{10}-t^9+t^8-t^7+t^6+t^3-t^2+t-1.
]
No anel ciclotômico,
[
F_3^{(11)}(\zeta_{13})=\zeta_{13}^{9}F_3^{(2)}(\zeta_{13}).
]
Logo a classe de Whitehead coincide com a do multiplicador (a=2). As coordenadas permanecem ((2,1,1,1,1)) na base α da etapa 412, ou ((-2,0,1,0,0)) na base circular.

## 4. Verificação computacional exata

Os verificadores `simulacoes/torcao_whitehead_lens_11.py` e `simulacoes/torcao_whitehead_lens_13.py` receberam blocos adicionais para:
- testar a congruência do segundo multiplicador;
- conferir as duas equações não triviais de cadeia;
- conferir augmentação e inverso integral de (F_3);
- verificar a identidade ciclotômica que relaciona os dois (F_3) por uma potência de (t).

As identidades foram derivadas e reduzidas exatamente durante esta etapa. Os scripts foram atualizados, mas não se declara execução integral dos arquivos nem CI remota.

## 5. Conclusão e limites

Para os dois pares específicos, os únicos multiplicadores admissíveis são (a=\pm2), e os mapas construídos para (a=2) e (a=-2) têm a mesma classe de Whitehead. A igualdade não decorre apenas de coincidência numérica de coordenadas: os representantes residuais diferem por uma raiz da unidade no anel ciclotômico.

Isso fecha a dependência entre os dois multiplicadores admissíveis examinados para C11 e C13. Não prova independência sob todas as escolhas de mapa celular, nem estabelece fórmula geral para todos os espaços lens ou todos os primos.
