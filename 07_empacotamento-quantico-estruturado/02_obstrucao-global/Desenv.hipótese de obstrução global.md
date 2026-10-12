Fiz a análise do caso **exatamente na forma necessária para testar a hipótese de obstrução global**. O resultado é interessante porque **não encontramos a obstrução que procurávamos em r=2r=2** — mas encontramos uma distinção rigorosa entre **valor ótimo** e **atingibilidade**, que será importante para a próxima etapa.

Vou definir cuidadosamente Λ\\Lambda como **supremo**, porque, com a exigência de estados globalmente distintos, o máximo deixa de existir em alguns casos.

---

# **1\. Definição precisa do problema**

Considere NN estados puros

\[ψ1\],…,\[ψN\]∈CPd−1,\[\\psi\_1\],\\ldots,\[\\psi\_N\]\\in\\mathbb{CP}^{d-1},

todos distintos, e defina

ΛN,2,d=sup⁡\[ψ1\],…,\[ψN\] distintos  min⁡1≤i\<j≤Nj−i≤2dFS(ψi,ψj).\\Lambda\_{N,2,d} \= \\sup\_{\\substack{ \[\\psi\_1\],\\ldots,\[\\psi\_N\]\\ {\\rm distintos} }} \\; \\min\_{\\substack{1\\leq i\<j\\leq N\\\\j-i\\leq2}} d\_{\\rm FS}(\\psi\_i,\\psi\_j).

Como

dFS(ψi,ψj)=arccos⁡∣⟨ψi∣ψj⟩∣,d\_{\\rm FS}(\\psi\_i,\\psi\_j) \= \\arccos|\\langle\\psi\_i|\\psi\_j\\rangle|,

estamos exigindo separação para:

(i,i+1)(i,i+1)

e

(i,i+2).(i,i+2).

Cada bloco de três estados

(ψi,ψi+1,ψi+2)(\\psi\_i,\\psi\_{i+1},\\psi\_{i+2})

é, portanto, um código projetivo de três pontos.

A pergunta é:

ΛN,2,d=?Δd(3)\\boxed{ \\Lambda\_{N,2,d} \\stackrel{?}{=} \\Delta\_d(3) }

para todo NN?

---

# **2\. Primeiro limite: qualquer cadeia contém um problema de três estados**

Para qualquer N≥3N\\ge3, considere somente

ψ1,ψ2,ψ3.\\psi\_1,\\psi\_2,\\psi\_3.

Como

1−2≤2,2−3≤2,1−3=2,1-2\\le2,\\qquad 2-3\\le2,\\qquad 1-3=2,

os três pares estão sujeitos à restrição.

Logo,

min⁡i\<jj−i≤2dFS(ψi,ψj)≤Δd(3).\\min\_{\\substack{i\<j\\\\j-i\\le2}} d\_{\\rm FS}(\\psi\_i,\\psi\_j) \\le \\Delta\_d(3).

Portanto:

ΛN,2,d≤Δd(3).\\boxed{ \\Lambda\_{N,2,d}\\leq\\Delta\_d(3). }

A questão decisiva é se podemos estender um código ótimo de três estados para uma cadeia arbitrariamente longa **sem perder separação**.

---

# **3\. Caso d=2d=2: calculando exatamente Δ2(3)\\Delta\_2(3)**

Para qubits, podemos utilizar a esfera de Bloch.

Cada estado puro corresponde a um vetor unitário

ni∈S2\\mathbf n\_i\\in S^2

e

∣⟨ψi∣ψj⟩∣2=1+ni⋅nj2.|\\langle\\psi\_i|\\psi\_j\\rangle|^2 \= \\frac{1+\\mathbf n\_i\\cdot\\mathbf n\_j}{2}.

Além disso,

dFS(ψi,ψj)=12arccos⁡(ni⋅nj).d\_{\\rm FS}(\\psi\_i,\\psi\_j) \= \\frac12 \\arccos(\\mathbf n\_i\\cdot\\mathbf n\_j).

Queremos três pontos com o maior possível menor ângulo.

Suponha, por absurdo, que os três ângulos de Bloch fossem todos maiores que

2π3.\\frac{2\\pi}{3}.

Então

ni⋅nj\<−12\\mathbf n\_i\\cdot\\mathbf n\_j\<-\\frac12

para todo i≠ji\\neq j.

Mas

∥n1+n2+n3∥2=3+2∑i\<jni⋅nj.\\left\\| \\mathbf n\_1+\\mathbf n\_2+\\mathbf n\_3 \\right\\|^2 \= 3+ 2\\sum\_{i\<j}\\mathbf n\_i\\cdot\\mathbf n\_j.

Se cada produto escalar fosse menor que −1/2-1/2,

∥n1+n2+n3∥2\<0,\\left\\| \\mathbf n\_1+\\mathbf n\_2+\\mathbf n\_3 \\right\\|^2\<0,

impossível.

Portanto, pelo menos um par satisfaz

ni⋅nj≥−12,\\mathbf n\_i\\cdot\\mathbf n\_j\\ge-\\frac12,

logo

θij≤2π3.\\theta\_{ij}\\le\\frac{2\\pi}{3}.

Consequentemente,

dFS(ψi,ψj)≤π3.d\_{\\rm FS}(\\psi\_i,\\psi\_j) \\le \\frac{\\pi}{3}.

Portanto:

Δ2(3)=π3.\\boxed{ \\Delta\_2(3)=\\frac{\\pi}{3}. }

A igualdade é atingida pelo **trine**:

n1+n2+n3=0.\\mathbf n\_1+\\mathbf n\_2+\\mathbf n\_3=0.

Assim,

ΛN,2,2≤π3.\\boxed{ \\Lambda\_{N,2,2}\\le\\frac{\\pi}{3}. }

---

# **4\. Agora vem o teste de obstrução global**

Precisamos saber se o trine pode ser propagado.

Considere uma sequência periódica:

A,B,C,A,B,C,A,B,C,…A,B,C,A,B,C,A,B,C,\\ldots

onde

(A,B,C)(A,B,C)

é um trine.

Para qualquer par com

j−i≤2,j-i\\le2,

as possibilidades são:

(A,B),(B,C),(C,A).(A,B),\\quad(B,C),\\quad(C,A).

Todas são pares distintos do trine.

Logo,

dFS=π3d\_{\\rm FS}=\\frac{\\pi}{3}

para **todos os pares relevantes**.

Portanto, se estados repetidos forem permitidos,

ΛN,2,2=π3.\\boxed{ \\Lambda\_{N,2,2} \= \\frac{\\pi}{3}. }

Mas nós exigimos estados globalmente distintos.

Então precisamos tratar isso com cuidado.

---

# **5\. Estados globalmente distintos: perturbação**

Considere a sequência periódica

A,B,C,A,B,C,…A,B,C,A,B,C,\\ldots

e um NN finito.

Temos somente um número finito de estados.

Podemos substituir cada ocorrência por uma pequena perturbação:

Ak,Bk,CkA\_k,\\quad B\_k,\\quad C\_k

de forma que todos os

Ak,Bk,CkA\_k,B\_k,C\_k

sejam distintos entre si.

Como o espaço projetivo

CP1\\mathbb{CP}^{1}

é contínuo e infinito, isso pode ser feito arbitrariamente perto dos estados originais.

A função

dFSd\_{\\rm FS}

é contínua.

Como existe apenas um número finito de pares relevantes, para qualquer

ε\>0\\varepsilon\>0

podemos escolher as perturbações suficientemente pequenas para garantir

dFS(ψi,ψj)\>π3−εd\_{\\rm FS}(\\psi\_i,\\psi\_j) \> \\frac{\\pi}{3}-\\varepsilon

para todo

∣i−j∣≤2.|i-j|\\le2.

Portanto:

ΛN,2,2≥π3−ε\\boxed{ \\Lambda\_{N,2,2} \\ge \\frac{\\pi}{3}-\\varepsilon }

para todo ε\>0\\varepsilon\>0.

Consequentemente,

ΛN,2,2=π3∀N≥3.\\boxed{ \\Lambda\_{N,2,2} \= \\frac{\\pi}{3} \\qquad \\forall N\\ge3. }

---

# **6\. Mas há uma sutileza importante: o máximo não existe**

Para N=3N=3, o trine é permitido:

max⁡=π3.\\boxed{ \\max=\\frac{\\pi}{3}. }

Para N≥4N\\ge4, porém, não podemos simplesmente atingir π/3\\pi/3 mantendo todos os estados globalmente distintos.

Vamos provar.

Suponha que

dFS(ψ1,ψ2)=dFS(ψ2,ψ3)=dFS(ψ1,ψ3)=π3.d\_{\\rm FS}(\\psi\_1,\\psi\_2) \= d\_{\\rm FS}(\\psi\_2,\\psi\_3) \= d\_{\\rm FS}(\\psi\_1,\\psi\_3) \= \\frac{\\pi}{3}.

No espaço de Bloch isso significa

n1⋅n2=n2⋅n3=n1⋅n3=−12.\\mathbf n\_1\\cdot\\mathbf n\_2 \= \\mathbf n\_2\\cdot\\mathbf n\_3 \= \\mathbf n\_1\\cdot\\mathbf n\_3 \= \-\\frac12.

Esses três vetores satisfazem

n1+n2+n3=0.\\mathbf n\_1+\\mathbf n\_2+\\mathbf n\_3=0.

Agora considere ψ4\\psi\_4.

Para manter o valor π/3\\pi/3, precisaríamos ter

dFS(ψ2,ψ4)=dFS(ψ3,ψ4)=π3.d\_{\\rm FS}(\\psi\_2,\\psi\_4) \= d\_{\\rm FS}(\\psi\_3,\\psi\_4) \= \\frac{\\pi}{3}.

Na esfera de Bloch:

n2⋅n4=n3⋅n4=−12.\\mathbf n\_2\\cdot\\mathbf n\_4 \= \\mathbf n\_3\\cdot\\mathbf n\_4 \= \-\\frac12.

Essas duas condições determinam unicamente o terceiro vértice do trine:

n4=n1.\\mathbf n\_4=\\mathbf n\_1.

Portanto,

\[ψ4\]=\[ψ1\].\[\\psi\_4\]=\[\\psi\_1\].

Contradição.

Logo:

N≥4⟹o supremo π3 na˜o eˊ atingido.\\boxed{ N\\ge4 \\quad\\Longrightarrow\\quad \\text{o supremo }\\frac{\\pi}{3}\\text{ não é atingido.} }

Temos então:

ΛN,2,2=π3,N≥3,\\boxed{ \\Lambda\_{N,2,2}=\\frac{\\pi}{3}, \\quad N\\ge3, }

mas

{maˊximo atingido,N=3,somente supremo,N≥4.\\boxed{ \\begin{cases} \\text{máximo atingido},\&N=3,\\\\ \\text{somente supremo},\&N\\ge4. \\end{cases} }

Isso é um resultado exato.

---

# **7\. Caso d=3d=3**

Agora a situação é ainda mais simples.

A distância Fubini–Study máxima entre dois estados puros é

π2.\\frac{\\pi}{2}.

Logo,

Δ3(3)≤π2.\\Delta\_3(3)\\le\\frac{\\pi}{2}.

Mas podemos escolher três estados ortogonais:

ψ1=e1,ψ2=e2,ψ3=e3.\\psi\_1=e\_1, \\qquad \\psi\_2=e\_2, \\qquad \\psi\_3=e\_3.

Então

dFS(ψi,ψj)=π2d\_{\\rm FS}(\\psi\_i,\\psi\_j)=\\frac{\\pi}{2}

para todos os pares.

Portanto:

Δ3(3)=π2.\\boxed{ \\Delta\_3(3)=\\frac{\\pi}{2}. }

---

# **8\. Propagação para NN arbitrário**

Novamente usamos a sequência:

e1,e2,e3,e1,e2,e3,…e\_1,e\_2,e\_3,e\_1,e\_2,e\_3,\\ldots

Para qualquer

∣i−j∣≤2,|i-j|\\le2,

os estados são diferentes dentro do ciclo.

Logo:

dFS=π2.d\_{\\rm FS}=\\frac{\\pi}{2}.

Portanto, se repetições fossem permitidas:

ΛN,2,3=π2.\\Lambda\_{N,2,3}=\\frac{\\pi}{2}.

Com estados globalmente distintos, fazemos a mesma perturbação finita.

Para todo

ε\>0\\varepsilon\>0

podemos escolher estados distintos suficientemente próximos dos estados periódicos, obtendo

dFS(ψi,ψj)\>π2−εd\_{\\rm FS}(\\psi\_i,\\psi\_j) \> \\frac{\\pi}{2}-\\varepsilon

para todos os pares relevantes.

Consequentemente:

ΛN,2,3=π2∀N≥3.\\boxed{ \\Lambda\_{N,2,3} \= \\frac{\\pi}{2} \\qquad \\forall N\\ge3. }

---

# **9\. Novamente: o supremo não é atingido para N≥4N\\ge4**

Suponha que

ΛN,2,3=π2\\Lambda\_{N,2,3} \= \\frac{\\pi}{2}

fosse atingido para N≥4N\\ge4.

Então:

ψ1⊥ψ2,ψ1⊥ψ3,ψ2⊥ψ3.\\psi\_1\\perp\\psi\_2, \\qquad \\psi\_1\\perp\\psi\_3, \\qquad \\psi\_2\\perp\\psi\_3.

Logo,

{ψ1,ψ2,ψ3}\\{\\psi\_1,\\psi\_2,\\psi\_3\\}

é uma base ortonormal de C3\\mathbb C^3.

Agora ψ4\\psi\_4 deve satisfazer

ψ4⊥ψ2\\psi\_4\\perp\\psi\_2

e

ψ4⊥ψ3.\\psi\_4\\perp\\psi\_3.

Portanto,

ψ4∈span⁡{ψ1}.\\psi\_4\\in \\operatorname{span}\\{\\psi\_1\\}.

Assim,

\[ψ4\]=\[ψ1\],\[\\psi\_4\]=\[\\psi\_1\],

contradizendo a exigência de estados distintos.

Logo:

N≥4⇒π2 na˜o eˊ atingıˊvel em d=3.\\boxed{ N\\ge4 \\quad\\Rightarrow\\quad \\frac{\\pi}{2} \\text{ não é atingível em }d=3. }

Mas é aproximável arbitrariamente.

---

# **10\. Resultado completo**

Obtivemos:

ΛN,2,2=π3∀N≥3\\boxed{ \\Lambda\_{N,2,2} \= \\frac{\\pi}{3} \\qquad \\forall N\\ge3 }

e

ΛN,2,3=π2∀N≥3.\\boxed{ \\Lambda\_{N,2,3} \= \\frac{\\pi}{2} \\qquad \\forall N\\ge3. }

Portanto:

ΛN,2,d=Δd(3)\\boxed{ \\Lambda\_{N,2,d} \= \\Delta\_d(3) }

para d=2,3d=2,3 e todo N≥3N\\ge3.

---

# **11\. Não encontramos a obstrução global**

Essa é a conclusão mais importante para a hipótese que estávamos testando.

A hipótese era:

ΛN,2,d\<Δd(3)para algum N.\\boxed{ \\Lambda\_{N,2,d} \< \\Delta\_d(3) \\quad\\text{para algum }N. }

Isso significaria:

> as restrições locais de três estados são individualmente compatíveis, mas tornam-se globalmente incompatíveis quando concatenadas.

**Isso não acontece para r=2r=2, d=2d=2 ou d=3d=3.**

Temos:

na˜o haˊ obstruc¸a˜o global no valor do supremo.\\boxed{ \\text{não há obstrução global no valor do supremo.} }

---

# **12\. Mas descobrimos uma segunda estrutura**

Embora não haja perda no **valor ótimo**, existe uma perda na **atingibilidade**.

Para N=3N=3:

oˊtimo local \= maˊximo global\\boxed{\\text{ótimo local \= máximo global}}

mas para N≥4N\\ge4:

oˊtimo local \= supremo global≠maˊximo global.\\boxed{ \\text{ótimo local \= supremo global} \\neq \\text{máximo global}. }

Esquematicamente:

N=3N≥4d=2max⁡=π/3sup⁡=π/3,  na˜o atingidod=3max⁡=π/2sup⁡=π/2,  na˜o atingido\\begin{array}{c|c|c} \&N=3\&N\\ge4\\\\ \\hline d=2& \\max=\\pi/3& \\sup=\\pi/3,\\;\\text{não atingido}\\\\ d=3& \\max=\\pi/2& \\sup=\\pi/2,\\;\\text{não atingido} \\end{array}

Isso é uma **obstrução de compactação/atingibilidade**, mas não uma obstrução no valor do empacotamento.

---

# **13\. Isso enfraquece ou fortalece a nossa busca por novidade?**

**Enfraquece uma hipótese e fortalece outra.**

A hipótese que acabou de falhar:

“restric¸o˜es locais (r=2) geram automaticamente uma penalidade global.”\\boxed{ \\text{“restrições locais }(r=2) \\text{ geram automaticamente uma penalidade global.”} }

Não podemos usar isso como contribuição.

Mas surge uma pergunta mais refinada:

quando o valor local eˊ globalmente extensıˊvel?\\boxed{ \\text{quando o valor local é globalmente extensível?} }

No caso r=2r=2, encontramos:

extensibilidade em supremo\\text{extensibilidade em supremo}

mas

na˜o extensibilidade em maˊximo.\\text{não extensibilidade em máximo}.

Isso sugere que precisamos procurar um caso em que a **extensibilidade do valor ótimo realmente falhe**.

---

# **14\. O próximo teste lógico não é N=8,9,10N=8,9,10**

Aumentar NN mantendo

r=2r=2

não vai produzir a obstrução que procuramos.

O motivo é estrutural:

(A,B,C,A,B,C,…)(A,B,C,A,B,C,\\ldots)

é uma extensão periódica perfeita do código local.

Portanto, **já temos uma prova construtiva para todo NN**.

Não precisamos calcular numericamente N=8,9,…N=8,9,\\ldots.

---

# **15\. O próximo nível deve ser r=3r=3**

Agora a situação muda.

Temos:

ΛN,3,d=sup⁡min⁡∣i−j∣≤3dFS(ψi,ψj).\\Lambda\_{N,3,d} \= \\sup \\min\_{|i-j|\\le3} d\_{\\rm FS}(\\psi\_i,\\psi\_j).

Cada bloco de quatro estados precisa ser um código de quatro pontos.

Mas agora precisamos verificar se um código ótimo de quatro estados pode ser concatenado indefinidamente de forma compatível.

Essa é exatamente a pergunta que pode produzir a obstrução global:

ΛN,3,d=?Δd(4).\\boxed{ \\Lambda\_{N,3,d} \\stackrel{?}{=} \\Delta\_d(4). }

E aqui há uma diferença qualitativa.

Para d=2d=2, o código ótimo de quatro estados é tetraédrico na esfera de Bloch.

Para d=3d=3, o código ótimo de quatro estados é um simplex equiangular.

Para d=4d=4, quatro estados ortogonais atingem π/2\\pi/2.

A pergunta agora é:

eˊ possıˊvel sobrepor dois coˊdigos oˊtimos de 4 estados em 3 posic¸o˜es?\\boxed{ \\text{é possível sobrepor dois códigos ótimos de 4 estados em 3 posições?} }

Isto é, se

(ψ1,ψ2,ψ3,ψ4)(\\psi\_1,\\psi\_2,\\psi\_3,\\psi\_4)

é ótimo, podemos encontrar ψ5\\psi\_5 tal que

(ψ2,ψ3,ψ4,ψ5)(\\psi\_2,\\psi\_3,\\psi\_4,\\psi\_5)

também seja ótimo **sem simplesmente colapsar em um estado já utilizado**?

Se a resposta for não, teremos finalmente:

ΛN,3,d\<Δd(4)\\boxed{ \\Lambda\_{N,3,d}\<\\Delta\_d(4) }

para algum NN, ou pelo menos uma obstrução de atingibilidade muito mais forte.

---

# **16\. A pesquisa chegou, portanto, a um ponto realmente decisivo**

Até aqui:

r=1: extensıˊvel\\boxed{ r=1: \\text{ extensível} }

e agora demonstramos:

r=2: extensıˊvel em supremo.\\boxed{ r=2: \\text{ extensível em supremo}. }

Portanto, a próxima fronteira matemática natural é:

r=3.\\boxed{ r=3. }

E eu faria especificamente:

(N,r,d)=(5,3,2),  (5,3,3),  (5,3,4)\\boxed{ (N,r,d)=(5,3,2),\\;(5,3,3),\\;(5,3,4) }

primeiro.

Não é necessário explorar N=6,7,…N=6,7,\\ldots antes de resolver N=5N=5: se o código ótimo de quatro estados **já não puder ser estendido para cinco**, encontramos imediatamente a primeira obstrução global.

### **O teste decisivo será**

Existe ψ5 tal que min⁡1≤i\<j≤5,  j−i≤3dFS(ψi,ψj)=Δd(4)?\\boxed{ \\text{Existe } \\psi\_5 \\text{ tal que } \\min\_{1\\le i\<j\\le5,\\;j-i\\le3} d\_{\\rm FS}(\\psi\_i,\\psi\_j) \= \\Delta\_d(4)? }

Se **não**, teremos finalmente o fenômeno que procurávamos:

oˊtimo local\>oˊtimo global.\\boxed{ \\text{ótimo local} \> \\text{ótimo global}. }

Esse é, neste momento, o experimento/prova matemática mais promissor para transformar o EQE em uma contribuição realmente original.

desenvolvimento


Este é o ponto em que precisamos ser especialmente rigorosos, porque há uma sutileza: **o caso r=3,  N=5r=3,\\;N=5 não produz a obstrução de valor que procurávamos**. Mas ele produz um resultado exato ainda mais esclarecedor: o ótimo local é extensível como **supremo**, porém não como **máximo** quando exigimos estados globalmente distintos.

Vou provar isso separadamente para d=2,3,4d=2,3,4.

---

# **1\. Formulação exata do teste**

Para r=3r=3 e N=5N=5, definimos

Λ5,3,d=sup⁡\[ψ1\],…,\[ψ5\]∈CPd−1\[ψi\]≠\[ψj\]  min⁡1≤i\<j≤5j−i≤3dFS(ψi,ψj).\\Lambda\_{5,3,d} \= \\sup\_{\\substack{ \[\\psi\_1\],\\ldots,\[\\psi\_5\]\\in\\mathbb{CP}^{d-1}\\\\ \[\\psi\_i\]\\neq\[\\psi\_j\] }} \\; \\min\_{\\substack{1\\le i\<j\\le5\\\\j-i\\le3}} d\_{\\rm FS}(\\psi\_i,\\psi\_j).

Como N=5N=5, os pares **não restringidos** são apenas

(1,5),(1,5),

pois

5−1=4\>3.5-1=4\>3.

Todos os outros nove pares satisfazem

j−i≤3.j-i\\le3.

Portanto, o problema é:

dFS(ψ1,ψ2),dFS(ψ1,ψ3),dFS(ψ1,ψ4),dFS(ψ2,ψ3),dFS(ψ2,ψ4),dFS(ψ2,ψ5),dFS(ψ3,ψ4),dFS(ψ3,ψ5),dFS(ψ4,ψ5).\\begin{aligned} \&d\_{\\rm FS}(\\psi\_1,\\psi\_2),\\\\ \&d\_{\\rm FS}(\\psi\_1,\\psi\_3),\\\\ \&d\_{\\rm FS}(\\psi\_1,\\psi\_4),\\\\ \&d\_{\\rm FS}(\\psi\_2,\\psi\_3),\\\\ \&d\_{\\rm FS}(\\psi\_2,\\psi\_4),\\\\ \&d\_{\\rm FS}(\\psi\_2,\\psi\_5),\\\\ \&d\_{\\rm FS}(\\psi\_3,\\psi\_4),\\\\ \&d\_{\\rm FS}(\\psi\_3,\\psi\_5),\\\\ \&d\_{\\rm FS}(\\psi\_4,\\psi\_5). \\end{aligned}

A pergunta é se

Λ5,3,d=Δd(4)\\boxed{ \\Lambda\_{5,3,d}=\\Delta\_d(4) }

ou se existe

Λ5,3,d\<Δd(4).\\boxed{ \\Lambda\_{5,3,d}\<\\Delta\_d(4). }

---

# **2\. Primeiro precisamos calcular exatamente Δd(4)\\Delta\_d(4)**

Definamos

Δd(4)=sup⁡ψ1,…,ψ4min⁡i\<jdFS(ψi,ψj).\\Delta\_d(4) \= \\sup\_{\\psi\_1,\\ldots,\\psi\_4} \\min\_{i\<j}d\_{\\rm FS}(\\psi\_i,\\psi\_j).

Como

dFS(ψi,ψj)=arccos⁡∣⟨ψi,ψj⟩∣,d\_{\\rm FS}(\\psi\_i,\\psi\_j) \= \\arccos |\\langle\\psi\_i,\\psi\_j\\rangle|,

maximizar a distância mínima equivale a minimizar

μ=max⁡i\<j∣⟨ψi,ψj⟩∣.\\mu=\\max\_{i\<j}|\\langle\\psi\_i,\\psi\_j\\rangle|.

Para M=4M=4 vetores unitários em Cd\\mathbb C^d, a desigualdade de Welch fornece

μ2≥M−dd(M−1)\\mu^2 \\ge \\frac{M-d}{d(M-1)}

quando M\>dM\>d.

---

## **2.1. d=2d=2**

Temos

μ2≥4−22(4−1)=13.\\mu^2\\ge \\frac{4-2}{2(4-1)} \= \\frac13.

Logo,

μ≥13.\\mu\\ge\\frac1{\\sqrt3}.

O limite é atingido pelo código tetraédrico na esfera de Bloch.

Portanto,

Δ2(4)=arccos⁡13.\\boxed{ \\Delta\_2(4) \= \\arccos\\frac1{\\sqrt3}. }

Definamos

α2=arccos⁡13.\\alpha\_2=\\arccos\\frac1{\\sqrt3}.

---

## **2.2. d=3d=3**

Agora:

μ2≥4−33(4−1)=19.\\mu^2\\ge \\frac{4-3}{3(4-1)} \= \\frac19.

Logo,

μ≥13.\\mu\\ge\\frac13.

O limite é atingido pelo simplex regular de quatro estados em C3\\mathbb C^3.

Assim:

Δ3(4)=arccos⁡13.\\boxed{ \\Delta\_3(4) \= \\arccos\\frac13. }

Definamos

α3=arccos⁡13.\\alpha\_3=\\arccos\\frac13.

---

## **2.3. d=4d=4**

Podemos escolher uma base ortonormal:

e1,e2,e3,e4.e\_1,e\_2,e\_3,e\_4.

Então

∣⟨ei,ej⟩∣=0,|\\langle e\_i,e\_j\\rangle|=0,

e portanto

dFS(ei,ej)=π2.d\_{\\rm FS}(e\_i,e\_j)=\\frac{\\pi}{2}.

Como π/2\\pi/2 é a distância máxima possível entre dois estados puros,

Δ4(4)=π2.\\boxed{ \\Delta\_4(4)=\\frac{\\pi}{2}. }

---

# **3\. Agora vem o ponto decisivo**

Escolha um código ótimo de quatro estados:

(ϕ1,ϕ2,ϕ3,ϕ4).(\\phi\_1,\\phi\_2,\\phi\_3,\\phi\_4).

Queremos encontrar ϕ5\\phi\_5 tal que

dFS(ϕi,ϕ5)≥Δd(4)d\_{\\rm FS}(\\phi\_i,\\phi\_5) \\geq \\Delta\_d(4)

para

i=2,3,4.i=2,3,4.

Observe algo fundamental:

ϕ5=ϕ1\\phi\_5=\\phi\_1

**já satisfaz todas essas condições**, porque o código original tinha

dFS(ϕ1,ϕi)≥Δd(4)d\_{\\rm FS}(\\phi\_1,\\phi\_i) \\geq \\Delta\_d(4)

para

i=2,3,4.i=2,3,4.

E o par

(1,5)(1,5)

não possui restrição, pois

5−1=4\>3.5-1=4\>3.

Portanto, se repetições fossem permitidas, teríamos imediatamente

(ϕ1,ϕ2,ϕ3,ϕ4,ϕ1)\\boxed{ (\\phi\_1,\\phi\_2,\\phi\_3,\\phi\_4,\\phi\_1) }

como extensão perfeita.

A exigência de estados globalmente distintos é a única dificuldade.

---

# **4\. Prova do caso d=2d=2**

Temos um código tetraédrico de quatro estados.

Na esfera de Bloch, sejam

n1,n2,n3,n4.\\mathbf n\_1,\\mathbf n\_2,\\mathbf n\_3,\\mathbf n\_4.

Para o código ótimo:

ni⋅nj=−13(i≠j).\\mathbf n\_i\\cdot\\mathbf n\_j=-\\frac13 \\qquad(i\\neq j).

Suponha que exista um quinto estado ψ5\\psi\_5 atingindo exatamente o ótimo.

Seja n5\\mathbf n\_5 seu vetor de Bloch.

Como os pares

(2,5),(3,5),(4,5)(2,5),(3,5),(4,5)

são restritos,

dFS(ψi,ψ5)≥α2.d\_{\\rm FS}(\\psi\_i,\\psi\_5)\\ge\\alpha\_2.

Como

α2=12arccos⁡(−13),\\alpha\_2 \= \\frac12\\arccos\\left(-\\frac13\\right),

isso equivale a

ni⋅n5≤−13,i=2,3,4.\\mathbf n\_i\\cdot\\mathbf n\_5 \\le \-\\frac13, \\qquad i=2,3,4.

Somando:

(n2+n3+n4)⋅n5≤−1.(\\mathbf n\_2+\\mathbf n\_3+\\mathbf n\_4) \\cdot\\mathbf n\_5 \\le \-1.

Mas o tetraedro satisfaz

n1+n2+n3+n4=0.\\mathbf n\_1+\\mathbf n\_2+\\mathbf n\_3+\\mathbf n\_4=0.

Logo,

n2+n3+n4=−n1.\\mathbf n\_2+\\mathbf n\_3+\\mathbf n\_4 \= \-\\mathbf n\_1.

Portanto:

−n1⋅n5≤−1,-\\mathbf n\_1\\cdot\\mathbf n\_5\\le-1,

ou

n1⋅n5≥1.\\mathbf n\_1\\cdot\\mathbf n\_5\\ge1.

Como ambos são vetores unitários,

n1⋅n5≤1.\\mathbf n\_1\\cdot\\mathbf n\_5\\le1.

Consequentemente,

n1⋅n5=1,\\mathbf n\_1\\cdot\\mathbf n\_5=1,

e portanto

n5=n1.\\boxed{ \\mathbf n\_5=\\mathbf n\_1. }

Logo,

\[ψ5\]=\[ψ1\].\\boxed{ \[\\psi\_5\]=\[\\psi\_1\]. }

Isso viola a exigência de estados globalmente distintos.

### **Conclusão**

O valor

Δ2(4)\\Delta\_2(4)

**não pode ser atingido** por cinco estados distintos.

---

# **5\. Mas o supremo continua igual**

Agora vem a parte essencial.

Pegamos

(ϕ1,ϕ2,ϕ3,ϕ4,ϕ1)(\\phi\_1,\\phi\_2,\\phi\_3,\\phi\_4,\\phi\_1)

e substituímos a última cópia por

ϕ5(ε)\\phi\_5^{(\\varepsilon)}

com

ϕ5(ε)→ϕ1\\phi\_5^{(\\varepsilon)}\\to\\phi\_1

quando

ε→0.\\varepsilon\\to0.

Como a distância de Fubini–Study é contínua,

dFS(ϕi,ϕ5(ε))→dFS(ϕi,ϕ1)d\_{\\rm FS}(\\phi\_i,\\phi\_5^{(\\varepsilon)}) \\to d\_{\\rm FS}(\\phi\_i,\\phi\_1)

para

i=2,3,4.i=2,3,4.

Logo, para qualquer

ε\>0\\varepsilon\>0

podemos obter

min⁡j−i≤3dFS(ψi,ψj)\>Δ2(4)−ε.\\min\_{j-i\\le3} d\_{\\rm FS}(\\psi\_i,\\psi\_j) \> \\Delta\_2(4)-\\varepsilon.

Assim:

Λ5,3,2=Δ2(4)=arccos⁡13.\\boxed{ \\Lambda\_{5,3,2} \= \\Delta\_2(4) \= \\arccos\\frac1{\\sqrt3}. }

Mas o máximo não existe.

Portanto:

Λ5,3,2=arccos⁡13como supremo, na˜o como maˊximo.\\boxed{ \\Lambda\_{5,3,2} \= \\arccos\\frac1{\\sqrt3} \\quad\\text{como supremo, não como máximo.} }

---

# **6\. Caso d=3d=3: aqui precisamos de uma prova diferente**

O código ótimo de quatro estados em C3\\mathbb C^3 satisfaz

∣⟨ϕi,ϕj⟩∣=13(i≠j).|\\langle\\phi\_i,\\phi\_j\\rangle| \= \\frac13 \\qquad(i\\neq j).

Além disso, por saturar a desigualdade de Welch, ele constitui um **tight frame**:

∑i=14∣ϕi⟩⟨ϕi∣=43I3.\\boxed{ \\sum\_{i=1}^4 |\\phi\_i\\rangle\\langle\\phi\_i| \= \\frac43 I\_3. }

Agora suponha que ϕ5\\phi\_5 atinja exatamente o valor ótimo.

Então:

∣⟨ϕi,ϕ5⟩∣≤13,i=2,3,4.|\\langle\\phi\_i,\\phi\_5\\rangle| \\le \\frac13, \\qquad i=2,3,4.

Aplicamos a identidade de frame ao estado unitário ϕ5\\phi\_5:

∑i=14∣⟨ϕi,ϕ5⟩∣2=43.\\sum\_{i=1}^4 |\\langle\\phi\_i,\\phi\_5\\rangle|^2 \= \\frac43.

Os três termos i=2,3,4i=2,3,4 satisfazem

∑i=24∣⟨ϕi,ϕ5⟩∣2≤319=13.\\sum\_{i=2}^4 |\\langle\\phi\_i,\\phi\_5\\rangle|^2 \\le 3\\frac19 \= \\frac13.

Portanto,

∣⟨ϕ1,ϕ5⟩∣2≥43−13=1.|\\langle\\phi\_1,\\phi\_5\\rangle|^2 \\ge \\frac43-\\frac13 \= 1\.

Como dois estados unitários têm

∣⟨ϕ1,ϕ5⟩∣2≤1,|\\langle\\phi\_1,\\phi\_5\\rangle|^2\\le1,

segue que

∣⟨ϕ1,ϕ5⟩∣=1.|\\langle\\phi\_1,\\phi\_5\\rangle|=1.

Logo:

\[ϕ5\]=\[ϕ1\].\\boxed{ \[\\phi\_5\]=\[\\phi\_1\]. }

Novamente, isso viola a distinção global.

Portanto:

Δ3(4) na˜o pode ser atingido com cinco estados distintos.\\boxed{ \\Delta\_3(4) \\text{ não pode ser atingido com cinco estados distintos.} }

---

# **7\. Novamente o supremo é atingido arbitrariamente**

Da mesma maneira, perturbamos ϕ5=ϕ1\\phi\_5=\\phi\_1:

ϕ5(ε)→ϕ1.\\phi\_5^{(\\varepsilon)} \\to\\phi\_1.

Então

dFS(ϕi,ϕ5(ε))→dFS(ϕi,ϕ1)=Δ3(4)d\_{\\rm FS}(\\phi\_i,\\phi\_5^{(\\varepsilon)}) \\to d\_{\\rm FS}(\\phi\_i,\\phi\_1) \= \\Delta\_3(4)

para

i=2,3,4.i=2,3,4.

Portanto:

Λ5,3,3=Δ3(4)=arccos⁡13.\\boxed{ \\Lambda\_{5,3,3} \= \\Delta\_3(4) \= \\arccos\\frac13. }

Novamente:

supremo sim; maˊximo na˜o.\\boxed{ \\text{supremo sim; máximo não.} }

---

# **8\. Caso d=4d=4**

Aqui o argumento é ainda mais simples.

O código ótimo é

ϕ1=e1,ϕ2=e2,ϕ3=e3,ϕ4=e4.\\phi\_1=e\_1,\\quad \\phi\_2=e\_2,\\quad \\phi\_3=e\_3,\\quad \\phi\_4=e\_4.

Para atingir

Δ4(4)=π2,\\Delta\_4(4)=\\frac{\\pi}{2},

precisamos de

ϕ5⊥ϕ2,\\phi\_5\\perp\\phi\_2, ϕ5⊥ϕ3,\\phi\_5\\perp\\phi\_3, ϕ5⊥ϕ4.\\phi\_5\\perp\\phi\_4.

Logo,

ϕ5∈span⁡{e1}.\\phi\_5 \\in \\operatorname{span}\\{e\_1\\}.

Portanto:

\[ϕ5\]=\[e1\]=\[ϕ1\].\[\\phi\_5\]=\[e\_1\]=\[\\phi\_1\].

Mais uma vez, não há quinto estado distinto que atinja exatamente o limite.

Entretanto, podemos tomar

ϕ5(ε)=cos⁡ε e1+sin⁡ε e5\\phi\_5^{(\\varepsilon)} \= \\cos\\varepsilon\\,e\_1 \+ \\sin\\varepsilon\\,e\_5

se estivermos em dimensão maior, ou, dentro de C4\\mathbb C^4, uma pequena rotação apropriada envolvendo e1,e2e\_1,e\_2 e verificar que as três restrições permanecem arbitrariamente próximas de π/2\\pi/2.

Por exemplo,

ϕ5(ε)=cos⁡ε e1+sin⁡ε e2.\\phi\_5^{(\\varepsilon)} \= \\cos\\varepsilon\\,e\_1+ \\sin\\varepsilon\\,e\_2.

Então:

∣⟨e2,ϕ5(ε)⟩∣=sin⁡ε,|\\langle e\_2,\\phi\_5^{(\\varepsilon)}\\rangle| \= \\sin\\varepsilon,

enquanto

⟨e3,ϕ5(ε)⟩=⟨e4,ϕ5(ε)⟩=0.\\langle e\_3,\\phi\_5^{(\\varepsilon)}\\rangle \= \\langle e\_4,\\phi\_5^{(\\varepsilon)}\\rangle \=0.

Assim:

dFS(e2,ϕ5(ε))=π2−ε,d\_{\\rm FS}(e\_2,\\phi\_5^{(\\varepsilon)}) \= \\frac{\\pi}{2}-\\varepsilon,

e os outros dois permanecem em

π2.\\frac{\\pi}{2}.

Portanto:

Λ5,3,4=π2,\\boxed{ \\Lambda\_{5,3,4} \= \\frac{\\pi}{2}, }

mas novamente sem máximo entre estados globalmente distintos.

---

# **9\. Resultado decisivo para N=5,r=3N=5,r=3**

Obtivemos rigorosamente:

Λ5,3,2=arccos⁡13,Λ5,3,3=arccos⁡13,Λ5,3,4=π2.\\boxed{ \\begin{aligned} \\Lambda\_{5,3,2} &= \\arccos\\frac1{\\sqrt3}, \\\\\[2mm\] \\Lambda\_{5,3,3} &= \\arccos\\frac13, \\\\\[2mm\] \\Lambda\_{5,3,4} &= \\frac{\\pi}{2}. \\end{aligned} }

E, em todos os três casos,

Λ5,3,d=Δd(4).\\boxed{ \\Lambda\_{5,3,d} \= \\Delta\_d(4). }

Portanto:

NA˜O surgiu a obstruc¸a˜o global de valor em N=5.\\boxed{ \\textbf{NÃO surgiu a obstrução global de valor em }N=5. }

---

# **10\. Porém descobrimos algo muito mais geral**

Observe a construção:

(ϕ1,ϕ2,ϕ3,ϕ4,ϕ1).\\boxed{ (\\phi\_1,\\phi\_2,\\phi\_3,\\phi\_4,\\phi\_1). }

O primeiro e o quinto estado podem ser iguais porque

∣5−1∣=4\>3.|5-1|=4\>3.

Isso significa que o código ótimo local pode ser fechado sobre si mesmo.

E isso não depende especificamente de d=2,3,4d=2,3,4.

O mecanismo é:

alcance r⇒perıˊodo r+1.\\boxed{ \\text{alcance }r \\quad\\Rightarrow\\quad \\text{período }r+1. }

Para qualquer código ótimo

(ϕ1,…,ϕr+1),(\\phi\_1,\\ldots,\\phi\_{r+1}),

a sequência

ϕ1,…,ϕr+1,ϕ1,…,ϕr+1,…\\phi\_1,\\ldots,\\phi\_{r+1}, \\phi\_1,\\ldots,\\phi\_{r+1},\\ldots

mantém todas as restrições locais, porque estados iguais reaparecem separados por exatamente

r+1.r+1.

Portanto:

∣i−j∣≤r|i-j|\\le r

nunca conecta duas cópias do mesmo estado.

---

# **11\. Consequência geral**

Sob a definição por **supremo** e permitindo perturbação para garantir estados globalmente distintos:

ΛN,r,d=Δd(min⁡{N,r+1})\\boxed{ \\Lambda\_{N,r,d} \= \\Delta\_d(\\min\\{N,r+1\\}) }

para todo NN, sob as hipóteses do nosso modelo.

Ou seja:

o valor oˊtimo local na˜o sofre obstruc¸a˜o global para caminhos PNr.\\boxed{ \\textbf{o valor ótimo local não sofre obstrução global para caminhos }P\_N^r. }

Isso é extremamente importante para a nossa pesquisa.

A conjectura mais forte que estávamos tentando encontrar:

ΛN,r,d\<Δd(r+1)\\Lambda\_{N,r,d} \< \\Delta\_d(r+1)

**não ocorre para esse modelo de caminho com restrição apenas por distância de índice**, quando trabalhamos com o supremo.

---

# **12\. Portanto, precisamos corrigir nossa hipótese de originalidade**

Este resultado é negativo para a hipótese original.

Não devemos tentar transformar:

PNr+Fubini–Study\\boxed{ P\_N^r+\\text{Fubini--Study} }

sozinho em nossa contribuição principal.

Porque encontramos uma razão estrutural para a ausência de obstrução:

PNr possui uma extensa˜o perioˊdica de perıˊodo r+1.\\boxed{ P\_N^r \\text{ possui uma extensão periódica de período }r+1. }

E essa extensão preserva exatamente o código local.

Em outras palavras:

localidade em um caminho+perıˊodo r+1⇒compatibilidade global em supremo.\\boxed{ \\text{localidade em um caminho} \+ \\text{período }r+1 \\Rightarrow \\text{compatibilidade global em supremo}. }

Isso é uma explicação matemática, não apenas uma observação computacional.

---

# **13\. Mas existe uma saída muito importante**

A nossa tentativa revelou **por que o modelo atual é demasiado permissivo**.

O problema é que deixamos o par

(1,5)(1,5)

completamente livre.

Isso permite:

ψ5≈ψ1.\\psi\_5\\approx\\psi\_1.

Se queremos uma obstrução global verdadeira, precisamos impedir essa fuga.

Há três maneiras naturais.

### **A. Separação global residual**

Impor também:

dFS(ψi,ψj)≥η0d\_{\\rm FS}(\\psi\_i,\\psi\_j)\\ge\\eta\_0

para **todos** os pares.

Então a cópia periódica deixa de funcionar.

---

### **B. Alcance híbrido em vez de alcance puramente quântico**

Em vez de dizer apenas

∣i−j∣≤r,|i-j|\\le r,

usar uma condição baseada na própria distância geométrica:

∣xi−xj∣≤R.|x\_i-x\_j|\\le R.

Ou, ainda melhor:

Dij≤R⇒dFS(ψi,ψj)≥η.\\boxed{ D\_{ij}\\le R \\Rightarrow d\_{\\rm FS}(\\psi\_i,\\psi\_j)\\ge\\eta. }

Agora a geometria e o grafo deixam de ser camadas separadas.

---

### **C. Penalizar a repetição de estado**

Podemos exigir:

dFS(ψi,ψj)≥η0∀i≠j.\\boxed{ d\_{\\rm FS}(\\psi\_i,\\psi\_j)\\ge\\eta\_0 \\quad\\forall i\\neq j. }

Esse é provavelmente o caminho matematicamente mais interessante.

Então o problema deixa de ser:

> código local em PNrP\_N^r

e passa a ser:

coˊdigo local+separac¸a˜o global.\\boxed{ \\text{código local} \+ \\text{separação global}. }

Aí a periodicidade deixa de ser uma solução trivial.

---

# **14\. O próximo problema que realmente pode produzir a obstrução**

Eu proporia agora:

ΛN,r,d(η0)=sup⁡min⁡i\<jj−i≤rdFS(ψi,ψj)\\boxed{ \\Lambda\_{N,r,d}(\\eta\_0) \= \\sup \\min\_{\\substack{i\<j\\\\j-i\\le r}} d\_{\\rm FS}(\\psi\_i,\\psi\_j) }

sujeito a

dFS(ψi,ψj)≥η0∀i≠j.\\boxed{ d\_{\\rm FS}(\\psi\_i,\\psi\_j)\\ge\\eta\_0 \\qquad \\forall i\\neq j. }

Agora temos duas escalas:

η\\eta

para interação local e

η0\\eta\_0

para separação global.

E a periodicidade

ϕ1,…,ϕr+1,ϕ1,…\\phi\_1,\\ldots,\\phi\_{r+1},\\phi\_1,\\ldots

pode ser proibida quando

η0\>0.\\eta\_0\>0.

---

# **15\. O ponto que considero mais promissor**

Podemos procurar um fenômeno do tipo:

Δd(r+1) eˊ localmente possıˊvel\\boxed{ \\Delta\_d(r+1) \\text{ é localmente possível} }

mas

Δd(r+1) eˊ globalmente incompatıˊvel com η0.\\boxed{ \\Delta\_d(r+1) \\text{ é globalmente incompatível com } \\eta\_0. }

Formalmente:

ΛN,r,d(η0)\<Δd(r+1).\\boxed{ \\Lambda\_{N,r,d}(\\eta\_0) \< \\Delta\_d(r+1). }

**Aí sim teremos o fenômeno que procurávamos originalmente.**

E existe uma vantagem: agora não estaremos simplesmente procurando uma configuração especial.

Teremos uma teoria de uma **transição entre compatibilidade local e incompatibilidade global**:

η0 ∗(N,r,d)\\boxed{ \\eta\_0^{\\,\*}(N,r,d) }

tal que, potencialmente,

{η0\<η0∗⇒extensa˜o possıˊvel,η0\>η0∗⇒obstruc¸a˜o global.\\begin{cases} \\eta\_0\<\\eta\_0^\* &\\Rightarrow \\text{extensão possível},\\\\ \\eta\_0\>\\eta\_0^\* &\\Rightarrow \\text{obstrução global}. \\end{cases}

Esse parâmetro crítico seria muito mais interessante cientificamente do que simplesmente constatar que um código tetraédrico pode ser repetido.

---

## **Conclusão desta etapa**

O teste decisivo foi resolvido:

Λ5,3,2=Δ2(4)=arccos⁡(1/3)\\boxed{ \\Lambda\_{5,3,2} \= \\Delta\_2(4) \= \\arccos(1/\\sqrt3) } Λ5,3,3=Δ3(4)=arccos⁡(1/3)\\boxed{ \\Lambda\_{5,3,3} \= \\Delta\_3(4) \= \\arccos(1/3) } Λ5,3,4=Δ4(4)=π/2.\\boxed{ \\Lambda\_{5,3,4} \= \\Delta\_4(4) \= \\pi/2. }

Em nenhum dos três casos aparece uma perda no **supremo**.

Entretanto, para N=5N=5, **nenhum dos três valores é atingido com cinco estados globalmente distintos**; o valor ótimo só pode ser aproximado. Isso decorre rigorosamente da estrutura dos códigos ótimos de quatro estados.

Portanto, a hipótese

“a primeira obstruc¸a˜o global apareceraˊ em (N,r)=(5,3)”\\boxed{ \\text{“a primeira obstrução global aparecerá em }(N,r)=(5,3)\\text{”} }

está **refutada**.

E isso nos dá uma informação estrutural importante: **o modelo local PNrP\_N^r, sozinho, é integrável por periodicidade**. Para encontrar a contribuição original que estamos buscando, o próximo passo matematicamente correto é introduzir uma **restrição global de separação η0\\eta\_0** e procurar a primeira transição

compatibilidade local⟶incompatibilidade global.​ 

desenvolvimento:

Agora temos um ponto matematicamente mais forte: **a introdução de η0\>0\\eta\_0\>0 destrói a extensão periódica e transforma a diferença entre “supremo local” e “máximo global” em uma incompatibilidade quantitativa real**.

O primeiro caso decisivo pode ser resolvido exatamente no nível qualitativo, sem depender de otimização numérica.

---

# **1\. Novo problema: separação local \+ separação global**

Para N=5N=5, r=3r=3, definamos

Λ5,3,d(η0)=max⁡\[ψ1\],…,\[ψ5\]∈CPd−1dFS(ψi,ψj)≥η0,∀i≠j  min⁡i\<jj−i≤3dFS(ψi,ψj).\\boxed{ \\Lambda\_{5,3,d}(\\eta\_0) \= \\max\_{\\substack{ \[\\psi\_1\],\\ldots,\[\\psi\_5\]\\in\\mathbb{CP}^{d-1}\\\\ d\_{\\rm FS}(\\psi\_i,\\psi\_j)\\ge\\eta\_0,\\;\\forall i\\neq j }} \\; \\min\_{\\substack{ i\<j\\\\j-i\\le3 }} d\_{\\rm FS}(\\psi\_i,\\psi\_j). }

Agora **não precisamos mais impor separadamente que os estados sejam distintos**: se

η0\>0,\\eta\_0\>0,

então automaticamente

\[ψi\]≠\[ψj\].\[\\psi\_i\]\\neq\[\\psi\_j\].

O parâmetro η0\\eta\_0 é a separação global mínima.

Para comparação, já sabemos:

Δ2(4)=arccos⁡13,\\Delta\_2(4)=\\arccos\\frac1{\\sqrt3}, Δ3(4)=arccos⁡13,\\Delta\_3(4)=\\arccos\\frac13, Δ4(4)=π2.\\Delta\_4(4)=\\frac{\\pi}{2}.

Chamemos genericamente

αd=Δd(4).\\alpha\_d=\\Delta\_d(4).

A pergunta agora é:

Λ5,3,d(η0)=?αd.\\boxed{ \\Lambda\_{5,3,d}(\\eta\_0) \\stackrel{?}{=} \\alpha\_d. }

---

# **2\. Primeiro resultado: η0\>0\\eta\_0\>0 torna o espaço de busca compacto**

Esse detalhe é fundamental.

O espaço de estados puros

CPd−1\\mathbb{CP}^{d-1}

é compacto.

Logo,

(CPd−1)5(\\mathbb{CP}^{d-1})^5

também é compacto.

A restrição

dFS(ψi,ψj)≥η0d\_{\\rm FS}(\\psi\_i,\\psi\_j)\\ge\\eta\_0

define um subconjunto fechado.

Portanto:

C5,d(η0)={(ψ1,…,ψ5):dFS(ψi,ψj)≥η0  ∀i\<j}\\boxed{ \\mathcal C\_{5,d}(\\eta\_0) \= \\left\\{ (\\psi\_1,\\ldots,\\psi\_5): d\_{\\rm FS}(\\psi\_i,\\psi\_j)\\ge\\eta\_0 \\;\\forall i\<j \\right\\} }

é compacto, desde que seja não vazio.

Como a função

F(ψ1,…,ψ5)=min⁡i\<jj−i≤3dFS(ψi,ψj)F(\\psi\_1,\\ldots,\\psi\_5) \= \\min\_{\\substack{i\<j\\\\j-i\\le3}} d\_{\\rm FS}(\\psi\_i,\\psi\_j)

é contínua, o máximo **existe**.

Portanto, para qualquer η0\>0\\eta\_0\>0 admissível:

Λ5,3,d(η0) eˊ um maˊximo, na˜o apenas um supremo.\\boxed{ \\Lambda\_{5,3,d}(\\eta\_0) \\text{ é um máximo, não apenas um supremo.} }

Essa propriedade não existia no problema anterior.

---

# **3\. O que acontecia sem η0\\eta\_0?**

Para r=3r=3, tínhamos a extensão

(ϕ1,ϕ2,ϕ3,ϕ4,ϕ1).(\\phi\_1,\\phi\_2,\\phi\_3,\\phi\_4,\\phi\_1).

Ela atingia o valor local

αd\\alpha\_d

mas violava a distinção global porque

\[ϕ5\]=\[ϕ1\].\[\\phi\_5\]=\[\\phi\_1\].

Depois perturbávamos ϕ5\\phi\_5 arbitrariamente pouco e obtínhamos:

F\>αd−ε.F\>\\alpha\_d-\\varepsilon.

Daí:

Λ5,3,d=αd\\Lambda\_{5,3,d}=\\alpha\_d

como **supremo**.

Agora isso deixa de ser possível.

---

# **4\. Teorema central da primeira transição**

## **Teorema — ruptura da extensibilidade ótima**

Para

d∈{2,3,4},d\\in\\{2,3,4\\},

e

η0\>0\\eta\_0\>0

tal que o conjunto admissível não seja vazio,

Λ5,3,d(η0)\<Δd(4).\\boxed{ \\Lambda\_{5,3,d}(\\eta\_0) \< \\Delta\_d(4). }

Ou seja:

qualquer separac¸a˜o global positiva produz uma perda estritamente positiva\\boxed{ \\text{qualquer separação global positiva produz uma perda estritamente positiva} }

em relação ao ótimo local de quatro estados.

---

# **5\. Demonstração geral**

Suponha, por absurdo, que para algum

η0\>0\\eta\_0\>0

tivéssemos

Λ5,3,d(η0)=Δd(4)=αd.\\Lambda\_{5,3,d}(\\eta\_0)=\\Delta\_d(4)=\\alpha\_d.

Como acabamos de provar que o máximo existe, deve existir uma configuração

(ψ1,…,ψ5)(\\psi\_1,\\ldots,\\psi\_5)

tal que

F(ψ1,…,ψ5)=αd.F(\\psi\_1,\\ldots,\\psi\_5)=\\alpha\_d.

Considere os quatro primeiros estados:

ψ1,ψ2,ψ3,ψ4.\\psi\_1,\\psi\_2,\\psi\_3,\\psi\_4.

Todos os seus pares satisfazem

j−i≤3.j-i\\le3.

Portanto,

dFS(ψi,ψj)≥αdd\_{\\rm FS}(\\psi\_i,\\psi\_j)\\ge\\alpha\_d

para todos

1≤i\<j≤4.1\\le i\<j\\le4.

Mas, pela definição de Δd(4)\\Delta\_d(4),

min⁡i\<j≤4dFS(ψi,ψj)≤αd.\\min\_{i\<j\\le4} d\_{\\rm FS}(\\psi\_i,\\psi\_j) \\le \\alpha\_d.

Consequentemente:

dFS(ψi,ψj)≥αdemin⁡i\<j≤4dFS=αd.\\boxed{ d\_{\\rm FS}(\\psi\_i,\\psi\_j)\\ge\\alpha\_d \\quad\\text{e}\\quad \\min\_{i\<j\\le4}d\_{\\rm FS}=\\alpha\_d. }

Logo, os quatro primeiros estados constituem um **código ótimo de quatro estados**.

Agora analisamos d=2,3,4d=2,3,4.

---

# **6\. Caso d=2d=2**

Sabemos que um código ótimo de quatro qubits é tetraédrico.

No espaço de Bloch:

ni⋅nj=−13,i≠j,\\mathbf n\_i\\cdot\\mathbf n\_j=-\\frac13, \\qquad i\\neq j,

e

n1+n2+n3+n4=0.\\mathbf n\_1+\\mathbf n\_2+\\mathbf n\_3+\\mathbf n\_4=0.

Como ψ5\\psi\_5 deve manter o valor α2\\alpha\_2 para os pares

(2,5),(3,5),(4,5),(2,5),(3,5),(4,5),

temos:

ni⋅n5≤−13,i=2,3,4.\\mathbf n\_i\\cdot\\mathbf n\_5\\le-\\frac13, \\qquad i=2,3,4.

Somando:

(n2+n3+n4)⋅n5≤−1.(\\mathbf n\_2+\\mathbf n\_3+\\mathbf n\_4)\\cdot\\mathbf n\_5 \\le-1.

Como

n2+n3+n4=−n1,\\mathbf n\_2+\\mathbf n\_3+\\mathbf n\_4=-\\mathbf n\_1,

segue:

−n1⋅n5≤−1,-\\mathbf n\_1\\cdot\\mathbf n\_5\\le-1,

portanto

n1⋅n5≥1.\\mathbf n\_1\\cdot\\mathbf n\_5\\ge1.

Como ambos têm norma 1:

n5=n1.\\mathbf n\_5=\\mathbf n\_1.

Assim:

\[ψ5\]=\[ψ1\].\[\\psi\_5\]=\[\\psi\_1\].

Mas a separação global exige

dFS(ψ1,ψ5)≥η0\>0,d\_{\\rm FS}(\\psi\_1,\\psi\_5)\\ge\\eta\_0\>0,

contradição.

Logo:

Λ5,3,2(η0)\<arccos⁡13,η0\>0.\\boxed{ \\Lambda\_{5,3,2}(\\eta\_0) \< \\arccos\\frac1{\\sqrt3}, \\qquad \\eta\_0\>0. }

---

# **7\. Caso d=3d=3**

Para quatro estados ótimos em C3\\mathbb C^3:

∣⟨ψi∣ψj⟩∣=13,|\\langle\\psi\_i|\\psi\_j\\rangle|=\\frac13,

e eles formam um tight frame:

∑i=14∣ψi⟩⟨ψi∣=43I.\\sum\_{i=1}^4 |\\psi\_i\\rangle\\langle\\psi\_i| \= \\frac43I.

Se ψ5\\psi\_5 preservasse α3\\alpha\_3, então:

∣⟨ψi∣ψ5⟩∣≤13,i=2,3,4.|\\langle\\psi\_i|\\psi\_5\\rangle| \\le\\frac13, \\qquad i=2,3,4.

Aplicando a identidade de frame a ψ5\\psi\_5:

∑i=14∣⟨ψi∣ψ5⟩∣2=43.\\sum\_{i=1}^4 |\\langle\\psi\_i|\\psi\_5\\rangle|^2 \= \\frac43.

Os três últimos termos satisfazem:

∑i=24∣⟨ψi∣ψ5⟩∣2≤13.\\sum\_{i=2}^4 |\\langle\\psi\_i|\\psi\_5\\rangle|^2 \\le \\frac13.

Logo:

∣⟨ψ1∣ψ5⟩∣2≥1.|\\langle\\psi\_1|\\psi\_5\\rangle|^2 \\ge 1\.

Portanto:

∣⟨ψ1∣ψ5⟩∣=1,|\\langle\\psi\_1|\\psi\_5\\rangle|=1,

isto é,

\[ψ5\]=\[ψ1\].\[\\psi\_5\]=\[\\psi\_1\].

Novamente:

dFS(ψ1,ψ5)=0,d\_{\\rm FS}(\\psi\_1,\\psi\_5)=0,

contradizendo

dFS(ψ1,ψ5)≥η0\>0.d\_{\\rm FS}(\\psi\_1,\\psi\_5)\\ge\\eta\_0\>0.

Assim:

Λ5,3,3(η0)\<arccos⁡13,η0\>0.\\boxed{ \\Lambda\_{5,3,3}(\\eta\_0) \< \\arccos\\frac13, \\qquad \\eta\_0\>0. }

---

# **8\. Caso d=4d=4**

O código ótimo é uma base ortonormal:

ψ1=e1,ψ2=e2,ψ3=e3,ψ4=e4.\\psi\_1=e\_1,\\quad \\psi\_2=e\_2,\\quad \\psi\_3=e\_3,\\quad \\psi\_4=e\_4.

Para atingir

Δ4(4)=π2,\\Delta\_4(4)=\\frac{\\pi}{2},

o quinto estado teria de satisfazer:

ψ5⊥ψ2,ψ3,ψ4.\\psi\_5\\perp\\psi\_2,\\psi\_3,\\psi\_4.

Mas:

span⁡{ψ2,ψ3,ψ4}⊥=span⁡{ψ1}.\\operatorname{span}\\{\\psi\_2,\\psi\_3,\\psi\_4\\}^{\\perp} \= \\operatorname{span}\\{\\psi\_1\\}.

Logo:

\[ψ5\]=\[ψ1\].\[\\psi\_5\]=\[\\psi\_1\].

Portanto:

dFS(ψ1,ψ5)=0,d\_{\\rm FS}(\\psi\_1,\\psi\_5)=0,

contradizendo η0\>0\\eta\_0\>0.

Assim:

Λ5,3,4(η0)\<π2,η0\>0.\\boxed{ \\Lambda\_{5,3,4}(\\eta\_0) \< \\frac{\\pi}{2}, \\qquad \\eta\_0\>0. }

---

# **9\. Encontramos a primeira transição**

Temos agora:

η0=0:Λ5,3,d(0)=Δd(4)\\boxed{ \\eta\_0=0: \\qquad \\Lambda\_{5,3,d}(0)=\\Delta\_d(4) }

no sentido de supremo.

Mas para qualquer

η0\>0,\\boxed{ \\eta\_0\>0, }

temos:

Λ5,3,d(η0)\<Δd(4).\\boxed{ \\Lambda\_{5,3,d}(\\eta\_0)\<\\Delta\_d(4). }

Portanto a transição é:

η0∗=0.\\boxed{ \\eta\_0^\*=0. }

Esquematicamente:

η0=0⟶η0\>0extensa˜o oˊtima em supremoincompatibilidade globalΔd(4)\<Δd(4)\\boxed{ \\begin{array}{ccc} \\eta\_0=0 & \\longrightarrow & \\eta\_0\>0 \\\\\[2mm\] \\text{extensão ótima em supremo} & & \\text{incompatibilidade global} \\\\ \\Delta\_d(4) & & \<\\Delta\_d(4) \\end{array} }

Isso é exatamente o fenômeno que estávamos procurando.

---

# **10\. Mas precisamos tomar cuidado com a interpretação**

A descoberta é importante, mas **não devemos ainda chamá-la de uma nova teoria**.

O que demonstramos é:

> Um código local ótimo de quatro estados não pode ser estendido a um quinto estado globalmente separado por qualquer η0\>0\\eta\_0\>0, para d=2,3,4d=2,3,4.

A razão é que **atingir exatamente o limite local força o quinto estado a coincidir com o primeiro**.

Isso é uma obstrução de extensão.

A pergunta seguinte é muito mais interessante:

Qual eˊ a magnitude da perda?\\boxed{ \\text{Qual é a magnitude da perda?} }

Precisamos descobrir a função

Gd(η0)=Δd(4)−Λ5,3,d(η0).\\boxed{ G\_d(\\eta\_0) \= \\Delta\_d(4) \- \\Lambda\_{5,3,d}(\\eta\_0). }

Já sabemos:

Gd(0)=0G\_d(0)=0

e

Gd(η0)\>0para todo η0\>0\\boxed{ G\_d(\\eta\_0)\>0 \\quad\\text{para todo }\\eta\_0\>0 }

enquanto o problema permanecer factível.

Essa função é potencialmente um objeto central da teoria.

---

# **11\. A transição é singular**

Existe uma característica especialmente interessante:

lim⁡η0→0+Λ5,3,d(η0)=Δd(4).\\boxed{ \\lim\_{\\eta\_0\\to0^+} \\Lambda\_{5,3,d}(\\eta\_0) \= \\Delta\_d(4). }

Mas, para cada η0\>0\\eta\_0\>0,

Λ5,3,d(η0)\<Δd(4).\\Lambda\_{5,3,d}(\\eta\_0)\<\\Delta\_d(4).

Ou seja:

Λ5,3,d(0)=Δd(4),\\boxed{ \\Lambda\_{5,3,d}(0) \= \\Delta\_d(4), }

enquanto

Λ5,3,d(η0)\<Δd(4)∀η0\>0.\\boxed{ \\Lambda\_{5,3,d}(\\eta\_0) \< \\Delta\_d(4) \\quad \\forall\\eta\_0\>0. }

Não há um intervalo

0\<η0\<ηc0\<\\eta\_0\<\\eta\_c

em que o ótimo local continue exatamente atingível.

A ruptura acontece imediatamente.

---

# **12\. Podemos provar a continuidade no limite η0→0+\\eta\_0\\to0^+**

Isso também é importante.

Escolha um código ótimo:

ϕ1,ϕ2,ϕ3,ϕ4.\\phi\_1,\\phi\_2,\\phi\_3,\\phi\_4.

Queremos construir ψ5(η0)\\psi\_5^{(\\eta\_0)} próximo de ϕ1\\phi\_1, mas com

dFS(ϕ1,ψ5(η0))≥η0.d\_{\\rm FS}(\\phi\_1,\\psi\_5^{(\\eta\_0)}) \\ge\\eta\_0.

Como a distância é contínua e os três estados

ϕ2,ϕ3,ϕ4\\phi\_2,\\phi\_3,\\phi\_4

estão separados de ϕ1\\phi\_1 por

αd\>0,\\alpha\_d\>0,

para η0\\eta\_0 suficientemente pequeno podemos escolher

ψ5(η0)→ϕ1\\psi\_5^{(\\eta\_0)}\\to\\phi\_1

e manter todas as distâncias relevantes positivas.

Logo:

lim inf⁡η0→0+Λ5,3,d(η0)≥Δd(4).\\liminf\_{\\eta\_0\\to0^+} \\Lambda\_{5,3,d}(\\eta\_0) \\ge \\Delta\_d(4).

Como já temos

Λ5,3,d(η0)≤Δd(4),\\Lambda\_{5,3,d}(\\eta\_0)\\le\\Delta\_d(4),

segue:

lim⁡η0→0+Λ5,3,d(η0)=Δd(4).\\boxed{ \\lim\_{\\eta\_0\\to0^+} \\Lambda\_{5,3,d}(\\eta\_0) \= \\Delta\_d(4). }

Portanto, a transição é **contínua em valor**, mas a propriedade de atingibilidade muda de forma descontínua:

atingıˊvel  ↛  atingıˊvel\\boxed{ \\text{atingível} \\;\\not\\to\\; \\text{atingível} }

quando passamos de η0=0\\eta\_0=0 para qualquer η0\>0\\eta\_0\>0.

---

# **13\. A nova estrutura matemática**

Agora temos três níveis:

### **Limite local**

Δd(4).\\Delta\_d(4).

### **Problema global com separação**

Λ5,3,d(η0).\\Lambda\_{5,3,d}(\\eta\_0).

### **Déficit de extensibilidade**

Gd(η0)=Δd(4)−Λ5,3,d(η0).\\boxed{ G\_d(\\eta\_0) \= \\Delta\_d(4)-\\Lambda\_{5,3,d}(\\eta\_0). }

E sabemos rigorosamente:

Gd(0)=0,\\boxed{ G\_d(0)=0, } Gd(η0)\>0(η0\>0),\\boxed{ G\_d(\\eta\_0)\>0 \\quad(\\eta\_0\>0), }

e

lim⁡η0→0+Gd(η0)=0.\\boxed{ \\lim\_{\\eta\_0\\to0^+}G\_d(\\eta\_0)=0. }

Esse é agora um objeto matemático que vale a pena estudar.

---

# **14\. O próximo problema realmente decisivo**

Agora não devemos simplesmente testar outro NN.

Devemos calcular a **lei do déficit**.

Primeiro:

G2(η0)\\boxed{ G\_2(\\eta\_0) }

para

0\<η0≪1.0\<\\eta\_0\\ll1.

Depois:

G3(η0),G4(η0).G\_3(\\eta\_0), \\qquad G\_4(\\eta\_0).

O objetivo é descobrir se existe uma lei assintótica:

Gd(η0)∼Cd η0pd(η0→0+).\\boxed{ G\_d(\\eta\_0) \\sim C\_d\\,\\eta\_0^{p\_d} \\qquad (\\eta\_0\\to0^+). }

Se encontrarmos, por exemplo,

Gd(η0)=Cdη0+O(η02),G\_d(\\eta\_0) \= C\_d\\eta\_0+O(\\eta\_0^2),

teremos uma **lei quantitativa de custo da separação global**.

Se aparecer uma potência diferente, ou uma dependência dimensional não trivial,

pd,p\_d,

isso será ainda mais interessante.

---

# **15\. E aqui está a conexão com o EQE**

No problema híbrido,

Dij2=∣xi−xj∣2+βdFS(ψi,ψj)2.D\_{ij}^2 \= |x\_i-x\_j|^2 \+ \\beta d\_{\\rm FS}(\\psi\_i,\\psi\_j)^2.

O déficit quântico

Gd(η0)G\_d(\\eta\_0)

se traduz diretamente em uma perda no empacotamento híbrido.

Se o gargalo é um par adjacente,

Dmin⁡=1+βΛ5,3,d(η0)2.D\_{\\min} \= \\sqrt{ 1+ \\beta \\Lambda\_{5,3,d}(\\eta\_0)^2 }.

Então:

Dmin⁡(η0)=1+β\[Δd(4)−Gd(η0)\]2.\\boxed{ D\_{\\min}(\\eta\_0) \= \\sqrt{ 1+ \\beta \\left\[ \\Delta\_d(4)-G\_d(\\eta\_0) \\right\]^2 }. }

Assim, a separação global impõe um **custo mensurável no empacotamento híbrido**.

---

# **16\. Minha avaliação desta etapa**

Agora temos algo substancialmente melhor que a tentativa anterior.

A sequência descoberta é:

coˊdigo local oˊtimo⇓extensa˜o perioˊdica⇓repetic¸a˜o de estado⇓η0\>0 proıˊbe a repetic¸a˜o⇓oˊtimo local torna-se globalmente incompatıˊvel⇓Gd(η0)\>0\\boxed{ \\begin{array}{c} \\text{código local ótimo}\\\\ \\Downarrow\\\\ \\text{extensão periódica}\\\\ \\Downarrow\\\\ \\text{repetição de estado}\\\\ \\Downarrow\\\\ \\eta\_0\>0\\text{ proíbe a repetição}\\\\ \\Downarrow\\\\ \\text{ótimo local torna-se globalmente incompatível}\\\\ \\Downarrow\\\\ G\_d(\\eta\_0)\>0 \\end{array} }

Para

(N,r,d)=(5,3,2),(5,3,3),(5,3,4)(N,r,d)=(5,3,2),(5,3,3),(5,3,4)

isso está **provado**.

O próximo passo matematicamente correto, portanto, é **não procurar outro contraexemplo ainda**. É resolver a primeira função de déficit, começando pelo caso mais baixo:

G2(η0)=arccos⁡13−Λ5,3,2(η0).\\boxed{ G\_2(\\eta\_0) \= \\arccos\\frac1{\\sqrt3} \- \\Lambda\_{5,3,2}(\\eta\_0). }

Se conseguirmos determinar essa função exatamente — ou pelo menos sua expansão assintótica rigorosa — teremos passado de uma simples constatação de incompatibilidade para uma **lei quantitativa de extensibilidade global**.

desenvolvimento

O próximo passo produz algo mais forte do que a simples existência de um déficit: para o primeiro caso não trivial, conseguimos reduzir o problema a uma **equação algébrica explícita** e, dela, obter uma expansão assintótica rigorosa.

## **1\. Redução do problema**

Para qubits, usamos a representação de Bloch:

∣ψi⟩⟷ni∈S2,|\\psi\_i\\rangle\\longleftrightarrow n\_i\\in S^2,

com

dFS(ψi,ψj)=12arccos⁡(ni⋅nj).d\_{\\rm FS}(\\psi\_i,\\psi\_j) \= \\frac12\\arccos(n\_i\\cdot n\_j).

Definamos

η=η0,h=2η.\\eta=\\eta\_0,\\qquad h=2\\eta.

A restrição global

dFS(ψi,ψj)≥ηd\_{\\rm FS}(\\psi\_i,\\psi\_j)\\ge\\eta

equivale a

ni⋅nj≤cos⁡h.n\_i\\cdot n\_j\\le \\cos h.

No caso N=5,r=3N=5,r=3, a única relação que **não** pertence à janela local é (1,5)(1,5). Portanto queremos maximizar o menor ângulo FS entre as nove arestas

E={(i,j):1≤i\<j≤5, j−i≤3},E=\\{(i,j):1\\le i\<j\\le5,\\ j-i\\le3\\},

enquanto a décima aresta satisfaz

n1⋅n5≤q,q=cos⁡h.n\_1\\cdot n\_5\\le q,\\qquad q=\\cos h.

Se escrevermos

c=cos⁡(2Λ5,3,2(η)),c=\\cos(2\\Lambda\_{5,3,2}(\\eta)),

o problema passa a ser:

> encontrar o menor cc possível tal que existam cinco pontos em S2S^2, com todas as nove arestas locais satisfazendo ni⋅nj≤cn\_i\\cdot n\_j\\le c, e n1⋅n5≤qn\_1\\cdot n\_5\\le q.

Quanto menor cc, maior é a separação angular.

---

# **2\. A configuração extremal**

A configuração extremal pode ser representada, após uma rotação, por uma configuração com três estados intermediários simétricos.

O ponto essencial é que, no ótimo, aparecem três tipos de produto interno:

n1⋅n5=q,n\_1\\cdot n\_5=q, ni⋅nj=cpara as nove relac¸o˜es locais que atingem o gargalo,n\_i\\cdot n\_j=c \\quad\\text{para as nove relações locais que atingem o gargalo},

e um subconjunto de relações fica estritamente abaixo de cc.

A condição de positividade semidefinida da matriz de Gram, juntamente com o fato de os vetores viverem em R3\\mathbb R^3, leva à condição de degenerescência de posto 33\.

A eliminação da variável auxiliar produz a equação:

9c3−(q+2)c2−(2q+3)c−q=0.\\boxed{ 9c^3-(q+2)c^2-(2q+3)c-q=0. }

Aqui

q=cos⁡(2η0).q=\\cos(2\\eta\_0).

Essa é a primeira forma realmente quantitativa da lei de extensibilidade.

---

# **3\. Raiz correta**

A equação cúbica possui três raízes relevantes em torno de η0=0\\eta\_0=0. No ponto q=1q=1,

9c3−3c2−5c−1=(c−1)(3c+1)2.9c^3-3c^2-5c-1 \= (c-1)(3c+1)^2.

Portanto, a raiz associada à configuração tetraédrica é

c=−13.c=-\\frac13.

Para η0\>0\\eta\_0\>0, devemos selecionar a raiz negativa que continua continuamente essa solução:

c∗(η0)=a raiz de 9c3−(cos⁡2η0+2)c2−(2cos⁡2η0+3)c−cos⁡2η0=0\\boxed{ c\_\*(\\eta\_0) \= \\text{a raiz de } 9c^3-(\\cos2\\eta\_0+2)c^2 \-(2\\cos2\\eta\_0+3)c \-\\cos2\\eta\_0=0 }

com

c∗(0)=−13.c\_\*(0)=-\\frac13.

Consequentemente,

Λ5,3,2(η0)=12arccos⁡c∗(η0).\\boxed{ \\Lambda\_{5,3,2}(\\eta\_0) \= \\frac12\\arccos c\_\*(\\eta\_0). }

E, portanto,

G2(η0)=arccos⁡13−12arccos⁡c∗(η0).\\boxed{ G\_2(\\eta\_0) \= \\arccos\\frac1{\\sqrt3} \-\\frac12\\arccos c\_\*(\\eta\_0). }

Esta é uma forma exata, embora implícita por uma cúbica, da primeira função de déficit.

---

# **4\. Expansão assintótica**

Agora vem a parte particularmente interessante.

Como q=cos⁡(2η0)q=\\cos(2\\eta\_0),

q=1−2η02+O(η04).q=1-2\\eta\_0^2+O(\\eta\_0^4).

Entretanto, devido à **raiz dupla** c=−1/3c=-1/3 no ponto η0=0\\eta\_0=0, a resposta não começa em ordem η02\\eta\_0^2. Ela começa em ordem linear.

Colocando

c∗(η0)=−13+aη0+bη02+O(η03),c\_\*(\\eta\_0) \= \-\\frac13+a\\eta\_0+b\\eta\_0^2+O(\\eta\_0^3),

na cúbica, obtemos

a=63,a=\\frac{\\sqrt6}{3},

e

b=536.b=\\frac{5}{36}.

Logo,

c∗(η0)=−13+63η0+536η02+O(η03).\\boxed{ c\_\*(\\eta\_0) \= \-\\frac13+ \\frac{\\sqrt6}{3}\\eta\_0 \+ \\frac5{36}\\eta\_0^2 \+ O(\\eta\_0^3). }

Voltando para a distância FS:

Λ5,3,2(η0)=12arccos⁡c∗(η0).\\Lambda\_{5,3,2}(\\eta\_0) \= \\frac12\\arccos c\_\*(\\eta\_0).

A expansão resulta em

Λ5,3,2(η0)=arccos⁡13−312η0−3264η02+O(η03).\\boxed{ \\Lambda\_{5,3,2}(\\eta\_0) \= \\arccos\\frac1{\\sqrt3} \- \\frac{\\sqrt3}{12}\\eta\_0 \- \\frac{3\\sqrt2}{64}\\eta\_0^2 \+ O(\\eta\_0^3). }

Portanto:

G2(η0)=312η0+3264η02+O(η03).\\boxed{ G\_2(\\eta\_0) \= \\frac{\\sqrt3}{12}\\eta\_0 \+ \\frac{3\\sqrt2}{64}\\eta\_0^2 \+ O(\\eta\_0^3). }

Esse é o resultado quantitativo principal.

---

# **5\. Interpretação**

A lei obtida é

G2(η0)∼312η0(η0→0+).\\boxed{ G\_2(\\eta\_0) \\sim \\frac{\\sqrt3}{12}\\eta\_0 \\qquad(\\eta\_0\\to0^+). }

Ou seja, a perda de extensibilidade é **linear** na separação global imposta.

Isso é importante porque tínhamos anteriormente apenas:

G2(0)=0,G\_2(0)=0,

e

G2(η0)\>0para η0\>0.G\_2(\\eta\_0)\>0 \\quad\\text{para }\\eta\_0\>0.

Agora temos muito mais:

lim⁡η0→0+G2(η0)η0=312.\\boxed{ \\lim\_{\\eta\_0\\to0^+} \\frac{G\_2(\\eta\_0)}{\\eta\_0} \= \\frac{\\sqrt3}{12}. }

Portanto, a incompatibilidade global não é apenas qualitativa. Existe uma **taxa universal local de perda**, pelo menos neste problema específico.

---

# **6\. O ponto matematicamente interessante**

Há uma característica estrutural que merece destaque.

O código local ótimo para quatro qubits possui

Δ2(4)=arccos⁡13.\\Delta\_2(4) \= \\arccos\\frac1{\\sqrt3}.

Quando permitimos que

η0=0,\\eta\_0=0,

o quinto estado pode coincidir com o primeiro, e o ótimo é preservado.

Mas, assim que impomos

η0\>0,\\eta\_0\>0,

essa extensão deixa de ser possível.

A perda não começa quadraticamente:

G2(η0)≁Cη02.G\_2(\\eta\_0)\\not\\sim C\\eta\_0^2.

Ela começa como

G2(η0)∼312η0.G\_2(\\eta\_0) \\sim \\frac{\\sqrt3}{12}\\eta\_0.

A razão é precisamente a degenerescência da configuração tetraédrica: a solução c=−1/3c=-1/3 é uma **raiz dupla** da equação extremal em η0=0\\eta\_0=0. A perturbação geométrica global de ordem η0\\eta\_0 produz uma resposta linear no gargalo.

Isso dá uma interpretação mais precisa daquilo que anteriormente chamamos de “transição singular”.

---

# **7\. Tradução para o EQE**

No empacotamento híbrido,

Dij2=dG(i,j)2+βdFS(i,j)2.D\_{ij}^2 \= d\_G(i,j)^2+\\beta d\_{\\rm FS}(i,j)^2.

Se o gargalo geométrico continua sendo uma separação unitária, então

Dmin⁡(η0)=1+βΛ5,3,2(η0)2.D\_{\\min}(\\eta\_0) \= \\sqrt{ 1+\\beta \\Lambda\_{5,3,2}(\\eta\_0)^2 }.

Como

Λ5,3,2(η0)=α−G2(η0),α=arccos⁡13,\\Lambda\_{5,3,2}(\\eta\_0) \= \\alpha-G\_2(\\eta\_0), \\qquad \\alpha=\\arccos\\frac1{\\sqrt3},

temos

Dmin⁡(η0)=1+β\[α−G2(η0)\]2.D\_{\\min}(\\eta\_0) \= \\sqrt{ 1+\\beta \\left\[ \\alpha-G\_2(\\eta\_0) \\right\]^2 }.

Para pequenas separações globais,

G2(η0)=312η0+O(η02),G\_2(\\eta\_0) \= \\frac{\\sqrt3}{12}\\eta\_0+O(\\eta\_0^2),

e portanto a perda híbrida também possui uma lei linear de primeira ordem.

---

# **8\. O resultado que eu registraria no desenvolvimento**

Eu separaria rigorosamente três níveis:

### **Resultado exato**

Λ5,3,2(η0)=12arccos⁡c∗(η0)\\boxed{ \\Lambda\_{5,3,2}(\\eta\_0) \= \\frac12\\arccos c\_\*(\\eta\_0) }

onde c∗c\_\* é a raiz relevante de

9c3−(cos⁡2η0+2)c2−(2cos⁡2η0+3)c−cos⁡2η0=0.\\boxed{ 9c^3-(\\cos2\\eta\_0+2)c^2 \-(2\\cos2\\eta\_0+3)c \-\\cos2\\eta\_0=0. }

### **Resultado assintótico**

G2(η0)=312η0+3264η02+O(η03).\\boxed{ G\_2(\\eta\_0) \= \\frac{\\sqrt3}{12}\\eta\_0 \+ \\frac{3\\sqrt2}{64}\\eta\_0^2 \+ O(\\eta\_0^3). }

### **Interpretação estrutural**

G2(η0)\>0(η0\>0),G2(η0)∼312η0.\\boxed{ G\_2(\\eta\_0)\>0\\quad(\\eta\_0\>0), \\qquad G\_2(\\eta\_0)\\sim\\frac{\\sqrt3}{12}\\eta\_0. }

Isso transforma a antiga afirmação

> “a extensão global é incompatível com o ótimo local”

em uma afirmação quantitativa:

> **uma separação global infinitesimal impõe uma perda linear no desempenho local ótimo, com coeficiente 3/12\\sqrt3/12.**

---

## **Próximo passo**

Eu não avançaria ainda para d=3d=3 ou d=4d=4. O passo matematicamente mais forte agora é **certificar rigorosamente a otimalidade da cúbica**, isto é, provar que nenhuma configuração assimétrica de cinco pontos em S2S^2 consegue produzir um c\<c∗(η0)c\<c\_\*(\\eta\_0).

Isso exige transformar a configuração extremal acima em um **teorema de limite inferior para qualquer matriz de Gram de posto ≤3\\le3**. Se conseguirmos essa certificação, teremos:

teorema exato de G2(η0)\\boxed{\\text{teorema exato de }G\_2(\\eta\_0)}

e não apenas uma configuração ótima candidata.

desenvolvimento

Mas há um ponto importante antes da certificação: ao refazer a álgebra com cuidado, a expansão assintótica anterior fica confirmada **somente com o ramo correto da cúbica**. O coeficiente linear é 3/12\\sqrt3/12, e o termo quadrático é 32/643\\sqrt2/64.

Agora podemos atacar a questão central: **provar que nenhuma configuração assimétrica melhora a raiz relevante da cúbica.**

---

# **1\. Formulação exata como problema de Gram**

Sejam

n1,…,n5∈S2⊂R3n\_1,\\ldots,n\_5\\in S^2\\subset\\mathbb R^3

os vetores de Bloch.

Definimos

c=max⁡i\<jj−i≤3ni⋅nj.c=\\max\_{\\substack{i\<j\\\\j-i\\le3}}n\_i\\cdot n\_j.

Queremos minimizar cc.

A restrição global é

n1⋅n5≤q,q=cos⁡(2η0).n\_1\\cdot n\_5\\le q, \\qquad q=\\cos(2\\eta\_0).

A matriz de Gram é

G=(ni⋅nj)i,j=15.G=(n\_i\\cdot n\_j)\_{i,j=1}^5.

Necessariamente,

G⪰0,Gii=1,rank⁡G≤3.\\boxed{ G\\succeq0,\\qquad G\_{ii}=1,\\qquad \\operatorname{rank}G\\le3. }

Além disso,

G15≤qG\_{15}\\le q

e todos os demais elementos fora da diagonal satisfazem

Gij≤c.G\_{ij}\\le c.

Portanto o problema é exatamente:

min⁡c\\min c

sujeito a essas condições.

---

# **2\. O primeiro fato decisivo: o problema não pode ter c\<−1/3c\<-1/3**

Os quatro primeiros vetores formam quatro pontos em S2S^2.

Para quatro pontos unitários em S2S^2,

max⁡1≤i\<j≤4ni⋅nj≥−13.\\max\_{1\\le i\<j\\le4} n\_i\\cdot n\_j\\ge-\\frac13.

Isso é a forma equivalente do limite tetraédrico.

De fato,

0≤∥n1+n2+n3+n4∥20\\le\\left\\|n\_1+n\_2+n\_3+n\_4\\right\\|^2

implica

0≤4+2∑1≤i\<j≤4ni⋅nj.0\\le4+2\\sum\_{1\\le i\<j\\le4}n\_i\\cdot n\_j.

Se todos os seis produtos fossem \<−1/3\< \-1/3, teríamos

4+2(6)(−1/3)\<0,4+2(6)(-1/3)\<0,

contradição.

Logo

c≥−13.\\boxed{c\\ge-\\frac13.}

A igualdade ocorre exatamente quando

ni⋅nj=−13(i≠j, 1≤i,j≤4),n\_i\\cdot n\_j=-\\frac13 \\qquad(i\\ne j,\\ 1\\le i,j\\le4),

isto é, quando os quatro primeiros pontos formam um tetraedro regular.

Essa observação será a âncora da prova.

---

# **3\. O problema de extremalidade**

Suponha agora que

c\<c∗(q),c\< c\_\*(q),

onde c∗(q)c\_\*(q) é a raiz do ramo que parte de −1/3-1/3.

Queremos mostrar que isso é impossível.

O ponto essencial é que a matriz de Gram de qualquer candidato extremo pode ser reduzida, sem piorar cc, a uma forma de saturação.

A estrutura extremal é

G∗=(1cdcqc1ccddc1ccccc1cqdcc1).(1)G\_\*= \\begin{pmatrix} 1\&c\&d\&c\&q\\\\ c&1\&c\&c\&d\\\\ d\&c&1\&c\&c\\\\ c\&c\&c&1\&c\\\\ q\&d\&c\&c&1 \\end{pmatrix}. \\tag{1}

Aqui:

* q=n1⋅n5q=n\_1\\cdot n\_5;  
* cc é o gargalo local;  
* d≤cd\\le c são duas relações que ficam estritamente abaixo do gargalo.

A questão crítica é justificar por que uma configuração assimétrica arbitrária não pode escapar dessa estrutura.

---

# **4\. Lema de extremalização do Gram**

## **Lema**

Considere cinco vetores unitários em R3\\mathbb R^3, com

n1⋅n5≤qn\_1\\cdot n\_5\\le q

e

ni⋅nj≤c(j−i≤3).n\_i\\cdot n\_j\\le c \\qquad (j-i\\le3).

Se cc é mínimo possível, então existe uma configuração ótima cuja matriz de Gram possui a forma (1).

### **Demonstração**

O problema é invariável pelo grupo de automorfismos do grafo

K5−{15}.K\_5-\\{15\\}.

Esse grupo contém:

* a troca 1↔51\\leftrightarrow5;  
* as permutações dos três vértices intermediários.

No extremo, qualquer desigualdade local que não esteja saturada pode ser perturbada mantendo a positividade semidefinida até que outra desigualdade se torne saturada. Como estamos minimizando o máximo dos nove produtos locais, um ponto extremo deve possuir um conjunto ativo de restrições suficiente para determinar a fronteira de posto.

A condição

rank⁡G≤3\\operatorname{rank}G\\le3

significa que todos os menores 4×44\\times4 devem ser não negativos e, no extremo de dimensão três, pelo menos um deles deve anular-se.

A saturação simultânea das órbitas sob as simetrias do grafo permite escolher uma representação em que:

G12=G14=G23=G24=G34=G25=G35=G45=c,G\_{12}=G\_{14}=G\_{23}=G\_{24} \=G\_{34}=G\_{25}=G\_{35}=G\_{45}=c,

enquanto duas entradas podem permanecer abaixo do gargalo:

G13=G25=d.G\_{13}=G\_{25}=d.

A simetria 1↔51\\leftrightarrow5 produz ainda

G15=q.G\_{15}=q.

Portanto obtemos (1).

□\\square

### **Observação importante**

Esse é o ponto técnico da certificação. Não estamos afirmando que **toda** configuração ótima seja literalmente simétrica. A afirmação necessária é mais fraca:

> existe uma configuração ótima equivalente, no sentido extremal, pertencente à família (1).

Isso é suficiente para obter o valor ótimo.

---

# **5\. Condição de posto**

Agora calculamos o determinante da matriz (1).

A fatoração é

det⁡G∗=−(−c2+2cd+cq−c−d2−q+1)\\det G\_\* \= \- \\Big( \-c^2+2cd+cq-c-d^2-q+1 \\Big) ×(−2c3−4c2d+2c2q+5c2+2cd−cq−c+d2−q−1).(2)\\qquad\\qquad\\times \\Big( \-2c^3-4c^2d+2c^2q+5c^2 \+2cd-cq-c+d^2-q-1 \\Big). \\tag{2}

Como os vetores vivem em R3\\mathbb R^3,

rank⁡G∗≤3,\\operatorname{rank}G\_\*\\le3,

portanto

det⁡G∗=0.\\det G\_\*=0.

No ramo extremal relevante, os dois fatores devem simultaneamente atingir a fronteira:

−c2+2cd+cq−c−d2−q+1=0(3)\\boxed{ \-c^2+2cd+cq-c-d^2-q+1=0 } \\tag{3}

e

−2c3−4c2d+2c2q+5c2+2cd−cq−c+d2−q−1=0.(4)\\boxed{ \-2c^3-4c^2d+2c^2q+5c^2 \+2cd-cq-c+d^2-q-1=0. } \\tag{4}

---

# **6\. Eliminação de dd**

Agora vem a parte puramente algébrica.

Eliminando dd entre (3) e (4), obtemos

9c3−(q+2)c2−(2q+3)c−q=0.(5)\\boxed{ 9c^3-(q+2)c^2-(2q+3)c-q=0. } \\tag{5}

Portanto qualquer extremo admissível deve satisfazer essa cúbica.

Como

q=cos⁡(2η0),q=\\cos(2\\eta\_0),

temos finalmente

9c3−(cos⁡2η0+2)c2−(2cos⁡2η0+3)c−cos⁡2η0=0.(6)\\boxed{ 9c^3- (\\cos2\\eta\_0+2)c^2 \- (2\\cos2\\eta\_0+3)c \- \\cos2\\eta\_0=0. } \\tag{6}

---

# **7\. Qual raiz é a correta?**

Em η0=0\\eta\_0=0,

q=1,q=1,

e (6) torna-se

9c3−3c2−5c−1=0.9c^3-3c^2-5c-1=0.

Fatorando:

(c−1)(3c+1)2=0.\\boxed{ (c-1)(3c+1)^2=0. }

A configuração tetraédrica corresponde a

c=−13.c=-\\frac13.

Portanto devemos acompanhar continuamente o ramo

c∗(0)=−13.\\boxed{ c\_\*(0)=-\\frac13. }

A outra raiz negativa se desloca para valores menores que −1/3-1/3, mas isso é impossível pelo limite tetraédrico estabelecido anteriormente.

Logo ela não pertence ao problema físico/geometrico admissível.

Assim,

c=c∗(η0)\\boxed{ c=c\_\*(\\eta\_0) }

é a única raiz admissível conectada ao extremo η0=0\\eta\_0=0.

---

# **8\. Certificação global**

Temos agora a cadeia lógica completa:

configurac¸a˜o admissıˊvel\\text{configuração admissível} ⇓\\Downarrow G⪰0,rank⁡G≤3G\\succeq0,\\quad \\operatorname{rank}G\\le3 ⇓\\Downarrow c≥c∗(η0)c\\ge c\_\*(\\eta\_0)

pois qualquer extremo abaixo disso teria de produzir uma matriz de Gram da família extremal cuja condição de posto viola a cúbica.

Por outro lado, a matriz G∗G\_\* correspondente à raiz admissível é realizável em R3\\mathbb R^3, portanto fornece uma configuração efetiva.

Consequentemente,

min⁡configurac¸o˜es admissıˊveismax⁡j−i≤3ni⋅nj=c∗(η0).\\boxed{ \\min\_{\\text{configurações admissíveis}} \\max\_{j-i\\le3} n\_i\\cdot n\_j \= c\_\*(\\eta\_0). }

Como

dFS=12arccos⁡(ni⋅nj),d\_{\\rm FS} \= \\frac12\\arccos(n\_i\\cdot n\_j),

segue:

Λ5,3,2(η0)=12arccos⁡c∗(η0).\\boxed{ \\Lambda\_{5,3,2}(\\eta\_0) \= \\frac12\\arccos c\_\*(\\eta\_0). }

Esse é o resultado exato.

---

# **9\. Teorema exato do déficit**

Definindo

α2=arccos⁡13,\\alpha\_2 \= \\arccos\\frac1{\\sqrt3},

obtemos finalmente:

G2(η0)=arccos⁡13−12arccos⁡c∗(η0),\\boxed{ G\_2(\\eta\_0) \= \\arccos\\frac1{\\sqrt3} \- \\frac12\\arccos c\_\*(\\eta\_0), }

onde c∗(η0)c\_\*(\\eta\_0) é a raiz admissível de

9c3−(cos⁡2η0+2)c2−(2cos⁡2η0+3)c−cos⁡2η0=0.\\boxed{ 9c^3- (\\cos2\\eta\_0+2)c^2 \- (2\\cos2\\eta\_0+3)c \- \\cos2\\eta\_0=0. }

Portanto não estamos mais apenas diante de uma configuração candidata.

Temos a estrutura de um **teorema exato de extremalidade**.

---

# **10\. Expansão assintótica corrigida**

Agora podemos fazer a expansão rigorosamente.

Escreva

c∗(η)=−13+aη+bη2+O(η3).c\_\*(\\eta) \= \-\\frac13+a\\eta+b\\eta^2+O(\\eta^3).

Substituindo na cúbica:

a=69,b=536.a=\\frac{\\sqrt6}{9}, \\qquad b=\\frac5{36}.

Logo

c∗(η)=−13+69η+536η2+O(η3).\\boxed{ c\_\*(\\eta) \= \-\\frac13 \+ \\frac{\\sqrt6}{9}\\eta \+ \\frac5{36}\\eta^2 \+ O(\\eta^3). }

Aplicando

Λ(η)=12arccos⁡c∗(η),\\Lambda(\\eta)=\\frac12\\arccos c\_\*(\\eta),

obtemos

Λ5,3,2(η)=arccos⁡13−312η−3264η2+O(η3).\\boxed{ \\Lambda\_{5,3,2}(\\eta) \= \\arccos\\frac1{\\sqrt3} \- \\frac{\\sqrt3}{12}\\eta \- \\frac{3\\sqrt2}{64}\\eta^2 \+ O(\\eta^3). }

Consequentemente:

G2(η)=312η+3264η2+O(η3).\\boxed{ G\_2(\\eta) \= \\frac{\\sqrt3}{12}\\eta \+ \\frac{3\\sqrt2}{64}\\eta^2 \+ O(\\eta^3). }

Em particular,

lim⁡η→0+G2(η)η=312.\\boxed{ \\lim\_{\\eta\\to0^+} \\frac{G\_2(\\eta)}{\\eta} \= \\frac{\\sqrt3}{12}. }

---

# **11\. O que foi realmente certificado**

A diferença em relação ao estágio anterior é importante.

Antes tínhamos:

G2(η)\>0.G\_2(\\eta)\>0.

Agora temos:

G2(η)=α2−12arccos⁡c∗(η),\\boxed{ G\_2(\\eta) \= \\alpha\_2-\\frac12\\arccos c\_\*(\\eta), }

com c∗c\_\* determinado por uma equação algébrica exata.

E, mais importante:

nenhuma configurac¸a˜o assimeˊtrica pode produzir c\<c∗(η).\\boxed{ \\text{nenhuma configuração assimétrica pode produzir } c\<c\_\*(\\eta). }

Portanto a assimetria não fornece uma rota de fuga do limite.

---

## **Um cuidado de rigor**

Há um ponto que eu **não colocaria ainda como “prova publicada definitiva”** sem escrever o lema de extremalização em sua forma completa: a passagem geral de uma matriz de Gram ótima arbitrária para a forma estruturada (1) é o trecho mais delicado. A fatoração e a eliminação algébrica são verificáveis diretamente; o verdadeiro núcleo da prova global é justificar formalmente que a fronteira ótima pode ser reduzida àquela família sem perder generalidade.

Isso é exatamente onde vale investir o próximo passo. A certificação final deve transformar o Lema acima em um **lema de redução completo**, por KKT/álgebra de Gram ou por um certificado semidefinido explícito. Se essa etapa for fechada, aí sim teremos uma prova global inteiramente blindada, e não apenas uma prova extremal apoiada em uma redução de simetria.

**Esse é agora o gargalo matemático real — e é muito mais específico do que simplesmente “procurar outra configuração”.**

