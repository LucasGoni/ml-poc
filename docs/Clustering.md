Programación 3

Clustering jerárquico
k-means
K-NN

https://aulavirtual.instituto.ort.edu.ar/course/view.php?id=624&section=4

Aprendizaje automático

Puede ser de dos tipos:
• Supervisado
• No supervisado

Clustering

• Es un algoritmo de aprendizaje no

supervisado.

• Se basa en el agrupamiento de objetos
teniendo en las “distancias” entre ellos
según sus características.

• El objetivo es que un algoritmo encuentre

estos agrupamientos, a los que
llamaremos clusters.

Distancia euclidiana

Dados los puntos x = (x1,x2,…,xd) e
y = (y1,y2,…,yd), la distancia entre
ambos está dada por

Ángulo entre vectores

Dados los puntos x = (x1,x2,…,xd) e
y = (y1,y2,…,yd), el coseno del
ángulo entre ambos está dado por

Clustering jerárquico

Esquema general:

se comienza con cada punto = un cluster
a lo largo de los pasos, vamos decidiendo
cómo combinar 2 clusters en otro mayor,
por lo que hay que decidir:
– cómo se representan los clusters
– cómo elegimos los dos a combinar
– cuándo terminamos

Algoritmo general

MIENTRAS no es momento de terminar
– Elegir los 2 mejores clusters para combinar;
– Combinarlos en uno;
FIN

Este esquema deja librados a decisión el
concepto de mejor cluster y la condición
de terminación.

Centroide

(promedio de coordenadas x, promedio de coordenadas y)

Cálculo sencillo.
Hay variantes.

Ejemplo

Algoritmo específico

Input k
c = 0
MIENTRAS c < k

elegir los 2 mejores cuyos centroides estén a

distancia mínima;
combinarlos en uno;
c++;

FIN

Criterios de terminación (1)

A partir del número de clusters deseado.
Ejemplo: razas de perros.

Criterios de terminación (2)

Cuando el cluster que se produce sea
inadecuado por alguna razón: conociendo
de antemano “incompatibilidades”, o bien
si alguna distancia interna al centroide es
muy grande (es decir mayor que un valor
prefijado).

Criterios de terminación (3)

Continuar hasta que haya un cluster solo,
pero recordar toda la jerarquía que se
formó. Útil en biología (genomas y
evolución de las especies).

Orden de complejidad (ver opcionalmente)

• Con la representación habitual, es O(n3).

• Una mejor representación con colas de

prioridad permite O(n2 log n).

• También se podría implementar con

paralelismo.

Radio de un cluster

El radio de un cluster es la máxima distancia
de los puntos del cluster a su centroide.

radio(c) = máx dist( (x,y) , centroide(c) )

para (x,y)∈c

No confundir con la desviación estándar.

Diámetro de un cluster

El diámetro de un cluster es la máxima distancia

entre un par de puntos del cluster.

diam(c) = máx dist( (x,y), (x’,y’) )
para (x,y)∈c, (x’,y’)∈c

Siempre vale radio(c) ≤ diam(c) ≤ 2 radio(c).

Podríamos elegir, al combinar, tal que el cluster

resulte con diámetro mínimo.

Densidad de un cluster

• Hay distintas formas de definirla.
• Número de puntos por unidad de

área/volumen… según las dimensiones
del espacio.

• Usando la densidad podemos dar otro

criterio de parada.

• La densidad puede estimarse a partir del
número de puntos, el radio y la dimensión
del espacio.

Criterios de terminación (4)

Cuando la densidad del cluster resultante
sea demasiado baja.

Cuando se forma un cluster malo, en el
sentido de que su diámetro excede en
mucho al promedio de diámetros de los
clusters actuales.

Distancias no euclidianas

• El efecto es que no está claro el promedio entre

vectores.

• Ejemplo: en el tratamiento de texto. Dos

palabras pueden no tener una que resulte “en el
medio”.

• En estos casos, a veces, se puede reemplazar

centroid por clustroid.

• Se puede usar la similaridad de Jaccard, la
distancia coseno o la distancia de edición
(¡consultar!)

Clustering intuitivo para dim = 1

k = 4

Definir k

Buscar las k-1 diferencias mayores entre pares de puntos
consecutivos

Establecer los clusters de acuerdo con los grupos así separados

k-means

• Es un algoritmo de clustering mediante la

asignación por puntos.

• Utiliza la distancia euclidiana y un valor k

prefijado de antemano.

• Idea: ir agregando puntos decidiendo para
cada uno el mejor cluster de acuerdo a los
centroides actuales, los cuales irán
variando en forma acorde.

k-means

Inicialmente elegir k puntos que razonablemente

representen clusters diferentes;

Declarar estos puntos como los centroides de sus

clusters;

PARA cada punto p adicional

– Buscar el centroide más cercano a p;
– Agregar p al cluster de ese centroide;
– Ajustar el centroide de ese cluster una vez agregado

p;

FIN

Cómo inicializar los clusters en k-means (1)

Queremos que los puntos tengan buena posibilidad de
caer en clusters diferentes. Hay dos enfoques. El
primero es elegir k puntos que estén tan lejos como sea
posible uno de otro. Podría hacerse del siguiente modo:

Elegir el primer punto al azar;
MIENTRAS haya menos de k puntos

Agregar el punto cuya distancia mínima a los ya
seleccionados es lo mayor posible;

FIN

Es un máximo de mínimos.

Cómo inicializar los clusters en k-means (2)

Hacer primero un clustering con el método
jerárquico con el fin de obtener k clusters.
Luego, tomar un punto de cada cluster,
por ejemplo el más cercano a su centroide
(requiere elaboración).

Ejemplo empezando con 2 puntos

Ejemplo empezando con otros 2

Etapa opcional para k-means

No hemos reasignado los puntos iniciales
de los clusters.
Luego de terminar, una etapa posterior
opcional es reasignar todos los puntos
una vez más (podrían cambiar de cluster,
¡incluso los puntos iniciales!).

R

# Ejemplo de k-means

# datos de clientes, caracterizados por edad y monto gastado
df <- read.csv("clientes.csv", header = TRUE)

# Imprimimos datos
misGrupos <- kmeans(df[,-1], 2)
print(summary(misGrupos))

# Graficamos los puntos coloreados por grupo
plot(df[,-1], col = misGrupos$cluster)

# Graficamos los centroides
points(misGrupos$centers, col = 1:3, pch = 2, cex = 2)

print(misGrupos$tot.withinss)

k

• Elección del k adecuado (aunque esto suene a

política…)

• Depende mucho del concepto a aprender.
• El clustering final depende de k y de los puntos

inicialmente elegidos.

• Compromiso bias-variance:

– Un k pequeño es sensible al ruido, es decir a datos

que vengan con errores.

– Un k pequeño tiende a agrupar a muchos elementos

en un mismo (gran) cluster.

– El mejor k suele estar en el medio…

i

D
á
m
e
t
r
o
p
r
o
m
e
d
o

i

k

Valor adecuado de k

Número de clusters

Búsqueda del k

• Pueden tomar k = 1, 2, 4, 8, …

Búsqueda de k

• Rule of thumb: k =  √n .
• A veces se determina por necesidades de los
negocios. Por ejemplo, con recursos limitados,
se harán pocas campañas, publicidades, etc. (k
<<).

• No olvidar que si k tuviera que ser muy grande,
podría consumir mucho tiempo de cómputo,
dado que habrá iteraciones. Por eso el k se
suele reducir en algo.

• A mayor atención que le tengamos que dar a la

elección de k, menos “inteligente” es el
algoritmo.

k-Nearest Neighbors

Es un algoritmo de clasificación y regresión. Se
forma un número fijo de clusters, y asumiendo
estos  ya formados, se continúa clasificando
nuevos valores. Se pueden inicializar esos
clusters como antes…

El método esencialmente consiste en elegir,
para cada nuevo punto, el cluster determinado
por los k vecinos más cercanos, de acuerdo a la
mayoría de estos. (Si no hay mayoría, se define
de otra manera…)

Ejemplo

k=5

k=3

Clase A:

Clase B:

Ejemplo: tipos de alimentos

tomato

Valores de entrada

k = 4

Cualquier verdura

tomato

| 6

| 4

|

?

Clusters formados

k = 4

¿Tomate?

k = 4

Observaciones

• Aprendizaje basado en instancias.
• Es supervisado: se dan ejemplos de lo que hay que aprender.
• Es no paramétrico: no se hace ninguna suposición del dataset. (a

diferencia de regresión lineal, que veremos después).

• Es lazy learning: no se aprende mucho, no hay generalización.
• No hay abstracción.
• Es un algoritmo (relativamente) simple.
• El entrenamiento es muy “rápido”.
• Las predicciones, en cambio, son relativamente lentas.
• Un k pequeño es más sensible al ruido es decir a errores. Con k

pequeño, se tiende a la clase más cercana, ignorando otros clusters
“importantes”.

• Con k grande, se tiende a la clase mayoritaria ignorando muchas

cercanas.

Búsqueda de k

• Rule of thumb: k =  √n .
• En el ejemplo anterior, √15 = 3.81…  ≈ 4.
• Usualmente conviene tomar un k ≥ 3.
• No olvidar que si k fuera muy grande, podría

necesitarse mucho tiempo de cómputo.

• Otra opción es probar distintos k y elegir el que

dé mejor predicción, o mejor performance.
• Variación: weighted voting o votos con peso.

Normalización

•Normalización clásica

(x-min(x)) / (max(x)-min(x))

•Uso de z-scores:

Evaluación del modelo

• Uso de varios k

– Predicción acertada con otros valores

conocidos.

– Diámetro de clusters con poca varianza.

Fronteras de decisión

k grande

k pequeño

Diagramas de Voronoi

Algoritmo CURE

Definir clusters iniciales seleccionando algunos

puntos en cada uno

Correrlos una fracción fija hacia los centroides de

sus clusters respectivos

Repetir

Elegir 2 puntos que pertenezcan a distintos clusters y

estén lo suficientemente cerca

Combinar ambos clusters en uno solo

Hasta que se cumpla un criterio de parada

