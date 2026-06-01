Interpolación
Interpolación

Interpolación

Datos a inducir: completar o “extrapolar”

Búsqueda de una ley o explicación para un
fenómeno físico, social o económico

Construcción de un programa o estructura a

partir de datos

Series… ¿en serio?

1, 2, 4, 5, 7, 8, 10, 11,…
2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, …
4, 3, 3, 4, 6, 5, 4, 5, 4, 5, …
0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 1, 11, 21, 31, ...

¿Y ahora qué?

1, 2, …
1, …
…

?

Completando…

• A un problema (matemático) le pueden pasar 2

cosas: que no tenga solución o que tenga
– Si tiene solución, le pueden pasar 2 cosas: que tenga

una sola o que tenga más de una.

• Si tiene más de una, le pueden pasar 2 cosas: que tenga

finitas o que tenga infinitas.

– Si tiene infinitas, le pueden pasar dos cosas: que haya valores

que no sean solución, o que cualquier valor sea solución.
• "Completar la secuencia" es un ejemplo del

último caso. Dista muchísimo de tener solución
única: vale cualquier respuesta.

• Termina siendo una cuestión cultural.

¿Hay “solución” a esto?

• La matemática es tan poderosa y compleja que
puede estudiar las innumerables motivaciones
que puede tener buscar/calcular un valor.

• Interesan “soluciones” con el uso de

determinado lenguaje

• Funciones de alguna clase: lineales, o

polinomiales, o algebraicas, o medibles, o
computables…

• Nos conformaremos con la búsqueda de

funciones que sean polinomios.

Ejemplo típico (qué más da)

1, 4, 9, 16, 25, ...

• Interpolación de Lagrange
• Interpolación de Newton
• Interpolación mediante diferencias divididas

Hagamos la diferencia

36      f(x) = x2

11

1     4     9    16    25
3     5     7     9
2     2     2
0     0
0

0

2

0

Hagamos la diferencia

1    2    4    8
1    2    4
1    2
1

Hagamos la diferencia

1    2    4    8    15
1    2    4    7
1    2    3
1    1

¡no da 16!

Caja y bolita

Se puede interpretar de varias formas

Ley de inercia

Más vueltas para la bola…

Más vueltas: pará…bola

0                 1

0  1  1  x
1  0 -1
-1 -1

0  0  1  y
0  1  2
1  1

x = 0

y = 3

0

1

2

3

(x,y) = (0,3)

Interés compuesto

• Se puede buscar una solución ¿elegante?

¿interesante? (¿Qué es eso?)

• Todo pasa por encontrar la vuelta, que

nunca es única.

• Esos tests que dicen medir inteligencia…
miden como pocos los conocimientos de
los que los fabricaron y promueven.

¿Qué sigue? Armar funciones

Dados finitos puntos de |R2 que representan
pares entrada-salida (no contradictorios),
hallar una función que dada cada entrada
devuelva la salida correspondiente.

Ej.

(1 , 2)
(2 , 4)
(3 , 6)
(4 , 8)

¿Qué sigue? Armar funciones

Es decir, dados (x0,y0), (x1,y1),…, (xn,yn) ,
encontrar / elegir / armar una función
f : |R  → |R  tal que
f(xi) = yi

para i = 0, 1, …, n.

Funciones que funcionan…

f(0) = 1
f(1) = 2

a) f(x) = x + 1
b) f(x) = 2x2 – x + 1
c) f(x) = 2x
d) f(x) = sen(    ) + 1
e) …

Polinomios

n

P(x)    =   Σ ai xi = a0 + a1 x + a2 x2 + … + an xn

i=0

a0, a1, a2, …, an son constantes, an

≠ 0

gr P = n = grado de la potencia más alta
de x en P(x)

¿Por qué polinomios?

x + 1
– x + 9x4 + (3x – 6) – 11

2x3 – 4x + 7

(2x + 1)(x2 – 8) + 3
5(x – x6)

• “Máquinas de calcular”, funciones “fáciles”
de calcular, implementables en lenguajes
variados…

• Funciones sencillas de representar,

describir o implementar.

• Funciones representativas (densas).

Interpol: polinomio se busca

• Dados en |R2 los puntos

(x0,y0), (x1,y1),…, (xn,yn) (son n+1 puntos)
donde todos los xi son distintos dos a dos,
hallar un polinomio que pase por ellos…

… que sea de grado lo más bajo posible
… hallarlo vía razonablemente pocas

operaciones

Lo que hay

Teorema de Lagrange

Sea n ≥ 0. Dados n+1 puntos de |R2 sin
abscisas comunes, existe un único
polinomio P con gr(P) ≤ n que pasa por
ellos.

Este P se llama el polinomio interpolador de

Lagrange para los puntos dados.

Método de Newton

Es otro método para hallar un polinomio

interpolador de grado mínimo.

Es iterativo/inductivo.
Comienza hallando un polinomio que pase

sólo por (x0,y0), de grado mínimo.
¡Fácil! Tomar
un polinomio constante.

P(x) ≡ y0

Método de Newton

Idea:

Luego de hallado el polinomio Pm que
pasa por (x0,y0), (x1,y1),…, (xm,ym),
hallamos un polinomio Pm+1 que pase por
todos ellos y el punto siguiente (xm,ym)

Es decir, agregar un punto más.

Método de Newton

P1(x) = P0(x)   +   ?

P1(x) = P0(x) + expresión que se anule en x0

P1(x) = P0(x) + c(x-x0)

Método de Newton

P1(x) = P0(x) + c(x-x0)

Y necesitamos que valga

P1(x1) = y1

Luego

y1 = P0(x1) + c(x1-x0)

Método de Newton

Entonces despejamos
y1 – P0(x1)

c

=

(x1-x0)

Conociendo el valor de c, obtenemos
el polinomio P1

P1(x) = P0(x) + c(x-x0)
Ahora, P1 pasa por (x0,y0), (x1,y1)

Método de Newton

Pm+1(x) = Pm(x)   +   ?

Pm+1(x) = Pm(x) + expresión que se anule en

x0, x1, …, xm

Pm+1(x) = Pm(x) + c(x-x0)(x-x1)…(x-xm)

Método de Newton

Pm+1(x) = Pm(x) + c(x-x0)(x-x1)…(x-xm)

Y necesitamos que valga
Pm+1(xm+1) = ym+1

Luego

ym+1 = Pm(xm+1) + c(xm+1-x0)(xm+1-x1)…(xm+1-xm)

Método de Newton

Entonces despejamos

ym+1 – Pm(xm+1)

c

=

(xm+1-x0)(xm+1-x1)…(xm+1-xm)

Conociendo el valor de c (en cada paso es un

nuevo c), obtenemos el polinomio Pm+1

Pm+1(x) = Pm(x) + c(x-x0)(x-x1)…(x-xm)

Método de Newton

En cada paso habrá un valor cm

Pm+1(x) = Pm(x) + cm(x-x0)(x-x1)…(x-xm)

Método de Newton

Así iterativamente se van armando
pasa por (x0,y0)
P0
pasa por (x0,y0), (x1,y1)
P1
pasa por (x0,y0), (x1,y1), (x2,y2)
P2
.
:
Pn

pasa por (x0,y0), …, (xn,yn)

¡finalmente!

Polinomio buscado

Pn(x) = c0

+  c1(x-x0)
+  c2(x-x0)(x-x1)
+  c3(x-x0)(x-x1)(x-x2)
+   …
+  cn-1(x-x0)(x-x1)…(x-xn-1)

Forma de Newton

Ejemplo 1

1

2

3

4

f(1) = 2
f(3) = 4
f(4) = -1

(x0,y0) = (1, 2)
(x1,y1) = (3, 4)
(x2,y2) = (4,-1)

Ejemplo 1

f(1) = 2
f(3) = 4
f(4) = -1

1

2

3

4

P0(x) = 2
P1(x) = 2 + c0(x-1)
4 = P1(3) = 2 + c0(3-1) ⇒ c0 = 1

P1(x) = 2 + (x-1) = x+1

Ejemplo 1

f(1) = 2
f(3) = 4
f(4) = -1

1

2

3

4

P1(x) = x+1
P2(x) = x+1 + c1(x-1)(x-3)
-1 = P2(4) = 4 + 1 + c1(4-1)(4-3) ⇒ c1 = -2

⇒ P2(x) = x+1 - 2(x-1)(x-3)
⇒ P2(x) = -2x2 + 9x - 5

P2(x) = -2x2 + 9x - 5

Unicidad: no hay otra

Con las condiciones anteriores:

P(xi) = yi para i = 0, 1, …, n
gr(P) ≤ n

se puede demostrar que este polinomio
interpolador P es único

Ejemplo 2

-4  -3  -2  -1   0   1   2   3   4   5   6   7

f(-3)  = 4
f( 3)  = 4
f( 5)  = 4

P2(x) = 4

(las cm dan 0, todos los Pm son iguales)

Ejemplo 3

n = 1
(x0,y0)
(x1,y1)

-4  -3  -2  -1   0   1   2   3   4   5   6   7

P1(x)

=
=

ax + b
c0 + c1(x-x0)

¡Recta!

Observaciones (geométricas)

Por 2 puntos distintos (sin abscisas
comunes) pasa una única recta.

Por 3 puntos distintos sin abscisas comunes
pasa una única parábola (hipótesis de no
alineados, de otro modo, una parábola
límite/degenerada).

Observaciones (geométricas)

Se marcan 3 puntos distintos pertenecientes
a una parábola no degenerada. Esos 3
puntos, ¿podrían estar alineados?

Pista: son n+1 los puntos, entonces recordar

la unicidad del polinomio interpolador.

Ventajas del método de Newton

• Es iterativo y no depende del orden en

que vengan los datos.

• Aprovecha el trabajo previo de cálculo

para puntos anteriores - es incremental,
algo deseable en la vida real.

Conclusiones

• Aprovechar los polinomios, evaluables en

todo esquema de cálculo y de
programación usando lenguajes de alto
nivel.

• No nos restringimos a calcular “qué sigue”
en una secuencia sino ubicar un valor en
alguna posición de ésta; más aún, de
hallar una ley general...

Conclusiones

• Lo que antecede es tan sólo uno de tantos

métodos iterativos sobre estructuras
diversas.

• Hallar / armar funciones se ve como

actividad constructiva: construcción de
polinomios (funciones, programas…) de
acuerdo con especificaciones.

Aplicaciones

• Compresión de datos.

• Procesamiento de imágenes.

• Aprendizaje, data mining, “big data”.

¿Poco tiempo para series?

LMMJVSD

Regresión lineal
Regresión lineal

Idea

• Continuamos con la búsqueda de

patrones en datos.

• Se trata de buscar una recta (polinomio de

grado ≤ 1) que pase “cerca” de varios
puntos dados que denotan observaciones
o mediciones.

• Que esa recta tenga el menor “error”
posible con respecto a esos puntos.

Motivación

f(x) = ax + b

y

Rectas

(a,b)

Cada recta queda identificada por su par
(a,b), salvo las verticales, que excluimos.

x

Error

• Error de una recta con respecto a un

punto dado

Ei(a,b) = | axi + b – yi |

Ei(a,b)2 = (axi + b – yi)2

yi

xi

Error

• Error de una recta con respecto a un

conjunto dado de puntos (x1,y1), (x2, y2), …, (xn,yn)

E(a,b)

=     Σ Ei(a,b)2
=     Σ (axi + b – yi)2

error cuadrático

Todas estas sumatorias son desde 1 hasta n.

La mejor recta

Una recta está determinada
por (a,b).

La mejor será… la de
menor E(a,b).

Caso general: hallar a y b

Para quien lo sepa, recordar:

• Minimizar una función real de una variable.

Ej: g(t) = t2 – t + 1

Para hallar un mínimo local (o máximo local o punto de inflexión) de g, se

deriva esta función (con respecto a t) y se iguala a 0:

g’(t) = 0

⇒

2t – 1 = 0

⇒

t = ½

• Sirve para hallar extremos locales (etc.) de funciones derivables, no

otras.

• Para hallar extremos locales (etc.) de una función de varias

variables, basta con derivarla con respecto a cada variable, e
igualar todas a 0.

Método de cuadrados mínimos
Se dan n puntos, (x1,y1), (x2,y2), …, (xn,yn)  ∈ |R2.
En el problema general, el objetivo es hallar el mejor a y el mejor b de
modo que esta expresión (el error cuadrático) sea lo menor posible:

E(a, b)  =  Σ(axi + b – yi)2

Buscamos una recta entre todas las que existen, con lo cual las
variables (incógnitas) son a y b.

Hay que minimizar esta función de 2 variables E(a, b) para hallar el
mejor par (a, b).

Se resuelve derivando con respecto a a y con respecto a b, e igualando
ambas expresiones a 0:

E’a(a, b)
E’b(a, b)

=
=

0
0

Cálculo

E(a, b)  =  Σ(axi + b – yi)2

E’a(a, b)  = Σ 2(axi + b – yi) . xi
= 2 Σ(axi + b – yi) . xi
= 2 Σ (axi
2 + bxi – yixi)
2 +  Σ bxi – Σ yixi)  = 0
= 2 (Σ axi
0
0

2 +  Σ bxi – Σ yixi
2 +  b Σ xi – Σ yixi

Σ axi
a Σ xi

=
=

a Σ xi

2 +  b Σ xi =  Σ xiyi

[1]

Cálculo

E(a, b)  =  Σ(axi + b – yi)2

E’b(a, b)  = Σ 2(axi + b – yi) . 1

= 2 Σ(axi + b – yi)
= 2 Σ (axi + b – yi)
= 2 (Σ axi + Σ b – Σ yi)   =
=
=

Σ axi + Σ b – Σ yi
a Σ xi + b Σ 1 – Σ yi

a Σ xi + b n  =  Σ yi

0
0
0

[2]

Ecuaciones obtenidas

a Σ xi
a Σ xi +  b n

2 +  b Σ xi = Σ xiyi
= Σ yi

[1]
[2]

El objetivo era hallar a y b.

Este es un sistema lineal de 2×2.

Forma matricial

2

Σ xi
Σ xi

Σ xi
n

a
b

=

Σ xiyi
Σ yi

a

=

b

=

n Σ xiyi – Σ xi

Σ yi

n Σ xi

2  – (Σ xi)2

Σ xi

2Σ yi – Σ xi

Σ xiyi

n Σ xi

2  – (Σ xi)2

Otra forma

n Σ xiyi – Σ xi

Σ yi

Cov (x , y)

a

=

=

n Σ xi

2  – (Σ xi)2

Var ( x )

b

=

Σ yi – a Σ xi

n

Ejercicios

• Hallar la mejor recta para el ejemplo del
costo del seguro en función del salario.

• Graficar la recta obtenida.
• Programar en R (o en otro lenguaje) el
cálculo de a y b, procurando que se
haga la menor cantidad posible de
operaciones elementales.

Ejercicios opcionales

- Hallar la mejor curva de la forma y = a x + 1 que

aproxime a n puntos dados.

- Usado las fórmulas para a y b anteriores, hallar
la mejor curva de la forma y = c (x – 2) + d que
aproxime a n puntos dados.

Justificación del criterio

• ¿Por qué cuadrados?

– Son simples para derivar.
– Representan la distancia euclidiana.

• ¿Por qué el par (a,b) hallado es un mínimo local

y no otra cosa?
– Argumento intuitivo: puede haber rectas tan “malas”

como se quiera.

– Si hacemos crecer a o b más allá de un cierto valor,
el valor de la función E(a,b) crecerá arbitrariamente,
luego E(a,b) no tiene máximo.

Aplicaciones

• Estadística en general
• Transporte
• Procesamiento de imágenes
• Machine learning

Conclusión

• Aplicar regresión lineal tiene sentido cuando se
pueda asumir que los datos medidos siguen un
comportamiento aproximadamente lineal.

• En cambio, la interpolación polinomial sirve para
hallar un polinomio que pase exactamente por
varios puntos dados, permitiendo que tenga un
grado variable (aunque acotado).

• La regresión lineal sirve para hallar una recta,
es decir polinomio de grado ≤ 1, pero entonces
este podrá pasar tan sólo “cerca” de los puntos
dados, en el sentido de cuadrados mínimos.

