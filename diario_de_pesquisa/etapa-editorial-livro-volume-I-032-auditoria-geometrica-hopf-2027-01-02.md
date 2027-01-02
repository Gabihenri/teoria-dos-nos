# Etapa editorial 032 — correção geométrica das interseções do Hopf

**Data:** 02/01/2027  
**Arquivo:** diagramas/hopf-link.svg

A auditoria de coordenadas detectou que a versão anterior posicionava as lacunas e os traços de sobrepassagem fora das interseções reais das circunferências. A CI Stage 513 não cobria essa geometria.

O SVG foi corrigido com centros (470,270) e (730,270), raio 155; as interseções exatas têm x=600 e y=270 ± sqrt(155²−130²), aproximadamente 185,7 e 354,3. Lacunas e sobrepassagens foram deslocadas para essas posições.

As duas componentes estão orientadas no sentido anti-horário e a ordem over/under é alternada. A verificação independente dos sinais dos cruzamentos e a inspeção visual renderizada continuam pendentes. Portanto, TN-V-003 permanece CORRIGIR; não se transfere a aprovação da CI anterior para o novo conteúdo.
