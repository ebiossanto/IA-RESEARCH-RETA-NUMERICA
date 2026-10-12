Fiz uma nova tentativa de fechar o limite inferior exato usando as rotas analítica, geométrica, KKT e SOS. O resultado é um avanço na redução do problema e na especificação do certificado necessário, mas **não obtive uma prova global honesta decopt(q)≥c∗(q)c\_{\\mathrm{opt}}(q)\\ge c\_\*(q)copt​(q)≥c∗​(q)**.

Baixar Tentativa\_limite\_inferior\_exato\_K5\_menos\_aresta.md

## **Principal avanço analítico**

Fixando os extremos, podemos escrever

n1=cos⁡α e+sin⁡α f,n5=cos⁡α e−sin⁡α f,n\_1=\\cos\\alpha\\,e+\\sin\\alpha\\,f, \\qquad n\_5=\\cos\\alpha\\,e-\\sin\\alpha\\,f,n1​=cosαe+sinαf,n5​=cosαe−sinαf,

com

n1⋅n5=cos⁡(2α).n\_1\\cdot n\_5=\\cos(2\\alpha).n1​⋅n5​=cos(2α).

Cada ponto intermediário assume a forma

xi=uie+vif+wig,ui2+vi2+wi2=1.x\_i=u\_i e+v\_i f+w\_i g, \\qquad u\_i^2+v\_i^2+w\_i^2=1.xi​=ui​e+vi​f+wi​g,ui2​+vi2​+wi2​=1.

As duas restrições envolvendo os extremos tornam-se

cos⁡α ui+sin⁡α vi≤c,\\cos\\alpha\\,u\_i+\\sin\\alpha\\,v\_i\\le c,cosαui​+sinαvi​≤c, cos⁡α ui−sin⁡α vi≤c,\\cos\\alpha\\,u\_i-\\sin\\alpha\\,v\_i\\le c,cosαui​−sinαvi​≤c,

ou, equivalentemente,

cos⁡α ui+sin⁡α ∣vi∣≤c.\\boxed{ \\cos\\alpha\\,u\_i+\\sin\\alpha\\,|v\_i|\\le c. }cosαui​+sinα∣vi​∣≤c.​

Isso reduz exatamente o problema global a:

> posicionar três pontos unitários em uma lente esférica bilateral, de modo que seus três produtos internos mútuos também sejam no máximo ccc.

Essa redução elimina a liberdade rotacional e localiza com precisão onde a desigualdade cúbica precisa ser demonstrada.

## **Por que o argumento anterior não fecha**

A utilização apenas da soma

Y=n2+n3+n4Y=n\_2+n\_3+n\_4Y=n2​+n3​+n4​

produz

∥Y∥2≤3+6c\\|Y\\|^2\\le 3+6c∥Y∥2≤3+6c

e

(n1+n5)⋅Y≤6c.(n\_1+n\_5)\\cdot Y\\le6c.(n1​+n5​)⋅Y≤6c.

Isso recupera apenas o limite semidefinido L(q)L(q)L(q). O motivo estrutural é que a soma YYY perde a distribuição das componentes antissimétricas viv\_ivi​ e transversais wiw\_iwi​.

Consequentemente, esse tipo de argumento produz uma correção quadrática em η\\etaη, enquanto a candidata cúbica apresenta correção linear. Logo, uma prova exata precisa usar a geometria tridimensional completa.

## **Novo lema-alvo**

A prova pode ser reduzida a uma desigualdade polinomial universal:

### **Lema que falta provar**

Se cinco vetores unitários em R3\\mathbb R^3R3 satisfazem

n1⋅n5≤qn\_1\\cdot n\_5\\le qn1​⋅n5​≤q

e

ni⋅nj≤cn\_i\\cdot n\_j\\le cni​⋅nj​≤c

nas nove arestas locais, então, no ramo c≥−1/3c\\ge-1/3c≥−1/3,

9c3−(q+2)c2−(2q+3)c−q≥0.\\boxed{ 9c^3-(q+2)c^2-(2q+3)c-q\\ge0. }9c3−(q+2)c2−(2q+3)c−q≥0.​

Se essa desigualdade for provada, como o polinômio cruza zero no ramo admissível c∗(q)c\_\*(q)c∗​(q), seguirá

c≥c∗(q).c\\ge c\_\*(q).c≥c∗​(q).

Esse é agora o enunciado mais compacto e direto da obrigação de prova.

## **Certificado SOS explicitado**

Na parametrização tridimensional, um certificado suficiente teria a forma

c−c∗=σ0+σuu+σ15(q−v)+∑ij∈Eσij(c−ni⋅nj)+∑k=24τk(∥nk∥2−1)+τ5(u2+v2−1),\\begin{aligned} c-c\_\*={}&\\sigma\_0+\\sigma\_u u+\\sigma\_{15}(q-v)\\\\ &+\\sum\_{ij\\in E}\\sigma\_{ij}(c-n\_i\\cdot n\_j)\\\\ &+\\sum\_{k=2}^4\\tau\_k(\\|n\_k\\|^2-1) \+\\tau\_5(u^2+v^2-1), \\end{aligned}c−c∗​=​σ0​+σu​u+σ15​(q−v)+ij∈E∑​σij​(c−ni​⋅nj​)+k=2∑4​τk​(∥nk​∥2−1)+τ5​(u2+v2−1),​

em que cada σ\\sigmaσ é soma de quadrados, provavelmente com coeficientes em

Q(c∗).\\mathbb Q(c\_\*).Q(c∗​).

Uma identidade exata desse tipo provaria imediatamente

c≥c∗.c\\ge c\_\*.c≥c∗​.

A literatura confirma que limites SDP de três pontos e arredondamento exato podem produzir provas rigorosas de optimalidade de códigos esféricos quando a relaxação é afiada. Henry Cohn, David de Laat e Nando Leijenhorst usam precisamente limites semidefinidos e arredondamento de soluções aproximadas para soluções exatas. [\[arxiv.org\]](https://arxiv.org/pdf/2403.16874), [\[arxiv.org\]](https://arxiv.org/abs/2403.16874), [\[ar5iv.labs.arxiv.org\]](https://ar5iv.labs.arxiv.org/html/2403.16874)

## **Resultado da rota KKT**

As buscas KKT continuam recuperando:

* a restrição excepcional saturada;  
* sete contatos locais ativos;  
* duas arestas locais inativas;  
* o valor cúbico;  
* a matriz de posto três.

Isso é evidência forte, mas ainda não exclui:

* estratos singulares;  
* falhas de qualificação de restrições;  
* componentes algébricas reais isoladas;  
* configurações assimétricas não alcançadas numericamente.

## **O que não funcionou**

Não foi possível executar a etapa SDP/SOS completa neste ambiente:

* Julia e TSSOS não estão instalados;  
* não existe um solucionador SDP de alta precisão disponível;  
* a tentativa de disponibilizar `cvxpy` não foi concluída;  
* portanto, não foi produzido um dual numérico que pudesse ser arredondado.

Não converti essa limitação operacional em uma falsa alegação de prova.

## **Veredicto desta tentativa**

O limite inferior exato continua aberto:

L(q)≤copt(q)≤c∗(q).\\boxed{ L(q)\\le c\_{\\mathrm{opt}}(q)\\le c\_\*(q). }L(q)≤copt​(q)≤c∗​(q).​

A nova redução mostra, porém, que o próximo passo não é mais vagamente “procurar outra configuração”. É uma das seguintes tarefas bem definidas:

1. provar a desigualdade polinomial cúbica no domínio tridimensional;  
2. encontrar uma identidade Positivstellensatz no corpo Q(c∗)\\mathbb Q(c\_\*)Q(c∗​);  
3. executar e arredondar uma relaxação momento-SOS;  
4. classificar exatamente todos os estratos KKT;  
5. realizar uma verificação intervalar global após remover rotações.

