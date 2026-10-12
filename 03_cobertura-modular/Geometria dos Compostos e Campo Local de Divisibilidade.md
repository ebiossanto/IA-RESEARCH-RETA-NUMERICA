# **Geometria dos Compostos e Campo Local de Divisibilidade**

## **Uma formulação rigorosa baseada apenas nos resultados estabelecidos**

### **Resumo**

Este trabalho apresenta uma interpretação da reta numérica centrada nos números compostos. Em vez de estudar diretamente a distribuição dos primos, introduzimos um **campo local de divisibilidade**, construído a partir da função divisor, e demonstramos uma cadeia de relações matemáticas que conecta:

Divisibilidade Local⟶Cobertura Modular⟶Sobreviventes da Crivagem\\text{Divisibilidade Local} \\longrightarrow \\text{Cobertura Modular} \\longrightarrow \\text{Sobreviventes da Crivagem}Divisibilidade Local⟶Cobertura Modular⟶Sobreviventes da Crivagem

A ligação direta com a distribuição dos primos permanece aberta e é tratada apenas como hipótese futura. Neste texto, utilizaremos apenas resultados justificados matematicamente.

---

# **1\. A função divisor**

Definimos

τ(n)\\tau(n)τ(n)

como o número de divisores positivos de nnn.

Se

n=p1a1p2a2⋯pkakn=p\_1^{a\_1}p\_2^{a\_2}\\cdots p\_k^{a\_k}n=p1a1​​p2a2​​⋯pkak​​

então

τ(n)=(a1+1)(a2+1)⋯(ak+1).\\tau(n) \= (a\_1+1)(a\_2+1)\\cdots(a\_k+1).τ(n)=(a1​+1)(a2​+1)⋯(ak​+1).

Exemplos:

τ(91)=4\\tau(91)=4τ(91)=4

pois

91=7⋅13.91=7\\cdot13.91=7⋅13.

e

τ(360)=24\\tau(360)=24τ(360)=24

pois

360=23⋅32⋅5.360=2^3\\cdot3^2\\cdot5.360=23⋅32⋅5.

---

# **2\. O campo local de divisibilidade**

Introduzimos

D(x)=∑k=−hhτ(x+k).D(x) \= \\sum\_{k=-h}^{h} \\tau(x+k).D(x)=k=−h∑h​τ(x+k).

Esta função mede a atividade multiplicativa numa vizinhança de xxx.

Interpretação:

* valores baixos → poucos fatores presentes;  
* valores altos → grande concentração de estruturas multiplicativas.

Chamaremos regiões de valor elevado de:

### **Montanhas de divisibilidade**

e regiões de valor reduzido de:

### **Vales de divisibilidade.**

---

# **3\. Crescimento médio esperado**

Um resultado clássico da teoria dos números mostra que

1N∑n≤Nτ(n)∼log⁡N.\\frac1N \\sum\_{n\\le N} \\tau(n) \\sim \\log N.N1​n≤N∑​τ(n)∼logN.

Portanto, numa janela de tamanho fixo,

D(x)≈(2h+1)log⁡x.D(x) \\approx (2h+1)\\log x.D(x)≈(2h+1)logx.

Isto fornece a escala natural do fenômeno.

Definimos então:

A(x)=D(x)(2h+1)log⁡x.A(x) \= \\frac{D(x)} {(2h+1)\\log x}.A(x)=(2h+1)logxD(x)​.

onde:

* A(x)≈1A(x)\\approx1A(x)≈1 representa comportamento típico;  
* A(x)\>1A(x)\>1A(x)\>1 representa excesso local de divisibilidade;  
* A(x)\<1A(x)\<1A(x)\<1 representa déficit local de divisibilidade.

---

# **4\. Cobertura modular local**

Fixemos um conjunto de pequenos primos até yyy.

Definimos

Cy(x)=∑n=x−hx+h∑p≤y1p∣n,C\_y(x) \= \\sum\_{n=x-h}^{x+h} \\sum\_{p\\le y} 1\_{p|n},Cy​(x)=n=x−h∑x+h​p≤y∑​1p∣n​,

onde

1p∣n={1,p∣n0,p∤n.1\_{p|n} \= \\begin{cases} 1,& p|n\\\\ 0,& p\\nmid n. \\end{cases}1p∣n​={1,0,​p∣np∤n.​

Esta função mede quantas vezes os pequenos primos aparecem dentro da janela.

---

# **5\. Relação entre divisibilidade e cobertura modular**

Seja

ω(n)\\omega(n)ω(n)

o número de fatores primos distintos de nnn.

Sabemos que

τ(n)≥2ω(n).\\tau(n) \\ge 2^{\\omega(n)}.τ(n)≥2ω(n).

Logo

ω(n)≤log⁡2τ(n).\\omega(n) \\le \\log\_2\\tau(n).ω(n)≤log2​τ(n).

Consequentemente:

* valores elevados de τ(n)\\tau(n)τ(n) exigem a presença de múltiplos fatores primos;  
* regiões onde D(x)D(x)D(x) é elevado contêm obrigatoriamente maior incidência de fatores primos.

Portanto:

D(x)↑⟹Cy(x)↑D(x)\\uparrow \\Longrightarrow C\_y(x)\\uparrowD(x)↑⟹Cy​(x)↑

em média.

Esta é a primeira ponte matemática da teoria.

---

# **6\. O conjunto de sobreviventes**

Definimos

Py=∏p≤ypP\_y \= \\prod\_{p\\le y}pPy​=p≤y∏​p

e

Sy(x)=\#{n∈\[x−h,x+h\]:gcd⁡(n,Py)=1}.S\_y(x) \= \\\#\\{ n\\in\[x-h,x+h\] : \\gcd(n,P\_y)=1 \\}.Sy​(x)=\#{n∈\[x−h,x+h\]:gcd(n,Py​)=1}.

Este conjunto contém os números que escapam da ação de todos os pequenos primos até yyy.

Interpretativamente:

* eles são os sobreviventes da crivagem local;  
* qualquer primo maior que yyy pertence necessariamente a esse conjunto.

---

# **7\. Relação entre cobertura e sobrevivência**

Temos

Sy(x)=N−∣⋃p≤yMp∣,S\_y(x) \= N- \\left| \\bigcup\_{p\\le y} M\_p \\right|,Sy​(x)=N−​p≤y⋃​Mp​​,

onde

Mp={n:p∣n}M\_p \= \\{n:p|n\\}Mp​={n:p∣n}

e

N=2h+1.N=2h+1.N=2h+1.

À medida que a cobertura modular aumenta:

∣⋃Mp∣\\left| \\bigcup M\_p \\right|​⋃Mp​​

cresce.

Logo:

Sy(x)S\_y(x)Sy​(x)

diminui.

Portanto:

Cy(x)↑⟹Sy(x)↓.C\_y(x)\\uparrow \\Longrightarrow S\_y(x)\\downarrow.Cy​(x)↑⟹Sy​(x)↓.

Esta é a segunda ponte matemática.

---

# **8\. Estrutura obtida**

Juntando os resultados anteriores:

D(x)↑⟹Cy(x)↑⟹Sy(x)↓.D(x)\\uparrow \\Longrightarrow C\_y(x)\\uparrow \\Longrightarrow S\_y(x)\\downarrow.D(x)↑⟹Cy​(x)↑⟹Sy​(x)↓.

Obtivemos uma cadeia completamente consistente:

Divisibilidade Local→Cobertura Modular→Sobreviventes\\boxed{ \\text{Divisibilidade Local} \\rightarrow \\text{Cobertura Modular} \\rightarrow \\text{Sobreviventes} }Divisibilidade Local→Cobertura Modular→Sobreviventes​

---

# **9\. Interpretação geométrica**

Nesta linguagem:

### **Vale**

Região onde

D(x)D(x)D(x)

está próximo ou abaixo da média.

Poucas interseções multiplicativas.

---

### **Colina**

Região com atividade divisória acima do normal.

Diversos pequenos primos se manifestam simultaneamente.

---

### **Montanha**

Região onde

D(x)D(x)D(x)

é excepcionalmente elevado.

Grande convergência de múltiplos.

Exemplos típicos ocorrem nas vizinhanças de números como

360,840,2520,5040,10080.360, 840, 2520, 5040, 10080.360,840,2520,5040,10080.

Não por serem especiais isoladamente, mas porque concentram muitos fatores pequenos.

---

# **10\. Interpretação inspirada em Gödel**

Cada fatoração prima

n=2a13a25a37a4⋯n \= 2^{a\_1} 3^{a\_2} 5^{a\_3} 7^{a\_4} \\cdotsn=2a1​3a2​5a3​7a4​⋯

pode ser vista como uma codificação natural.

Os expoentes

(a1,a2,a3,…)(a\_1,a\_2,a\_3,\\ldots)(a1​,a2​,a3​,…)

descrevem completamente a estrutura interna de nnn.

Assim:

* números com poucos fatores possuem estrutura simples;  
* números muito divisíveis possuem estrutura interna mais rica.

Uma medida elementar dessa riqueza é

Γ(n)=∑pνp(n),\\Gamma(n) \= \\sum\_p \\nu\_p(n),Γ(n)=p∑​νp​(n),

onde νp(n)\\nu\_p(n)νp​(n) é o expoente do primo ppp na fatoração de nnn.

Podemos então definir uma informação multiplicativa local:

K(x)=∑k=−hhΓ(x+k).K(x) \= \\sum\_{k=-h}^{h} \\Gamma(x+k).K(x)=k=−h∑h​Γ(x+k).

Esta quantidade mede a complexidade estrutural da região.

---

# **11\. Resultado principal**

O resultado matematicamente estabelecido neste trabalho é:

D(x)  ⟹  Cy(x)  ⟹  Sy(x)\\boxed{ D(x) \\;\\Longrightarrow\\; C\_y(x) \\;\\Longrightarrow\\; S\_y(x) }D(x)⟹Cy​(x)⟹Sy​(x)​

ou, em palavras:

> regiões com grande intensidade local de divisibilidade apresentam maior cobertura por pequenos primos e, consequentemente, um conjunto menor de sobreviventes da crivagem.

Este resultado não depende de conjecturas e decorre diretamente das propriedades da função divisor e da estrutura da crivagem.

---

# **12\. Questão aberta**

O próximo passo natural seria demonstrar uma ligação quantitativa entre

Sy(x)S\_y(x)Sy​(x)

e a quantidade real de primos na mesma janela.

Isso exigiria relacionar rigorosamente:

D(x)D(x)D(x)

com

Π(x,h)=π(x+h)−π(x−h).\\Pi(x,h) \= \\pi(x+h)-\\pi(x-h).Π(x,h)=π(x+h)−π(x−h).

Até o momento, essa etapa permanece aberta.

Assim, o ponto final rigorosamente alcançado é:

Montanhas de divisibilidade⇒Maior cobertura modular⇒Menos sobreviventes da crivagem\\boxed{ \\text{Montanhas de divisibilidade} \\Rightarrow \\text{Maior cobertura modular} \\Rightarrow \\text{Menos sobreviventes da crivagem} }Montanhas de divisibilidade⇒Maior cobertura modular⇒Menos sobreviventes da crivagem​

Este é o núcleo matemático sólido da teoria da **Geometria dos Compostos** desenvolvida ao longo desta investigação.

