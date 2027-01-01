# AH.7.606-C15 — separação entre suportes, segmentos e componentes de intervalos

**Data:** 01/01/2027

## Objetivo

Separar três níveis combinatórios que não devem ser identificados entre si: classes de suportes de retas, classes de segmentos não orientados e componentes conexas da união dos intervalos enumerados em cada suporte.

## Definições operacionais

1. **Classe de suporte:** classe dos registros cujas retas levantadas coincidem após translação inteira, conforme AH.594–595.
2. **Classe de segmento não orientado:** classe de registros com o mesmo par não ordenado de extremos módulo \(\mathbb Z^4\) a mesma direção primitiva canônica e o mesmo deslocamento levantado a menos de sinal. A orientação do percurso é descartada, mas o par de extremos e a classe de deslocamento (que distingue arcos com diferentes números de voltas) são preservados.
3. **Componente de intervalos:** componente conexa da união finita dos intervalos fechados, alinhados e normalizados sobre um representante do suporte. Intervalos que se tocam são unidos.

## Verificação

O verificador constrói cada nível separadamente, conta as classes e componentes e confirma que cada registro de segmento fica contido em exatamente uma componente de intervalos da sua classe de suporte.

## Limites

A classe de segmento definida aqui é uma identidade de registros finitos por extremos toroidais e direção; não é automaticamente uma aresta celular maximal. As componentes são uniões da família finita de intervalos enumerados, não células globais certificadas do arranjo toroidal. A etapa depende da validade das rotinas AH.594–596 e requer CI.

## Próximo passo

AH.607: auditar se a projeção de cada classe de segmento para a componente de intervalos é compatível com as identificações de fronteira do cubo fundamental e detectar duplicações introduzidas pela colagem.
