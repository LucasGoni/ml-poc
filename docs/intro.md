Programación 3

P3

(cid:1) Temas de ciencia de datos y programación
(cid:1) Clases teórico-prácticas
(cid:1) Varias entregas de ejercicios
(cid:1) Un parcial escrito, con su recuperatorio
(cid:1) Examen final oral o escrito
(cid:1) Aula virtual:

https://aulavirtual.instituto.ort.edu.ar/course/view.php?id=880
(cid:1) Los slides no sustituyen a las clases, son sólo una
guía del contenido y podrían estar desactualizados.

Introducción a la estadística

Bibliografía

(cid:1) Brett Lantz, Machine Learning with R.

Second Edition. Packt Publishing.

(cid:1) Joseph C. Watkins, An Introduction to the

Science of Statistics: from Theory to
Implementation. Preliminary Edition.

(cid:1) Apuntes de cátedra y guías (aula virtual).
(cid:1) ...

Mínimo, máximo y rango

En todas estas definiciones se asume una
secuencia finita de datos numéricos (x1,…,xn)
que se omite cuando esté claro por el
contexto, y todas las sumatorias van de i = 1
hasta i = n. Los elementos podrían repetirse.

(cid:1) rango(x1,…,xn) =

( min(x1,…,xn) , max(x1,…,xn) )

Medidas de centralidad

(cid:1) Media aritmética o promedio
(cid:1) Cuartiles, deciles, percentiles
(cid:1) Medias ponderadas
(cid:1) Media geométrica
(cid:1) Mediana

Media aritmética

µ = 1/n Σ xi

= (x1 + x2 + … + xn) / n

Media aritmética

(cid:1) Virtudes

(cid:2) Es muy simple de calcular.
(cid:2) Es un buen representante si los datos son pocos (si se conoce

además el rango).

(cid:2) Es adecuada para tratamiento algebraico.
(cid:2) Para muchos datos, es poco sensible a las fluctuaciones o

errores de medición.

(cid:2) Se puede actualizar de manera muy eficiente…
(cid:2) Tiene muchas aplicaciones.

(cid:1) Defectos

(cid:2) Es sensible a valores extremos.
(cid:2) No se puede calcular con intervalos abiertos.
(cid:2) No se puede calcular con muestras incompletas.

Cuartiles, deciles, percentiles

(cid:1) El percentil p es el valor más bajo que es
mayor o igual que el p% de los valores.

(cid:1) Imaginar los valores ordenados, y dividirlo en

intervalos.

(cid:1) Que un valor esté en el percentil p significa
que hay pn / 100 valores debajo o igual.

(cid:1) Análogamente para cuartiles y deciles.

Media ponderada

(cid:1) Dado 0 ≤ wi ≤ 1 para 1 ≤ i ≤ n, con Σ wi = 1,

µw = Σ wixi

(cid:1) Consiste en un “promedio” en el cual a los
distintos valores se les puede asignar una
importancia diferente.

(cid:1) Ejemplos:

Propiedades

(cid:1) Si todos los xi son iguales,
(cid:1) ¿Cómo deben ser los wi para que µw = µ, es
decir resulte igual a la media clásica para
cualquier conjunto de valores xi?

µw = xi

Media geométrica

(cid:1)

µg =  n√ Πxi

En principio definida para los xi ≥ 0

Propiedades

(cid:1) µg ≤ µ
(cid:1) Si todos los xi son iguales, µg = µw = µ = xi
(cid:1) log µg(x) = µ(log x), luego
µg(x) = antilog(µ(log x))

Mediana

(cid:1) Mediana (sin agrupamientos):

(cid:2) Para n impar,

(cid:1) x~ =  x(n+1)/2

(cid:2) Para n par,

(cid:1) x~ =  ½ (xn/2 + x(n+2)/2)

i.e., el valor central

i.e., el promedio de los
dos valores centrales

(cid:1) Mediana con agrupamientos:

análogo pero sin contar datos repetidos

La mediana sin agrupamientos y n impar consiste
en el valor cuya posición es el promedio de las
posiciones.

Mediana

(cid:1) Virtudes

(cid:2) No es sensible a valores extremos.
(cid:2) Se puede calcular incluso con intervalos abiertos.
(cid:2) Se puede calcular incluso con muestras incompletas.

(cid:1) Defectos

(cid:2) No es un buen representante si los datos son pocos.
(cid:2) Es menos trivial de calcular que un promedio.
(cid:2) No es adecuada para tratamiento algebraico.
(cid:2) Es sensible a las fluctuaciones de los datos.

Moda

(cid:1) x^ = valor más frecuente en (x1,…,xn)

Es el valor que más veces aparece. Si hay
empates, no está claro cuál tomar. (Una
posibilidad es tomar el conjunto de todos
ellos.)

Moda

(cid:1) Virtudes

(cid:2) Es poco sensible a valores extremos.
(cid:2) Es fácil de calcular y entender.
(cid:2) Es un buen representante en general si además se conoce el

rango.

(cid:2) Se puede calcular incluso para clases con intervalos abiertos.
(cid:2) Se usa mucho en la actualidad…

(cid:1) Defectos

(cid:2) No tiene en cuenta todos los valores.
(cid:2) Es menos trivial de calcular que el promedio y la mediana.
(cid:2) Es susceptible a las fluctuaciones de los datos.
(cid:2) Los empates pueden ser un problema.
(cid:2) No es adecuada para tratamiento algebraico.

Medidas de dispersión: desviaciones
medias

(cid:1) Desviación media (a secas):

MD(x)  =  1/n Σ|xi - µ|

(cid:1) Desviación media de la mediana:

MD(x~)  =  1/n Σ|xi – x~|

(cid:1) Desviación media de la moda:

MD(x^)  =  1/n Σ|xi – x^|

Medidas de dispersión: coeficientes de
desvío medio

(cid:1) CMD(x) = MD(x) / µ

coeficiente de desvío o de variación

(cid:1) CMD(x) = MD(x~) / X~

coeficiente de desvío de la mediana

(cid:1) CMD(x) = MD(xˆ) / Xˆ

coeficiente de desvío de la moda

Medidas de dispersión

(cid:1) Varianza y desviación estándar:

var(x) = σ2 = 1/n Σ(xi - µ)2

sd(x) = σ = √1/n Σ(xi - µ)2 = √var(x)

(cid:1) Explicación

Propiedades

(cid:1) σ2 = 0  ⇔ todos los xi son iguales

(cid:1) σ2 =  1/n Σ(xi - µ)2 =  (1/n Σ xi

2) - µ2

Dem.

(pizarrón)

Varianza y desviación estándar

(cid:1) Virtudes

(cid:2) Con un solo valor dan una buena idea de todos.
(cid:2) Sencillos de calcular.
(cid:2) Muchas aplicaciones.

(cid:1) Defectos

(cid:2) No dan información de la posición absoluta.

Medidas de dispersión

Coeficiente de variación:

cv(x) = σ / µ = sd(x) / mean(x)

Posición

(cid:1) Ranking simple:

Se ordenan los valores y el ranking de cada uno de ellos es la
posición que ocupa (1, 2, 3…)

(cid:1) Ranking por percentiles (o deciles, etc.):

Se ordenan los valores y el ranking de cada uno de ellos es el
porcentaje (o decil, etc.) de los que son menores que él.

(cid:1) Z-scores

zi = (xi – µ) / σ
Z[i] = (x[i] – mean(x)) / var(x)

xi = µ +  zi σ

Propiedades

Si k es una constante,

(cid:1) mean(x + k) = mean(x) + k
(cid:1) mean(k x) = k mean(x)
(cid:1) mean(x + y) = mean(x) + mean(y)

(análogamente para medias ponderadas fijado el vector w)

(cid:1) median(x + k) = median(x) + k
(cid:1) median(k x) = k median(x)

Propiedades

Si k es una constante,

(cid:1) var(x + k) = var(x)
(cid:1) sd(x + k) = sd(x)

(cid:1) var(k x) = k2 var(x)
(cid:1) sd(k x) = |k| sd(x)

Ejercicio

(cid:1) Si x incluye cierta unidad (por ej. cm), ¿en

qué unidades se miden µ, σ, σ2, cv, Z-
scores?

Teorema de Chebyshev

(cid:1) Si k ≥ 1, para cualquier conjunto (finito) de

valores
(cid:2) al menos 1 − 1/k2 de estos están comprendidos
dentro de k desviaciones estándar de la media

(cid:2) equivalentemente, sus Z-scores están

comprendidos entre −k y k

(cid:2) equivalentemente, la proporción de valores fuera

del rango (µ – kσ, µ + kσ) es a lo sumo 1/k2.

Ejercicios

(cid:1) Comprobar o convencerse de que siempre valen

(cid:2) min(x) ≤ mean(x) ≤ max(x)
(cid:2) min(x) ≤ median(x) ≤ max(x).

(cid:1) Mostrar vectores x tales que mean(x) = median(x).
(cid:1) Mostrar otros tales que mean(x) < median(x).
(cid:1) Mostrar otros tales que mean(x) > median(x).
(cid:1) Mostrar otros tales que mean(x) = min(x).
(cid:1) Mostrar otros tales que median(x) = max(x).
(cid:1) Mostrar otros tales que estos cuatro valores sean

todos distintos entre sí.

Ejercicios

(cid:1) Determinar si siempre vale que un promedio
de promedios es igual al promedio de todos
los valores.

Por ejemplo, si alguien tiene calculados
separadamente los promedios de calificaciones
por año, y luego promedia estos valores,
¿necesariamente le dará lo mismo que promediar
todas las calificaciones de todos los años?

Ejercicios

(cid:1) Pregunta fácil: ¿Cómo definiría en R la

función range() si no estuviera ya definida?
(cid:1) Comprobar o convencerse de que siempre

vale diff(IQR(x)) ≤ diff(range(x)).

(cid:1) ¿Es verdad que siempre vale

mean(x) - median(x) ≤ diff(range(x))?

donde diff(a,b) = b-a

(continúa)

