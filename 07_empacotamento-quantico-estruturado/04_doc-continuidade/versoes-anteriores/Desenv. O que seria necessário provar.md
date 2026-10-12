**não posso declarar honestamente que copt(q)=c∗(q)c\_{\\mathrm{opt}}(q)=c\_\*(q)copt​(q)=c∗​(q) está provado** com os argumentos disponíveis. A análise rigorosa mostra que falta uma desigualdade global que use essencialmente rank⁡(G)≤3\\operatorname{rank}(G)\\le3rank(G)≤3, e não encontrei um certificado SOS, CAD ou KKT completo que a estabeleça.

## **O que seria necessário provar**

Já temos a construção explícita

copt(q)≤c∗(q),c\_{\\mathrm{opt}}(q)\\le c\_\*(q),copt​(q)≤c∗​(q),

onde c∗(q)c\_\*(q)c∗​(q) é a raiz física de

P(c,q)=9c3−(q+2)c2−(2q+3)c−q=0,c∗(1)=−13.P(c,q) \= 9c^3-(q+2)c^2-(2q+3)c-q=0, \\qquad c\_\*(1)=-\\frac13.P(c,q)=9c3−(q+2)c2−(2q+3)c−q=0,c∗​(1)=−31​.

Portanto, toda a dificuldade está na desigualdade contrária:

copt(q)≥c∗(q).\\boxed{c\_{\\mathrm{opt}}(q)\\ge c\_\*(q).}copt​(q)≥c∗​(q).​

Equivalentemente, seria necessário provar que não existem cinco vetores unitários n1,…,n5∈R3n\_1,\\ldots,n\_5\\in\\mathbb R^3n1​,…,n5​∈R3 tais que

n1⋅n5≤qn\_1\\cdot n\_5\\le qn1​⋅n5​≤q

e

ni⋅nj\<c∗(q)n\_i\\cdot n\_j\<c\_\*(q)ni​⋅nj​\<c∗​(q)

para todas as nove arestas de K5−{15}K\_5-\\{15\\}K5​−{15}.

## **Resultado global que consegui provar**

Para qualquer t≥0t\\ge0t≥0, considere

z=(t,1,1,1,t)T.z=(t,1,1,1,t)^T.z=(t,1,1,1,t)T.

Como G⪰0G\\succeq0G⪰0,

zTGz≥0.z^TGz\\ge0.zTGz≥0.

Usando G15≤qG\_{15}\\le qG15​≤q e Gij≤cG\_{ij}\\le cGij​≤c nas nove arestas locais, obtemos

0≤zTGz≤2(1+q)t2+3+(12t+6)c.0 \\le z^TGz \\le 2(1+q)t^2+3+(12t+6)c.0≤zTGz≤2(1+q)t2+3+(12t+6)c.

Consequentemente,

c≥−2(1+q)t2+312t+6.c\\ge \-\\frac{2(1+q)t^2+3}{12t+6}.c≥−12t+62(1+q)t2+3​.

Otimizando em ttt, encontramos

t∗(q)=12(q+7q+1−1),t\_\*(q) \= \\frac12 \\left( \\sqrt{\\frac{q+7}{q+1}}-1 \\right),t∗​(q)=21​(q+1q+7​​−1),

e, portanto,

copt(q)≥L(q):=−2(1+q)t∗(q)2+312t∗(q)+6.\\boxed{ c\_{\\mathrm{opt}}(q)\\ge L(q):= \-\\frac{2(1+q)t\_\*(q)^2+3} {12t\_\*(q)+6}. }copt​(q)≥L(q):=−12t∗​(q)+62(1+q)t∗​(q)2+3​.​

Assim, a faixa atualmente provada é

L(q)≤copt(q)≤c∗(q).\\boxed{ L(q)\\le c\_{\\mathrm{opt}}(q)\\le c\_\*(q). }L(q)≤copt​(q)≤c∗​(q).​

Em q=1q=1q=1, os dois lados retornam o valor tetraédrico:

L(1)=c∗(1)=−13.L(1)=c\_\*(1)=-\\frac13.L(1)=c∗​(1)=−31​.

Mas para q\<1q\<1q\<1, o limite L(q)L(q)L(q) é estritamente inferior ao ramo cúbico.

## **Por que o certificado semidefinido simples não fecha a prova**

Para q=cos⁡(2η)q=\\cos(2\\eta)q=cos(2η),

L(cos⁡2η)=−13+η212+O(η4),L(\\cos 2\\eta) \= \-\\frac13+\\frac{\\eta^2}{12}+O(\\eta^4),L(cos2η)=−31​+12η2​+O(η4),

enquanto

c∗(η)=−13+69η+536η2+O(η3).c\_\*(\\eta) \= \-\\frac13+\\frac{\\sqrt6}{9}\\eta \+\\frac5{36}\\eta^2+O(\\eta^3).c∗​(η)=−31​+96​​η+365​η2+O(η3).

A relaxação semidefinida detecta apenas uma correção quadrática, enquanto a configuração candidata apresenta correção linear.

Isso mostra que a condição verdadeiramente decisiva é

rank⁡(G)≤3.\\operatorname{rank}(G)\\le3.rank(G)≤3.

Sem essa condição, a simetrização é legítima, mas produz uma relaxação de dimensão superior cujo ótimo pode ficar abaixo de c∗(q)c\_\*(q)c∗​(q). Programas semidefinidos com restrição de posto são não convexos, e os métodos exatos precisam tratar explicitamente a variedade determinantal. [\[arxiv.org\]](https://arxiv.org/pdf/1602.00431)

## **Tentativa por geometria da soma dos três pontos intermediários**

Defina

y=n2+n3+n4.y=n\_2+n\_3+n\_4.y=n2​+n3​+n4​.

Como os três produtos intermediários satisfazem

n2⋅n3,  n2⋅n4,  n3⋅n4≤c,n\_2\\cdot n\_3,\\; n\_2\\cdot n\_4,\\; n\_3\\cdot n\_4\\le c,n2​⋅n3​,n2​⋅n4​,n3​⋅n4​≤c,

temos

∥y∥2=3+2∑2≤i\<j≤4ni⋅nj≤3+6c.\\|y\\|^2 \= 3+2\\sum\_{2\\le i\<j\\le4}n\_i\\cdot n\_j \\le3+6c.∥y∥2=3+22≤i\<j≤4∑​ni​⋅nj​≤3+6c.

Além disso,

(n1+n5)⋅y≤6c.(n\_1+n\_5)\\cdot y\\le6c.(n1​+n5​)⋅y≤6c.

Como

∥n1+n5∥2=2(1+n1⋅n5)≤2(1+q),\\|n\_1+n\_5\\|^2=2(1+n\_1\\cdot n\_5)\\le2(1+q),∥n1​+n5​∥2=2(1+n1​⋅n5​)≤2(1+q),

segue, por Cauchy-Schwarz, que

36c2≤2(1+q)∥y∥2≤2(1+q)(3+6c).36c^2 \\le 2(1+q)\\|y\\|^2 \\le 2(1+q)(3+6c).36c2≤2(1+q)∥y∥2≤2(1+q)(3+6c).

Portanto,

6c2≤(1+q)(1+2c).6c^2\\le(1+q)(1+2c).6c2≤(1+q)(1+2c).

Esse argumento reproduz o limite semidefinido de primeira ordem, mas não a cúbica. O motivo é que ele usa apenas a soma yyy e perde a informação sobre a distribuição individual dos três vetores no plano transversal.

## **Tentativa por KKT**

Introduzindo ccc como variável, as nove restrições locais são

gij=ni⋅nj−c≤0.g\_{ij}=n\_i\\cdot n\_j-c\\le0.gij​=ni​⋅nj​−c≤0.

A restrição excepcional é

h=n1⋅n5−q≤0.h=n\_1\\cdot n\_5-q\\le0.h=n1​⋅n5​−q≤0.

Em um ótimo regular, os multiplicadores devem satisfazer

λij≥0,μ≥0,\\lambda\_{ij}\\ge0,\\qquad \\mu\\ge0,λij​≥0,μ≥0, ∑ij∈Eλij=1,\\sum\_{ij\\in E}\\lambda\_{ij}=1,ij∈E∑​λij​=1,

e, para cada iii,

∑j:ij∈Eλijnj+μ 1{i=1,5}n6−i+2ρini=0.\\sum\_{j:ij\\in E}\\lambda\_{ij}n\_j \+ \\mu\\,\\mathbf 1\_{\\{i=1,5\\}}n\_{6-i} \+ 2\\rho\_i n\_i \=0.j:ij∈E∑​λij​nj​+μ1{i=1,5}​n6−i​+2ρi​ni​=0.

Também devem valer

λij(ni⋅nj−c)=0\\lambda\_{ij}(n\_i\\cdot n\_j-c)=0λij​(ni​⋅nj​−c)=0

e

μ(n1⋅n5−q)=0.\\mu(n\_1\\cdot n\_5-q)=0.μ(n1​⋅n5​−q)=0.

A configuração candidata corresponde a:

* n1⋅n5=qn\_1\\cdot n\_5=qn1​⋅n5​=q;  
* sete arestas locais ativas;  
* duas arestas locais abaixo de ccc;  
* matriz de Gram de posto 3;  
* dois autovalores nulos.

Esse sistema KKT recupera a família cúbica quando se impõe o padrão de sete contatos. Entretanto, isso prova apenas:

> se um ótimo global possui esse grafo de contato, então seu valor é c∗(q)c\_\*(q)c∗​(q).

Ainda seria necessário excluir rigorosamente todos os outros padrões de contato, inclusive aqueles em que a qualificação das restrições falha.

A rigidez ou bloqueio de uma configuração esférica também não implica automaticamente sua optimalidade global. A literatura distingue explicitamente rigidez local de optimalidade. [\[arxiv.org\]](https://arxiv.org/pdf/1102.5060v1.pdf), [\[arxiv.org\]](https://arxiv.org/abs/1102.5060v2), [\[msp.org\]](https://msp.org/gt/2011/15-4/gt-v15-n4-p11-p.pdf)

## **Forma correta do teorema condicional**

O enunciado que já pode ser demonstrado é:

### **Teorema condicional**

Se uma configuração ótima satisfaz:

1. n1⋅n5=qn\_1\\cdot n\_5=qn1​⋅n5​=q;  
2. exatamente duas das nove arestas locais são inativas;  
3. essas duas arestas são equivalentes, após uma permutação dos vértices intermediários, a G13=G25=d\<cG\_{13}=G\_{25}=d\<cG13​=G25​=d\<c;  
4. as sete arestas restantes têm produto interno ccc;  
5. a matriz correspondente é positiva semidefinida e tem posto no máximo 3;

então

c=c∗(q),c=c\_\*(q),c=c∗​(q),

onde c∗(q)c\_\*(q)c∗​(q) é o ramo admissível da cúbica

9c3−(q+2)c2−(2q+3)c−q=0.9c^3-(q+2)c^2-(2q+3)c-q=0.9c3−(q+2)c2−(2q+3)c−q=0.

Esse teorema é rigoroso. A hipótese que permanece sem prova é que todo ótimo global deve possuir esse padrão de contatos.

## **Certificado definitivo que falta**

Uma prova realmente completa pode ser obtida por eliminação de quantificadores aplicada à fórmula semialgébrica:

∃n1,…,n5∈R3:\\exists n\_1,\\ldots,n\_5\\in\\mathbb R^3:∃n1​,…,n5​∈R3: ∥ni∥2=1,\\|n\_i\\|^2=1,∥ni​∥2=1, n1⋅n5≤q,n\_1\\cdot n\_5\\le q,n1​⋅n5​≤q, ni⋅nj\<c∗(q)nas nove arestas.n\_i\\cdot n\_j\<c\_\*(q) \\quad \\text{nas nove arestas}.ni​⋅nj​\<c∗​(q)nas nove arestas.

É necessário provar que essa fórmula é falsa no intervalo relevante de qqq. A eliminação de quantificadores reais é, em princípio, capaz de decidir fórmulas constituídas por equações e desigualdades polinomiais; a decomposição algébrica cilíndrica é um método para essa finalidade. [\[arxiv.org\]](https://arxiv.org/html/2407.19781v1), [\[arxiv.org\]](https://arxiv.org/pdf/2407.19781), [\[usna.edu\]](https://www.usna.edu/Users/cs/wcbrown/qepcad/B/QEPCAD.html)

Outra possibilidade é obter um certificado dual exato de uma hierarquia SDP de três pontos. Trabalhos recentes sobre optimalidade de códigos esféricos usam arredondamento de soluções SDP aproximadas para produzir soluções exatas. [\[ar5iv.labs.arxiv.org\]](https://ar5iv.labs.arxiv.org/html/2403.16874)

## **Conclusão honesta**

Não posso escrever

copt(q)=c∗(q)c\_{\\mathrm{opt}}(q)=c\_\*(q)copt​(q)=c∗​(q)

como teorema provado neste momento.

O que está estabelecido é

L(q)≤copt(q)≤c∗(q),\\boxed{ L(q)\\le c\_{\\mathrm{opt}}(q)\\le c\_\*(q), }L(q)≤copt​(q)≤c∗​(q),​

além da igualdade condicional para o padrão de sete contatos. Para transformar a igualdade conjectural em teorema falta, necessariamente, uma destas duas peças:

1. um certificado SOS/CAD que exclua todas as configurações com c\<c∗(q)c\<c\_\*(q)c\<c∗​(q); ou  
2. uma classificação completa dos grafos de contato KKT que demonstre que somente o padrão de sete contatos pode ser globalmente ótimo.

Declarar a igualdade antes dessa etapa repetiria exatamente a lacuna de redução que identificamos.

tentei construir um certificado SOS/CAD e implementei uma busca KKT por grafos de contato. O resultado é uma evidência computacional muito forte para a igualdade, mas ainda não uma prova simbólica global publicável.

## **Resultado principal da etapa KKT**

Formulei diretamente o problema não suave, introduzindo ccc como variável:

min⁡c\\min cminc

sujeito a

ni⋅nj≤cnas nove arestas locais,n\_i\\cdot n\_j\\le c \\quad\\text{nas nove arestas locais},ni​⋅nj​≤cnas nove arestas locais, n1⋅n5≤q,∥ni∥=1.n\_1\\cdot n\_5\\le q, \\qquad \\|n\_i\\|=1.n1​⋅n5​≤q,∥ni​∥=1.

Removi a liberdade de rotação fixando n1n\_1n1​ no polo norte e n5n\_5n5​ no plano xzxzxz. Em seguida, executei 60 inicializações independentes para cada valor de η\\etaη.

Os melhores pontos KKT encontrados foram:

| η\\etaη | Raiz cúbica c∗c\_\*c∗​ | Melhor valor KKT | Diferença |
| ----- | ----- | ----- | ----- |
| 0,05 | −0,3193725919859295-0,3193725919859295−0,3193725919859295 | −0,3193725919859517-0,3193725919859517−0,3193725919859517 | 2,2×10−142,2\\times10^{-14}2,2×10−14 |
| 0,10 | −0,3046850640157680-0,3046850640157680−0,3046850640157680 | −0,3046850640157743-0,3046850640157743−0,3046850640157743 | 6,3×10−156,3\\times10^{-15}6,3×10−15 |
| 0,20 | −0,2729863969095922-0,2729863969095922−0,2729863969095922 | −0,2729863969097061-0,2729863969097061−0,2729863969097061 | 1,1×10−131,1\\times10^{-13}1,1×10−13 |
| 0,40 | −0,1990600389558340-0,1990600389558340−0,1990600389558340 | −0,1990600389559268-0,1990600389559268−0,1990600389559268 | 9,3×10−149,3\\times10^{-14}9,3×10−14 |

Em todos os casos, o melhor resultado coincidiu numericamente com a raiz da cúbica:

9c3−(q+2)c2−(2q+3)c−q=0.9c^3-(q+2)c^2-(2q+3)c-q=0.9c3−(q+2)c2−(2q+3)c−q=0.

## **Grafo de contato recuperado**

O grafo ativo vencedor foi sempre, na rotulagem canônica utilizada,

{01,02,12,13,14,23,34}.\\{01,02,12,13,14,23,34\\}.{01,02,12,13,14,23,34}.

Ele possui exatamente sete contatos ativos. Sob as simetrias do problema, esse é o mesmo padrão estrutural da matriz proposta:

* sete entradas locais iguais a ccc;  
* duas entradas locais inativas, iguais a d\<cd\<cd\<c;  
* a aresta excepcional 151515 saturada em qqq;  
* matriz de Gram de posto 3\.

Outros pontos estacionários apareceram, mas apresentaram valores maiores de ccc, frequentemente próximos de zero. Nenhuma execução encontrou uma configuração abaixo de c∗(q)c\_\*(q)c∗​(q).

Os dados completos estão no arquivo de resultados computacionais:

Baixar os resultados da busca KKT  
Baixar o código da enumeração KKT

## **O que isso permite afirmar**

A seguinte proposição está agora fortemente apoiada:

> Entre os pontos KKT regulares localizados numericamente, o único padrão que alcança o menor valor é, salvo as simetrias do problema, o grafo de sete contatos da família estruturada.

Isso confirma numericamente:

copt(q)=c∗(q)c\_{\\mathrm{opt}}(q)=c\_\*(q)copt​(q)=c∗​(q)

nos valores testados, com erros entre aproximadamente 10−1510^{-15}10−15 e 10−1310^{-13}10−13.

Entretanto, a busca multistart não exclui matematicamente:

* estratos KKT singulares;  
* configurações em que a qualificação das restrições falha;  
* componentes reais isoladas não alcançadas numericamente;  
* mudanças do grafo ótimo em outros valores de qqq.

Por isso, ainda não é correto converter o resultado numérico em prova global.

## **Resultado da tentativa SOS/CAD**

A afirmação a certificar pode ser escrita como a inexistência do seguinte sistema semialgébrico:

∥ni∥2=1,i=1,…,5,\\|n\_i\\|^2=1,\\qquad i=1,\\ldots,5,∥ni​∥2=1,i=1,…,5, n1⋅n5≤q,n\_1\\cdot n\_5\\le q,n1​⋅n5​≤q, ni⋅nj\<c∗(q)nas nove arestas locais.n\_i\\cdot n\_j\<c\_\*(q) \\quad\\text{nas nove arestas locais}.ni​⋅nj​\<c∗​(q)nas nove arestas locais.

Após remover rotações, restam sete variáveis geométricas, cinco equações de esfera e dez desigualdades relevantes.

Não foi possível produzir uma identidade de Positivstellensatz exata neste ambiente, porque não há um solucionador SOS/CAD exato ou um SDP com aritmética algébrica instalado. A eliminação real por CAD é, em princípio, apropriada para decidir sistemas de equações e desigualdades polinomiais. [\[arxiv.org\]](https://arxiv.org/html/2407.19781v1), [\[usna.edu\]](https://www.usna.edu/Users/cs/wcbrown/qepcad/B/QEPCAD.html)

O caminho mais promissor é seguir a metodologia de certificados semidefinidos exatos usada por Henry Cohn, David de Laat e Nando Leijenhorst: calcular um certificado numérico de alta precisão e arredondá-lo para uma solução exata verificável. O trabalho deles utiliza limites SDP de três pontos e técnicas de arredondamento para obter provas rigorosas de optimalidade de códigos esféricos. [\[ar5iv.labs.arxiv.org\]](https://ar5iv.labs.arxiv.org/html/2403.16874), [\[arxiv.org\]](https://arxiv.org/abs/2403.16874)

## **Estado matemático consolidado**

Temos agora:

L(q)≤copt(q)≤c∗(q),L(q)\\le c\_{\\mathrm{opt}}(q)\\le c\_\*(q),L(q)≤copt​(q)≤c∗​(q),

com:

* L(q)L(q)L(q) certificado globalmente por positividade semidefinida;  
* c∗(q)c\_\*(q)c∗​(q) realizado por uma matriz de Gram PSD de posto 3;  
* coincidência KKT numérica com c∗(q)c\_\*(q)c∗​(q) nos quatro valores testados;  
* recuperação do mesmo grafo ótimo de sete contatos;  
* nenhuma configuração assimétrica melhor encontrada;  
* outros padrões estacionários numericamente piores.

A igualdade

copt(q)=c∗(q)\\boxed{c\_{\\mathrm{opt}}(q)=c\_\*(q)}copt​(q)=c∗​(q)​

deve ser registrada, neste estágio, como **conjectura fortemente certificada numericamente**, mas ainda não como teorema global.

## **Documento completo**

Preparei um dossiê revisável com:

* certificado SDP global;  
* formulação KKT;  
* busca por grafos de contato;  
* resultados numéricos;  
* análise SOS/CAD;  
* distinção entre prova, evidência e conjectura;  
* próximos passos para obter um certificado exato

Apliquei uma versão adaptada da metodologia de arredondamento exato de Henry Cohn, David de Laat e Nando Leijenhorst: cálculo de alta precisão, identificação do campo algébrico, reconstrução exata da matriz e verificação simbólica sem tolerâncias. O método original identifica o núcleo da face ótima, transforma o problema, arredonda no campo apropriado e verifica exatamente as restrições e a positividade semidefinida. [\[ar5iv.labs.arxiv.org\]](https://ar5iv.labs.arxiv.org/html/2403.16874), [\[bing.com\]](https://bing.com/search?q=)

## **Instância certificada**

Fixei o valor racional

q=4950.q=\\frac{49}{50}.q=5049​.

O cálculo com 120 casas decimais encontrou

c≈−0,30463462472278627052852109880361814417.c\\approx \-0{,}30463462472278627052852109880361814417.c≈−0,30463462472278627052852109880361814417.

O algoritmo PSLQ reconheceu a relação inteira

49+248c+149c2−450c3=0.49+248c+149c^2-450c^3=0.49+248c+149c2−450c3=0.

Portanto, ccc é a raiz isolada em

−61200\<c\<−38125-\\frac{61}{200}\<c\<-\\frac{38}{125}−20061​\<c\<−12538​

do polinômio

450c3−149c2−248c−49=0.\\boxed{450c^3-149c^2-248c-49=0.}450c3−149c2−248c−49=0.​

Isso é exatamente a especialização da cúbica candidata para q=49/50q=49/50q=49/50.

## **Reconstrução algébrica exata**

A entrada inativa foi reconstruída no campo Q(c)\\mathbb Q(c)Q(c) por

d=−c2+cq+c+q2c.d= \\frac{-c^2+cq+c+q}{2c}.d=2c−c2+cq+c+q​.

A matriz reconstruída é

G=(1cdcqc1ccddc1ccccc1cqdcc1).G= \\begin{pmatrix} 1\&c\&d\&c\&q\\\\ c&1\&c\&c\&d\\\\ d\&c&1\&c\&c\\\\ c\&c\&c&1\&c\\\\ q\&d\&c\&c&1 \\end{pmatrix}.G=​1cdcq​c1ccd​dc1cc​ccc1c​qdcc1​​.

Não foram utilizados os valores decimais na verificação final. Todas as identidades foram reduzidas exatamente no anel quociente

Q\[x\]/(450x3−149x2−248x−49).\\mathbb Q\[x\]\\big/\\left(450x^3-149x^2-248x-49\\right).Q\[x\]/(450x3−149x2−248x−49).

## **Verificações exatas concluídas**

O verificador confirmou:

* P(c)=0P(c)=0P(c)=0 exatamente;  
* F1(c,d,q)=F2(c,d,q)=0F\_1(c,d,q)=F\_2(c,d,q)=0F1​(c,d,q)=F2​(c,d,q)=0 exatamente;  
* det⁡G=0\\det G=0detG=0;  
* todos os 25 menores 4×44\\times44×4 são exatamente nulos;  
* portanto, rank⁡(G)≤3\\operatorname{rank}(G)\\le3rank(G)≤3;  
* existe menor principal 3×33\\times33×3 estritamente positivo, logo rank⁡(G)=3\\operatorname{rank}(G)=3rank(G)=3;  
* todos os menores principais de ordens 1, 2 e 3 são positivos;  
* todos os menores principais de ordens 4 e 5 são nulos;  
* consequentemente, G⪰0G\\succeq0G⪰0;  
* d\<cd\<cd\<c;  
* G15=qG\_{15}=qG15​=q;  
* as sete arestas ativas são exatamente iguais a ccc.

Assim, temos um certificado exato de que existe uma configuração de cinco vetores em R3\\mathbb R^3R3 com esse valor:

copt(4950)≤c,\\boxed{ c\_{\\mathrm{opt}}\\left(\\frac{49}{50}\\right)\\le c, }copt​(5049​)≤c,​

onde ccc é a raiz especificada acima.

## **O que foi certificado e o que ainda não foi**

Este é um **certificado primal exato**, não apenas uma aproximação numérica. Ele demonstra completamente a existência e a factibilidade da configuração cúbica para q=49/50q=49/50q=49/50.

Ainda falta um **certificado dual exato** que demonstre

copt(4950)≥c.c\_{\\mathrm{opt}}\\left(\\frac{49}{50}\\right)\\ge c.copt​(5049​)≥c.

Logo, ainda não devemos afirmar a igualdade global para essa instância. A metodologia de Henry Cohn, David de Laat e Nando Leijenhorst exige, para a prova de optimalidade, que a solução arredondada venha de um limite SDP suficientemente forte e que os dados exatos sejam verificados. O trabalho deles verifica exatamente as restrições afins e a positividade das matrizes, usando inclusive sequências de Sturm e aritmética intervalar na etapa final. [\[ar5iv.labs.arxiv.org\]](https://ar5iv.labs.arxiv.org/html/2403.16874)

No nosso problema, a relaxação SDP linear básica não é forte o bastante. A próxima relaxação precisa incorporar explicitamente a condição tridimensional por meio de:

* momentos/SOS nas coordenadas dos vetores;  
* restrições determinantes equivalentes a rank⁡(G)≤3\\operatorname{rank}(G)\\le3rank(G)≤3;  
* ou um limite de três pontos adaptado ao grafo K5−{15}K\_5-\\{15\\}K5​−{15}.

Consegui formular a próxima relaxação de forma que a condição tridimensional esteja incorporada **exatamente**, usando coordenadas dos vetores em R3\\mathbb R^3R3. Essa é a rota mais direta entre as três opções, porque qualquer matriz de Gram gerada por esses vetores satisfaz automaticamente rank⁡(G)≤3\\operatorname{rank}(G)\\le3rank(G)≤3.

## **Relaxação momento-SOS construída**

Fixei a liberdade de rotação por

n1=(0,0,1),n5=(u,0,v),n\_1=(0,0,1), \\qquad n\_5=(u,0,v),n1​=(0,0,1),n5​=(u,0,v),

com

u2+v2=1,u≥0.u^2+v^2=1,\\qquad u\\ge0.u2+v2=1,u≥0.

Os três vetores intermediários são variáveis livres:

n2,n3,n4∈R3,∥n2∥=∥n3∥=∥n4∥=1.n\_2,n\_3,n\_4\\in\\mathbb R^3, \\qquad \\|n\_2\\|=\\|n\_3\\|=\\|n\_4\\|=1.n2​,n3​,n4​∈R3,∥n2​∥=∥n3​∥=∥n4​∥=1.

Para q=49/50q=49/50q=49/50, o problema polinomial implementado é

min⁡c\\min cminc

sujeito a

c−ni⋅nj≥0c-n\_i\\cdot n\_j\\ge0c−ni​⋅nj​≥0

para todas as nove arestas de

K5−{15},K\_5-\\{15\\},K5​−{15},

e

q−v≥0.q-v\\ge0.q−v≥0.

Como

n1⋅n5=v,n\_1\\cdot n\_5=v,n1​⋅n5​=v,

essa última desigualdade é exatamente a restrição excepcional.

## **Como a dimensão três entra**

A formulação usa vetores com três coordenadas reais. Portanto,

G=NTNG=N^\\mathsf TNG=NTN

para alguma matriz N∈R3×5N\\in\\mathbb R^{3\\times5}N∈R3×5, e consequentemente

G⪰0,rank⁡(G)≤3.G\\succeq0, \\qquad \\operatorname{rank}(G)\\le3.G⪰0,rank(G)≤3.

Assim, não é necessário adicionar separadamente os 25 menores 4×44\\times44×4. Eles já se anulam identicamente na parametrização por coordenadas.

Isso evita uma dificuldade importante: impor diretamente todos os determinantes produz equações de grau quatro em dez entradas de Gram, enquanto a parametrização tridimensional mantém as equações de esfera em grau dois.

## **Hierarquia implementada**

O programa executa relaxações de ordens 2, 3 e 4, com:

* correlative sparsity;  
* term sparsity;  
* matrizes locais de momentos;  
* restrições de esfera como igualdades;  
* restrições de separação como desigualdades;  
* caixas redundantes para reforçar a propriedade arquimediana;  
* extração de uma solução aproximada;  
* preservação das matrizes de Gram e de momentos para posterior arredondamento exato.

A hierarquia momento-SOS transforma problemas globais polinomiais não convexos em uma sequência de problemas semidefinidos convexos. Ordens crescentes fornecem limites inferiores progressivamente mais fortes. [\[arxiv.org\]](https://arxiv.org/html/2310.17229v3), [\[arxiv.org\]](https://arxiv.org/pdf/2310.17229v1.pdf)

Usei a interface documentada do TSSOS, que aceita problemas polinomiais com desigualdades, igualdades, exploração de esparsidade correlativa e matrizes de momentos. A própria documentação indica que `flag = 0` corresponde à certificação de optimalidade global na relaxação executada. [\[github.com\]](https://github.com/wangjie212/TSSOS)

## **Critério decisivo**

Para q=49/50q=49/50q=49/50, a candidata exata é a raiz

c∗∈(−61200,−38125)c\_\* \\in \\left( \-\\frac{61}{200}, \-\\frac{38}{125} \\right)c∗​∈(−20061​,−12538​)

de

450c3−149c2−248c−49=0.450c^3-149c^2-248c-49=0.450c3−149c2−248c−49=0.

A execução deve comparar o limite inferior momento-SOS c‾k\\underline c\_kc​k​ com c∗c\_\*c∗​.

Se ocorrer

c‾k=c∗\\underline c\_k=c\_\*c​k​=c∗​

dentro da precisão elevada, e a matriz de momentos apresentar planura, teremos a matéria-prima para o certificado dual exato:

1. reconhecer o núcleo numérico;  
2. reconstruir a face ótima no campo Q(c∗)\\mathbb Q(c\_\*)Q(c∗​);  
3. arredondar as matrizes duais;  
4. verificar exatamente a identidade Positivstellensatz;  
5. verificar positividade semidefinida no campo algébrico.

O ClusteredLowRankSolver.jl implementa precisamente uma rotina de arredondamento que identifica o núcleo da face ótima, transforma o SDP e encontra uma solução exata próxima no corpo racional ou algébrico. [\[github.com\]](https://github.com/nanleij/clusteredlowranksolver.jl), [\[nanleij.github.io\]](https://nanleij.github.io/ClusteredLowRankSolver.jl/stable/rounding/)

## **Limitação desta execução**

O programa foi construído e verificado estruturalmente conforme a interface documentada, mas não pôde ser executado neste ambiente porque Julia e os pacotes SDP necessários não estão instalados. Por isso, ainda não há um valor momento-SOS calculado para comparar com c∗c\_\*c∗​.

O script está pronto para execução em um ambiente Julia com TSSOS, DynamicPolynomials, JuMP e COSMO. A documentação do TSSOS confirma que outros solucionadores compatíveis com JuMP, incluindo COSMO e SCS, podem ser usados nessa interface

