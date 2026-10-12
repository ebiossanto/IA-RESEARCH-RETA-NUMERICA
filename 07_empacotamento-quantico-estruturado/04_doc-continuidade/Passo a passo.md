# **Preparação comum às cinco rotas**

Antes de separar os métodos, convém fixar uma instância inicial:

q=4950,q=\\frac{49}{50},q=5049​,

e definir c∗c\_\*c∗​ como a única raiz no intervalo

−61200\<c∗\<−38125-\\frac{61}{200}\<c\_\*\<-\\frac{38}{125}−20061​\<c∗​\<−12538​

de

450c3−149c2−248c−49=0.450c^3-149c^2-248c-49=0.450c3−149c2−248c−49=0.

O objetivo inicial é provar a afirmação semialgébrica:

copt(49/50)≥c∗.\\boxed{c\_{\\mathrm{opt}}(49/50)\\ge c\_\*}.copt​(49/50)≥c∗​​.

Depois de fechar uma instância, tenta-se generalizar para um intervalo de qqq.

## **0.1 Fixar a parametrização tridimensional**

Use:

n1=(0,0,1),n5=(u,0,v),n\_1=(0,0,1), \\qquad n\_5=(u,0,v),n1​=(0,0,1),n5​=(u,0,v),

com

u≥0,u2+v2=1.u\\ge0, \\qquad u^2+v^2=1.u≥0,u2+v2=1.

Escreva:

ni=(xi,yi,zi),i=2,3,4,n\_i=(x\_i,y\_i,z\_i),\\qquad i=2,3,4,ni​=(xi​,yi​,zi​),i=2,3,4,

com

xi2+yi2+zi2=1.x\_i^2+y\_i^2+z\_i^2=1.xi2​+yi2​+zi2​=1.

As variáveis são:

x2,y2,z2,x3,y3,z3,x4,y4,z4,u,v,c.x\_2,y\_2,z\_2,x\_3,y\_3,z\_3,x\_4,y\_4,z\_4,u,v,c.x2​,y2​,z2​,x3​,y3​,z3​,x4​,y4​,z4​,u,v,c.

## **0.2 Definir os polinômios**

Igualdades:

hi=xi2+yi2+zi2−1=0,i=2,3,4,h\_i=x\_i^2+y\_i^2+z\_i^2-1=0, \\qquad i=2,3,4,hi​=xi2​+yi2​+zi2​−1=0,i=2,3,4, h5=u2+v2−1=0.h\_5=u^2+v^2-1=0.h5​=u2+v2−1=0.

Desigualdade excepcional:

g15=q−v≥0.g\_{15}=q-v\\ge0.g15​=q−v≥0.

Fixação de reflexão:

gu=u≥0.g\_u=u\\ge0.gu​=u≥0.

Para cada uma das nove arestas locais:

gij=c−ni⋅nj≥0.g\_{ij}=c-n\_i\\cdot n\_j\\ge0.gij​=c−ni​⋅nj​≥0.

Caixas redundantes:

1−c≥0,1+c≥0,1-c\\ge0,\\qquad 1+c\\ge0,1−c≥0,1+c≥0,

e, se necessário,

1−xk2≥01-x\_k^2\\ge01−xk2​≥0

para cada coordenada. Essas restrições redundantes ajudam a tornar o módulo quadrático arquimediano.

## **0.3 Manter dois objetivos distintos**

Há duas formulações equivalentes, mas computacionalmente diferentes.

### **Formulação de otimização**

min⁡c\\min cminc

sobre o conjunto descrito acima.

### **Formulação de inviabilidade**

Adicionar

c∗−c−ε≥0c\_\*-c-\\varepsilon\\ge0c∗​−c−ε≥0

e provar que o conjunto é vazio. Para uma prova exata de c≥c∗c\\ge c\_\*c≥c∗​, o ideal é trabalhar diretamente com c∗−c\>0c\_\*-c\>0c∗​−c\>0 ou procurar uma identidade para c−c∗c-c\_\*c−c∗​.

---

# **1\. Provar diretamente a desigualdade polinomial cúbica**

A meta é demonstrar:

P(c,q)=9c3−(q+2)c2−(2q+3)c−q≥0P(c,q) \= 9c^3-(q+2)c^2-(2q+3)c-q \\ge0P(c,q)=9c3−(q+2)c2−(2q+3)c−q≥0

para toda configuração admissível no ramo relevante.

## **1.1 Verificar o sentido do polinômio**

Antes de qualquer prova:

1. isole todas as raízes reais de P(⋅,q)P(\\cdot,q)P(⋅,q);  
2. determine o sinal de P(c,q)P(c,q)P(c,q) em cada intervalo;  
3. confirme que, no domínio relevante c≥−1/3c\\ge-1/3c≥−1/3,

P(c,q)≥0  ⟺  c≥c∗(q),P(c,q)\\ge0 \\iff c\\ge c\_\*(q),P(c,q)≥0⟺c≥c∗​(q),

ao menos no intervalo de qqq estudado; 4\. execute essa verificação com sequências de Sturm, não apenas graficamente.

## **1.2 Saturar a restrição excepcional**

Tente provar primeiro que qualquer minimizador global satisfaz

n1⋅n5=q.n\_1\\cdot n\_5=q.n1​⋅n5​=q.

Passos:

1. suponha n1⋅n5\<qn\_1\\cdot n\_5\<qn1​⋅n5​\<q;  
2. descreva o cone tangente às quatro esferas;  
3. procure uma perturbação dos extremos que reduza o maior produto interno local;  
4. trate separadamente os casos em que algumas arestas locais estão ativas;  
5. se a perturbação existir em todos os casos não degenerados, conclua que a restrição excepcional deve saturar;  
6. liste os casos degenerados em que a perturbação falha e encaminhe-os para análise KKT.

Essa etapa reduziria s=n1⋅n5s=n\_1\\cdot n\_5s=n1​⋅n5​ ao parâmetro fixo qqq.

## **1.3 Usar a decomposição bissector-antissimétrica**

Com

n1=ae+bf,n5=ae−bf,n\_1=a e+b f,\\qquad n\_5=a e-b f,n1​=ae+bf,n5​=ae−bf,

onde

a2=1+q2,b2=1−q2,a^2=\\frac{1+q}{2}, \\qquad b^2=\\frac{1-q}{2},a2=21+q​,b2=21−q​,

escreva:

ni=uie+vif+wig.n\_i=u\_i e+v\_i f+w\_i g.ni​=ui​e+vi​f+wi​g.

As restrições dos extremos são:

aui+b∣vi∣≤c.a u\_i+b|v\_i|\\le c.aui​+b∣vi​∣≤c.

Agora:

1. divida o domínio segundo os sinais de v2,v3,v4v\_2,v\_3,v\_4v2​,v3​,v4​;  
2. por simetria f↦−ff\\mapsto-ff↦−f, fixe um dos sinais;  
3. restarão no máximo quatro tipos de padrões de sinais, antes de permutar 2,3,42,3,42,3,4;  
4. em cada padrão, elimine os valores absolutos;  
5. use

ui2+vi2+wi2=1u\_i^2+v\_i^2+w\_i^2=1ui2​+vi2​+wi2​=1

para limitar wiwjw\_iw\_jwi​wj​; 6\. combine com

uiuj+vivj+wiwj≤c.u\_iu\_j+v\_iv\_j+w\_iw\_j\\le c.ui​uj​+vi​vj​+wi​wj​≤c.

O objetivo é derivar uma desigualdade somente em ccc e qqq.

## **1.4 Procurar uma desigualdade agregada mais forte**

O argumento com Y=n2+n3+n4Y=n\_2+n\_3+n\_4Y=n2​+n3​+n4​ é insuficiente. Deve-se preservar pelo menos três invariantes:

U=u2+u3+u4,U=u\_2+u\_3+u\_4,U=u2​+u3​+u4​, V+=∣v2∣+∣v3∣+∣v4∣,V\_+=|v\_2|+|v\_3|+|v\_4|,V+​=∣v2​∣+∣v3​∣+∣v4​∣, W2=(w2+w3+w4)2.W^2=(w\_2+w\_3+w\_4)^2.W2=(w2​+w3​+w4​)2.

Também devem ser mantidos os termos quadráticos:

Su=∑ui2,Sv=∑vi2,Sw=∑wi2.S\_u=\\sum u\_i^2,\\qquad S\_v=\\sum v\_i^2,\\qquad S\_w=\\sum w\_i^2.Su​=∑ui2​,Sv​=∑vi2​,Sw​=∑wi2​.

Passos:

1. somar as seis restrições dos extremos:

3aU+bV+≤6c;3aU+bV\_+\\le 6c;3aU+bV+​≤6c;

1. somar as três restrições mútuas;  
2. expressar essa soma por U2,V2,W2U^2,V^2,W^2U2,V2,W2 e Su,Sv,SwS\_u,S\_v,S\_wSu​,Sv​,Sw​;  
3. usar

Su+Sv+Sw=3;S\_u+S\_v+S\_w=3;Su​+Sv​+Sw​=3;

1. otimizar analiticamente sobre os invariantes auxiliares;  
2. eliminar U,V,Su,Sv,SwU,V,S\_u,S\_v,S\_wU,V,Su​,Sv​,Sw​ por resultantes ou programação SOS simbólica;  
3. verificar se o polinômio restante contém P(c,q)P(c,q)P(c,q) como fator.

## **1.5 Procurar um determinante ou combinação de menores**

Outra rota é construir uma combinação não negativa de menores principais.

1. escreva os 25 menores 4×44\\times44×4 de uma matriz de Gram genérica;  
2. imponha que todos sejam zero em posto três;  
3. introduza as folgas:

sij=c−Gij≥0,s15=q−G15≥0;s\_{ij}=c-G\_{ij}\\ge0, \\qquad s\_{15}=q-G\_{15}\\ge0;sij​=c−Gij​≥0,s15​=q−G15​≥0;

1. substitua:

Gij=c−sij,G15=q−s15;G\_{ij}=c-s\_{ij}, \\qquad G\_{15}=q-s\_{15};Gij​=c−sij​,G15​=q−s15​;

1. reduza os menores no ideal determinantal;  
2. procure uma identidade:

P(c,q)=∑αAα(c,q,s)sα+∑rBrMr,P(c,q) \= \\sum\_\\alpha A\_\\alpha(c,q,s)s^\\alpha \+\\sum\_r B\_r M\_r,P(c,q)=α∑​Aα​(c,q,s)sα+r∑​Br​Mr​,

em que MrM\_rMr​ são menores 4×44\\times44×4 e os coeficientes relevantes têm sinal conhecido; 7\. tente primeiro identidades de grau baixo e invariantes pelo grupo S3×C2S\_3\\times C\_2S3​×C2​; 8\. se uma identidade surgir numericamente, racionalize-a e verifique-a simbolicamente.

## **1.6 Critério de conclusão**

A rota estará completa somente quando houver uma derivação válida para toda configuração admissível, não apenas para a família estruturada.

---

# **2\. Encontrar uma identidade Positivstellensatz em Q(c∗)\\mathbb Q(c\_\*)Q(c∗​)**

A hierarquia momento-SOS converte o problema polinomial global em SDPs de ordem crescente. A relaxação é chamada exata quando resolve o problema polinomial global em uma ordem finita. [\[arxiv.org\]](https://arxiv.org/abs/2310.17229)

## **2.1 Construir o corpo algébrico**

Para q=49/50q=49/50q=49/50, defina:

K=Q(α),K=\\mathbb Q(\\alpha),K=Q(α),

onde α=c∗\\alpha=c\_\*α=c∗​ satisfaz

450α3−149α2−248α−49=0.450\\alpha^3-149\\alpha^2-248\\alpha-49=0.450α3−149α2−248α−49=0.

Use a base:

1,α,α2.1,\\alpha,\\alpha^2.1,α,α2.

Todo coeficiente exato deve ser representado como:

r0+r1α+r2α2,ri∈Q.r\_0+r\_1\\alpha+r\_2\\alpha^2, \\qquad r\_i\\in\\mathbb Q.r0​+r1​α+r2​α2,ri​∈Q.

## **2.2 Escolher a forma do certificado**

Procure:

c−α=σ0+σuu+σ15(q−v)+∑ij∈Eσij(c−ni⋅nj)+σ+(1+c)+σ−(1−c)+∑k=24τk(∥nk∥2−1)+τ5(u2+v2−1).\\begin{aligned} c-\\alpha={}& \\sigma\_0 \+\\sigma\_u u \+\\sigma\_{15}(q-v)\\\\ &+\\sum\_{ij\\in E}\\sigma\_{ij}(c-n\_i\\cdot n\_j)\\\\ &+\\sigma\_+(1+c) \+\\sigma\_-(1-c)\\\\ &+\\sum\_{k=2}^4\\tau\_k(\\|n\_k\\|^2-1) \+\\tau\_5(u^2+v^2-1). \\end{aligned}c−α=​σ0​+σu​u+σ15​(q−v)+ij∈E∑​σij​(c−ni​⋅nj​)+σ+​(1+c)+σ−​(1−c)+k=2∑4​τk​(∥nk​∥2−1)+τ5​(u2+v2−1).​

Condições:

* σ0,σu,σ15,σij,σ±\\sigma\_0,\\sigma\_u,\\sigma\_{15},\\sigma\_{ij},\\sigma\_\\pmσ0​,σu​,σ15​,σij​,σ±​ são SOS;  
* τk\\tau\_kτk​ são polinômios livres;  
* os graus respeitam a ordem escolhida.

## **2.3 Começar com uma instância estritamente positiva**

Como c−αc-\\alphac−α zera no minimizador, o SDP dual ficará na fronteira. Para descoberta numérica:

1. escolha um racional pequeno δ\>0\\delta\>0δ\>0;  
2. procure inicialmente um certificado de

c−α+δ≥0;c-\\alpha+\\delta\\ge0;c−α+δ≥0;

1. resolva-o em alta precisão;  
2. diminua δ\\deltaδ progressivamente;  
3. acompanhe os autovalores dos blocos de Gram;  
4. identifique o núcleo que emerge quando δ→0\\delta\\to0δ→0.

Essa continuação ajuda a reconhecer a face ótima.

## **2.4 Explorar simetrias sem simetrizar a configuração**

É legítimo simetrizar o certificado, mesmo que não seja legítimo simetrizar uma solução de posto três.

1. faça o grupo S3×C2S\_3\\times C\_2S3​×C2​ agir nos polinômios;  
2. decomponha o espaço de monômios em componentes invariantes;  
3. restrinja os multiplicadores SOS a blocos adaptados à simetria;  
4. mantenha as variáveis geométricas completas;  
5. reduza o tamanho das matrizes de Gram sem assumir que o minimizador é simétrico.

## **2.5 Escolher ordens crescentes**

Execute:

1. ordem 2;  
2. ordem 3;  
3. ordem 4;  
4. ordens superiores somente se necessário.

Em cada ordem, registre:

* valor dual;  
* valor primal;  
* gap;  
* posto numérico de cada bloco;  
* menor autovalor positivo;  
* dimensão do núcleo;  
* resíduo das identidades polinomiais.

## **2.6 Reconhecer o campo**

A partir dos blocos numéricos:

1. calcule bases numéricas dos núcleos;  
2. coloque-as em forma escalonada reduzida;  
3. expresse cada entrada numericamente na base 1,α,α21,\\alpha,\\alpha^21,α,α2;  
4. use PSLQ ou LLL;  
5. rejeite reconhecimentos que não permaneçam estáveis quando a precisão aumenta;  
6. confirme que as relações reconstruídas anulam os blocos com resíduo muito menor que a precisão de trabalho.

## **2.7 Arredondar as matrizes de Gram**

Para cada bloco SOS:

1. identifique seu núcleo exato;  
2. construa uma mudança de base que separe núcleo e complemento;  
3. arredonde somente o bloco positivo definido reduzido;  
4. projete as entradas arredondadas sobre as equações de correspondência de coeficientes;  
5. reconstrua a matriz completa;  
6. verifique positividade semidefinida exatamente.

Um resíduo numérico do solver não constitui prova. Ferramentas de replay exato existem justamente para recomputar obrigações de prova em aritmética racional ou algébrica. [\[github.com\]](https://github.com/dan-sik/CertSDP.jl)

## **2.8 Verificar a identidade final**

1. expanda cada SOS;  
2. multiplique pelos geradores correspondentes;  
3. some os termos do ideal;  
4. reduza todos os coeficientes pelo polinômio mínimo de α\\alphaα;  
5. verifique que todos os coeficientes da diferença são zero;  
6. verifique PSD dos blocos por LDLTLDL^\\mathsf TLDLT, menores ou isolamento algébrico;  
7. salve a identidade e as matrizes em formato de dados, não somente como log do solver.

## **2.9 Critério de conclusão**

A conclusão será:

copt(49/50)≥α.c\_{\\mathrm{opt}}(49/50)\\ge\\alpha.copt​(49/50)≥α.

Com a construção primal já certificada:

copt(49/50)=α.c\_{\\mathrm{opt}}(49/50)=\\alpha.copt​(49/50)=α.

# **3\. Executar e arredondar uma relaxação momento-SOS**

## **3.1 Executar a formulação coordenada**

Use o arquivo:

Plain Text  
1  
relaxacao\_momentos\_sos\_K5menosAresta.jl  
Mostrar mais linhas

A parametrização em R3\\mathbb R^3R3 incorpora automaticamente:

G⪰0,rank⁡(G)≤3.G\\succeq0,\\qquad \\operatorname{rank}(G)\\le3.G⪰0,rank(G)≤3.

## **3.2 Resolver inicialmente em precisão moderada**

Objetivos:

1. verificar se o modelo está correto;  
2. estimar a ordem necessária;  
3. identificar problemas de escala;  
4. comparar o limite SOS com c∗c\_\*c∗​;  
5. confirmar se a solução extraída reproduz o padrão de sete contatos.

Não tente arredondar ainda.

## **3.3 Reescalar o modelo**

1. mantenha todas as variáveis em \[−1,1\]\[-1,1\]\[−1,1\];  
2. normalize os coeficientes das restrições;  
3. remova restrições redundantes numericamente perigosas;  
4. preserve restrições redundantes úteis à propriedade arquimediana;  
5. explore esparsidade correlativa;  
6. teste também uma formulação densa em ordem baixa para comparar.

## **3.4 Executar em alta precisão**

Quando uma ordem parecer afiada:

1. execute com 100 a 300 dígitos;  
2. reduza o limiar do gap primal-dual;  
3. salve todos os blocos primal e dual;  
4. salve as bases de monômios;  
5. salve as matrizes de correspondência de coeficientes;  
6. não arredonde valores impressos manualmente.

A metodologia de arredondamento de Henry Cohn, David de Laat e Nando Leijenhorst parte de uma solução próxima do interior relativo da face ótima, reconhece o núcleo, transforma o problema e então arredonda a solução transformada. [\[arxiv.org\]](https://arxiv.org/pdf/2403.16874), [\[arxiv.org\]](https://arxiv.org/abs/2403.16874)

## **3.5 Testar planura**

Se Mk(y)M\_k(y)Mk​(y) é a matriz de momentos:

1. calcule seu posto numérico;  
2. calcule o posto da submatriz Mk−1(y)M\_{k-1}(y)Mk−1​(y);  
3. verifique se os postos estabilizam;  
4. examine as matrizes localizantes;  
5. tente extrair os átomos, isto é, as configurações minimizadoras;  
6. compare os átomos extraídos com a matriz estruturada.

Planura é evidência de convergência finita e permite extração, mas a conclusão final ainda deve ser verificada exatamente.

## **3.6 Arredondar o dual, não apenas o primal**

O primal fornece momentos e candidatos. A prova do limite inferior vem do dual.

1. extraia os multiplicadores SOS duais;  
2. identifique seus núcleos;  
3. reconheça os coeficientes em Q(c∗)\\mathbb Q(c\_\*)Q(c∗​);  
4. projete sobre as identidades polinomiais;  
5. verifique os blocos PSD;  
6. produza o certificado Positivstellensatz explícito.

## **3.7 Fazer replay independente**

O verificador final deve:

1. carregar apenas dados exatos;  
2. não chamar o solver original;  
3. verificar o polinômio mínimo e o intervalo isolante;  
4. conferir igualdade de coeficientes;  
5. conferir PSD;  
6. imprimir somente “válido” ou a obrigação que falhou.

## **3.8 Se a hierarquia não for exata**

Se a ordem crescer sem atingir c∗c\_\*c∗​:

1. verifique se a formulação tem degenerescência;  
2. adicione produtos de desigualdades no estilo Schmüdgen;  
3. trabalhe no anel quociente pelas equações de esfera;  
4. acrescente polinômios redundantes derivados dos menores de Gram;  
5. explore decomposição por sinais de viv\_ivi​;  
6. considere um certificado racional SOS com denominador.

---

# **4\. Classificar exatamente todos os estratos KKT**

Métodos de conjunto ativo identificam quais desigualdades estão saturadas e tratam essas restrições como igualdades. [\[en.wikipedia.org\]](https://en.wikipedia.org/wiki/Active-set_method)

## **4.1 Numerar as restrições**

Liste:

* nove restrições locais geg\_ege​;  
* uma restrição excepcional g15g\_{15}g15​;  
* a fixação u≥0u\\ge0u≥0;  
* quatro igualdades de esfera.

## **4.2 Enumerar conjuntos ativos locais**

Há inicialmente 292^929 subconjuntos das nove arestas. Antes de resolver:

1. quociente pelo grupo S3×C2S\_3\\times C\_2S3​×C2​;  
2. escolha um representante canônico de cada órbita;  
3. registre tamanho da órbita e sequência de graus;  
4. descarte padrões incompatíveis com conectividade ou bloqueio necessário;  
5. mantenha justificativa formal para cada descarte.

## **4.3 Dividir segundo a aresta excepcional**

Para cada grafo ativo local, trate dois casos:

1. n1⋅n5\<qn\_1\\cdot n\_5\<qn1​⋅n5​\<q, com μ=0\\mu=0μ=0;  
2. n1⋅n5=qn\_1\\cdot n\_5=qn1​⋅n5​=q, com μ≥0\\mu\\ge0μ≥0.

Não suponha saturação sem prova.

## **4.4 Escrever o sistema KKT polinomial**

Para cada estrato:

1. imponha as arestas ativas como igualdades;  
2. imponha multiplicador zero nas inativas;  
3. escreva estacionariedade;  
4. escreva normalização dos vetores;  
5. escreva

∑eλe=1;\\sum\_e\\lambda\_e=1;e∑​λe​=1;

1. inclua as condições de sinal separadamente;  
2. se necessário, introduza variáveis quadradas para codificar positividade estrita.

## **4.5 Saturar o ideal**

Use saturações para remover soluções espúrias:

1. saturar por produtos dos multiplicadores que devem ser não nulos;  
2. saturar pelos determinantes dos jacobianos associados à regularidade;  
3. separar o estrato regular do singular;  
4. decompor o ideal em componentes primárias ou equidimensionais.

## **4.6 Resolver os estratos regulares**

1. calcular uma base de Gröbner;  
2. eliminar todas as variáveis, exceto ccc e qqq;  
3. obter o polinômio de valores críticos;  
4. fatorá-lo;  
5. isolar raízes reais;  
6. impor as desigualdades inativas;  
7. impor sinais dos multiplicadores;  
8. verificar PSD ou realizabilidade geométrica;  
9. comparar o valor com c∗(q)c\_\*(q)c∗​(q).

## **4.7 Tratar falhas de qualificação**

As condições KKT usuais podem não capturar estratos singulares.

Para cada padrão:

1. calcule o posto do jacobiano das restrições ativas;  
2. adicione equações que caracterizam as quedas de posto;  
3. subdivida por cada possível posto;  
4. use condições de Fritz John quando o multiplicador do objetivo puder ser zero;  
5. analise componentes de dimensão positiva;  
6. procure mínimos da função ccc em cada componente.

## **4.8 Classificar o tipo de cada ponto**

Encontrar um ponto KKT não prova que seja mínimo. Trabalhos sobre pontos KKT isolados em otimização polinomial usam variedades de tangência e cálculos algébricos para classificar mínimos, máximos e pontos não extremos. [\[link.springer.com\]](https://link.springer.com/article/10.1007/s11424-023-2119-7), [\[link.springer.com\]](https://link.springer.com/content/pdf/10.1007/s11424-023-2119-7.pdf)

Para cada solução:

1. calcular o cone tangente;  
2. testar segunda ordem no espaço tangente;  
3. se for singular, usar uma bola isolante e otimização algébrica local;  
4. excluir pontos sela;  
5. comparar apenas mínimos locais factíveis.

## **4.9 Critério de conclusão**

A classificação estará completa quando cada órbita de conjuntos ativos tiver sido:

* provada inviável;  
* provada não mínima;  
* ou associada a um valor crítico exato.

Se o único menor valor restante for o ramo cúbico, a optimalidade global estará provada.

---

# **5\. Verificação intervalar global após remover rotações**

Métodos branch-and-bound mantêm limites inferiores e superiores prováveis sobre subdomínios, subdividem o domínio e descartam regiões que não podem conter um minimizador global. A aritmética intervalar fornece inclusões rigorosas dos valores das funções sobre cada caixa. [\[web.stanford.edu\]](https://web.stanford.edu/class/ee364b/lectures/bb_slides.pdf) [\[link.springer.com\]](https://link.springer.com/article/10.1007/s10898-021-01010-5), [\[link.springer.com\]](https://link.springer.com/content/pdf/10.1007/s10898-021-01010-5.pdf)

## **5.1 Usar uma parametrização sem singularidades excessivas**

Uma opção é:

n1=(0,0,1),n\_1=(0,0,1),n1​=(0,0,1), n5=(sin⁡θ,0,cos⁡θ),θ≥arccos⁡q.n\_5=(\\sin\\theta,0,\\cos\\theta), \\qquad \\theta\\ge\\arccos q.n5​=(sinθ,0,cosθ),θ≥arccosq.

Para n2,n3,n4n\_2,n\_3,n\_4n2​,n3​,n4​, evite depender exclusivamente de ângulos esféricos perto dos polos. Prefira:

* coordenadas cartesianas com equações de esfera;  
* ou múltiplas cartas locais.

## **5.2 Limitar o domínio**

Use:

xi,yi,zi,u,v,c∈\[−1,1\].x\_i,y\_i,z\_i,u,v,c\\in\[-1,1\].xi​,yi​,zi​,u,v,c∈\[−1,1\].

Para provar c≥c∗c\\ge c\_\*c≥c∗​, restrinja inicialmente:

c∈\[L(q),c∗\].c\\in\[L(q),c\_\*\].c∈\[L(q),c∗​\].

O objetivo é demonstrar que não há ponto factível com c\<c∗c\<c\_\*c\<c∗​.

## **5.3 Construir caixas iniciais**

1. divida as coordenadas em caixas racionais;  
2. mantenha as equações de esfera como restrições;  
3. divida segundo os sinais de yiy\_iyi​ ou das componentes antissimétricas;  
4. quociente permutações de n2,n3,n4n\_2,n\_3,n\_4n2​,n3​,n4​ impondo uma ordenação canônica, como

z2≤z3≤z4;z\_2\\le z\_3\\le z\_4;z2​≤z3​≤z4​;

1. garanta que essa ordenação não elimina órbitas legítimas.

## **5.4 Testes de descarte por caixa**

Para cada caixa intervalar BBB:

1. avalie intervalarmente as equações de esfera;  
2. descarte se zero não pertencer ao intervalo de alguma igualdade;  
3. avalie cada desigualdade local;  
4. descarte se uma aresta for forçosamente maior que ccc;  
5. descarte se n1⋅n5\>qn\_1\\cdot n\_5\>qn1​⋅n5​\>q em toda a caixa;  
6. use os menores de Gram para detectar incompatibilidade com posto três;  
7. aplique propagação de restrições.

## **5.5 Usar formas intervalares mais fortes**

A extensão intervalar natural pode ser larga. Use sucessivamente:

1. forma centrada;  
2. forma de valor médio;  
3. expansão de Taylor intervalar;  
4. Hessianas intervalares;  
5. relaxações de McCormick para produtos bilineares;  
6. programação linear ou convexa dentro de cada caixa.

## **5.6 Contrair caixas**

Aplique:

* Newton intervalar;  
* operador de Krawczyk;  
* propagação HC4;  
* contração pelas equações de esfera;  
* contração pelas desigualdades ativas prováveis.

Objetivo:

* provar que uma caixa é vazia;  
* ou isolá-la em torno de uma solução candidata.

## **5.7 Tratar a vizinhança da candidata**

A caixa que contém a solução cúbica não será descartada por simples inviabilidade. Nela:

1. use o valor algébrico exato da candidata;  
2. mude para coordenadas locais em torno da solução;  
3. separe direções de rotação já removidas;  
4. prove positividade da segunda variação nas direções admissíveis;  
5. use Newton intervalar para provar unicidade local;  
6. mostre que nessa caixa c≥c∗c\\ge c\_\*c≥c∗​.

## **5.8 Branch-and-bound global**

Mantenha uma fila de caixas.

Para cada caixa:

1. calcule limite inferior rigoroso para ccc;  
2. se o limite for ≥c∗\\ge c\_\*≥c∗​, descarte;  
3. se a caixa for inviável, descarte;  
4. se contiver somente a candidata, certifique localmente;  
5. caso contrário, subdivida a variável de maior largura ou maior sensibilidade;  
6. repita até que todas as caixas tenham sido descartadas ou certificadas.

Métodos intervalares de branch-and-bound podem fornecer soluções globais exatas em problemas não convexos de poucas variáveis, mas o custo pode ser elevado. [\[link.springer.com\]](https://link.springer.com/article/10.1007/s10898-021-01010-5), [\[link.springer.com\]](https://link.springer.com/content/pdf/10.1007/s10898-021-01010-5.pdf)

## **5.9 Objeto final da prova intervalar**

O resultado deve incluir:

* domínio inicial coberto;  
* regras de simetria;  
* lista ou hash das caixas terminais;  
* precisão usada;  
* arredondamento dirigido;  
* verificador independente;  
* prova local da caixa candidata;  
* confirmação de que nenhuma região foi omitida.

---

# **6\. Ordem recomendada de execução**

## **Prioridade 1 — momento-SOS na instância q=49/50q=49/50q=49/50**

É a rota com melhor equilíbrio entre força e esforço:

1. executar ordens 2, 3 e 4;  
2. verificar se o limite atinge c∗c\_\*c∗​;  
3. salvar o dual;  
4. arredondar no corpo Q(c∗)\\mathbb Q(c\_\*)Q(c∗​);  
5. verificar exatamente.

## **Prioridade 2 — KKT dirigido pelos dados SOS**

Se o SOS revelar o núcleo e as restrições ativas:

1. identificar o padrão de sete contatos;  
2. descobrir quais outros padrões aparecem no dual;  
3. enumerar somente as órbitas estruturalmente possíveis;  
4. usar álgebra exata para excluí-las.

## **Prioridade 3 — verificação intervalar**

Use como certificação independente:

1. remova rotações;  
2. restrinja c∈\[L(q),c∗\]c\\in\[L(q),c\_\*\]c∈\[L(q),c∗​\];  
3. descarte globalmente todas as caixas;  
4. isole a candidata.

## **Prioridade 4 — prova polinomial paramétrica**

Depois que um certificado exato for conhecido em várias instâncias:

1. interpolar seus coeficientes em qqq e c∗(q)c\_\*(q)c∗​(q);  
2. reconstruir uma identidade paramétrica;  
3. provar seus sinais por Sturm;  
4. obter um intervalo de validade.

---

# **7\. Critério final de sucesso**

A pesquisa estará concluída para uma instância quando forem produzidos dois objetos independentes:

### **Certificado primal**

Uma matriz de Gram exata G∗G\_\*G∗​ tal que:

G∗⪰0,rank⁡(G∗)=3,G\_\*\\succeq0,\\qquad \\operatorname{rank}(G\_\*)=3,G∗​⪰0,rank(G∗​)=3,

e cujo gargalo é c∗c\_\*c∗​.

### **Certificado dual**

Uma identidade SOS, uma classificação KKT completa ou uma cobertura intervalar que demonstre:

c≥c∗c\\ge c\_\*c≥c∗​

para toda configuração admissível.

Juntos, eles fornecem:

copt(q)=c∗(q).\\boxed{c\_{\\mathrm{opt}}(q)=c\_\*(q)}.copt​(q)=c∗​(q)​.

Somente depois disso será legítimo afirmar que:

* a candidata é globalmente ótima;  
* não existe configuração assimétrica melhor;  
* o padrão de sete contatos caracteriza um ótimo;  
* a expansão linear é a lei real do ótimo, ao menos no parâmetro certificado.

***Atenção esse é o objetivo, voce deve continuar o desenvolvimento do trabalho, afim de provar que essas afirmações sejam legítimas ou refuta-las. Senpre demonstrando os passos lógicos afim de que possa ser revisado e reproduzido.***

