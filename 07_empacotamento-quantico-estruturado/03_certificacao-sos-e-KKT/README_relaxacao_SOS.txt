RELAXACAO MOMENTO-SOS DO PROBLEMA K5-{15}

1. O arquivo relaxacao_momentos_sos_K5menosAresta.jl formula o problema diretamente em coordenadas de R3. Portanto rank(G)<=3 e automatico, sem precisar impor determinantes separadamente.
2. O gauge n1=(0,0,1), n5=(u,0,v), u>=0 remove rotacoes/reflexao sem alterar o valor otimo.
3. Execute em Julia apos instalar:
   import Pkg
   Pkg.add(["TSSOS","DynamicPolynomials","JuMP","COSMO"])
4. Execute:
   julia relaxacao_momentos_sos_K5menosAresta.jl
5. Compare lower_bound com a raiz c* de 450c^3-149c^2-248c-49=0 no intervalo (-61/200,-38/125).
6. Se coincidirem e flag=0, preserve data.GramMat e data.moment. A etapa seguinte e reconstruir o dual no campo Q(c), arredondar e verificar a identidade Positivstellensatz exatamente.

Observacao: o script foi validado estruturalmente contra a interface documentada do TSSOS, mas nao foi executado neste ambiente porque Julia/TSSOS nao estao instalados.
