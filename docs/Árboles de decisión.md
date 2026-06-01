ÁÁrboles de decisi

rboles de decisióónn

Algoritmos C4.5 y C5.0
Algoritmos C4.5 y C5.0

ÁÁrboles de decisi

rboles de decisióónn

(cid:1)(cid:1) QuQuéé es un
es un áárbol.
rbol.
(cid:1)(cid:1) QuQuéé es y para qu
es y para quéé se usa un

rbol de
se usa un áárbol de

decisióón.n.
decisi
(cid:1)(cid:1) Ventajas de los
Ventajas de los áárboles
(cid:1)(cid:1) CuCuáál es su rol en ML.
l es su rol en ML.

rboles……

Adivina adivinador
Adivina adivinador

(cid:1)(cid:1) Piense un n
Piense un núúmero del 1 al 100.
mero del 1 al 100.
(cid:1)(cid:1) Hago preguntas de s
o no.
Hago preguntas de síí o no.
(cid:1)(cid:1) ¿¿CuCuáántas necesito hacer para
ntas necesito hacer para

adivinarlo””??
““adivinarlo

(cid:1)(cid:1) El uso de
rboles binarios da la mejor
El uso de áárboles binarios da la mejor
eficiencia.
eficiencia.

Clasificacióónn
Clasificaci

(cid:1)(cid:1) Asumimos que las observaciones son
Asumimos que las observaciones son
sticas (atributos,
tems que tienen caracteríísticas (atributos,
íítems que tienen caracter
, campos) que toman valores.
features, campos) que toman valores.
features

(cid:1)(cid:1) Algoritmos:
Algoritmos:
(cid:1)(cid:1) ZeroR
ZeroR, 1R, 1R
(cid:1)(cid:1) IDT, C4.5, C5.0
IDT, C4.5, C5.0
(cid:1)(cid:1) IREP, RIPPER
IREP, RIPPER

ZeroR
ZeroR

(cid:1)(cid:1) Predice siempre la clase mayoritaria.
Predice siempre la clase mayoritaria.
(cid:1)(cid:1) Es el colmo de la
minimalidad..
Es el colmo de la minimalidad
(cid:1)(cid:1) No es realmente
til, pero ilustra bien un
No es realmente úútil, pero ilustra bien un
punto de partida para lo que sigue.
punto de partida para lo que sigue.

1R1R

Considerar un conjunto de observaciones
Considerar un conjunto de observaciones
en las que se tiene la clase.
en las que se tiene la clase.
Para cada caracteríísticastica
Para cada caracter
(cid:1)(cid:1) Dividir los

Dividir los íítems en grupos que tengan el
tems en grupos que tengan el
mismo valor en esta caracteríísticastica
mismo valor en esta caracter
(cid:1)(cid:1) Tomar la clase mayoritaria
Tomar la clase mayoritaria
(cid:1)(cid:1) Calcular la tasa de error seg
n la clase real
Calcular la tasa de error segúún la clase real
stica que minimiza la
Elegir la caracteríística que minimiza la
Elegir la caracter
tasa de error
tasa de error

Ejemplo
Ejemplo

(cid:1)(cid:1) Animales, con las caracter
Animales, con las caracteríísticas:
sticas:
(cid:1)(cid:1) va por:
aire, tierra o agua
va por: aire, tierra o agua
(cid:1)(cid:1) tiene pelo:
tiene pelo: ssíí, no, no
(cid:1)(cid:1) es es mammamííferofero (clase a determinar):

(clase a determinar): ssíí, no, no

Ejemplo

Reglas encontradas
Reglas encontradas

(cid:1)(cid:1) Si el animal va por aire, no es mam
(cid:1)(cid:1) Si el animal va por tierra, es mam
(cid:1)(cid:1) Si el animal va por agua, no es mam

fero.
Si el animal va por aire, no es mamíífero.
fero.
Si el animal va por tierra, es mamíífero.
fero.
Si el animal va por agua, no es mamíífero.

simas fallas.
Naturalmente, esto suele tener muchíísimas fallas.
Naturalmente, esto suele tener much
Consecuencias en la vida real: hay personas que
Consecuencias en la vida real: hay personas que
toman todo a la ligera y creen que todo tiene un
toman todo a la ligera y creen que todo tiene un
extremadamente simple (un solo atributo
porquéé extremadamente simple (un solo atributo
porqu
y pocos valores).
y pocos valores).

Ventajas y desventajas
Ventajas y desventajas

(cid:1)(cid:1) Demasiado f

cil de implementar (incluso para
Demasiado fáácil de implementar (incluso para
determinar mentalmente).
determinar mentalmente).
(cid:1)(cid:1) Demasiado simplista.
Demasiado simplista.
(cid:1)(cid:1) Hay muchos casos o situaciones en los que no
Hay muchos casos o situaciones en los que no
es conveniente:
es conveniente:
(cid:1)(cid:1) Medicina
Medicina
(cid:1)(cid:1) Acelerar el auto por una sola raz
Acelerar el auto por una sola razóónn
(cid:1)(cid:1) Aceptar un empleo por una sola raz
dinero?)
Aceptar un empleo por una sola razóón (n (¿¿dinero?)
(cid:1)(cid:1) ……

C4.5 y C5.0
C4.5 y C5.0

(cid:1)(cid:1) Objetivo: armar un

rbol de decisióón n

Objetivo: armar un áárbol de decisi
adecuado.
adecuado.
(cid:1)(cid:1) En cada nodo interno (desde la ra
En cada nodo interno (desde la raííz) habr
stica.
una pregunta sobre una caracteríística.
una pregunta sobre una caracter
(cid:1)(cid:1) Cada respuesta llevar
a un subáárbol distinto.
Cada respuesta llevaráá a un sub
rbol distinto.
(cid:1)(cid:1) Finalmente, en cada hoja, habr
una decisióón n
Finalmente, en cada hoja, habráá una decisi
sobre la clase.
sobre la clase.

z) habráá

Nodos
Nodos

(cid:1)(cid:1) Idea: armar un

rbol binario para el que cada
Idea: armar un áárbol binario para el que cada
nodo representa una pregunta, y las ramas
nodo representa una pregunta, y las ramas
quedan encabezadas por las 2 posibles
quedan encabezadas por las 2 posibles
respuestas.
respuestas.
(cid:1)(cid:1) Dividir (o clasificar) por un atributo
Dividir (o clasificar) por un atributo aa binario
binario
elegir aa para la clasificaci
n de
para la clasificacióón de
significaráá elegir
significar
acuerdo a sus 2 valores (es decir, respuestas) y
acuerdo a sus 2 valores (es decir, respuestas) y
las 2 ramas.
determinar asíí las 2 ramas.
determinar as
Se continúúa haciendo esto en cada rama, hasta
a haciendo esto en cada rama, hasta
llegar a las hojas.
llegar a las hojas.
(cid:1)(cid:1) Para cada nodo de clasificaci
n, elegiremos el
Para cada nodo de clasificacióón, elegiremos el
xima
l se gane mááxima
atributo tal que al dividir por éél se gane m
atributo tal que al dividir por
informacióón. Esta se mide usando la
informaci

n. Esta se mide usando la entrop

(cid:1)(cid:1) Se contin

entropííaa..

Entropía
Entropía

•• Tomemos un atributo

, que tenga c valores
Tomemos un atributo aa, que tenga c valores
posibles. Supongamos que dividimos nuestros
posibles. Supongamos que dividimos nuestros
ítems en una partición de c clases
ítems en una partición de c clases

SS = = SS11

∪∪ SS22

∪∪ … … ∪∪ SScc

es un
, donde cada SSii es un
de acuerdo al atributo aa, donde cada
de acuerdo al atributo
conjunto de ítems para los cuales el atributo aa
conjunto de ítems para los cuales el atributo
tiene un determinado valor.
tiene un determinado valor.

= la proporción del tamaño de cada Si
•• Sea Sea ppii = la proporción del tamaño de cada Si

|S|..
sobre el total, es decir, ppii = = |S|Sii|| / / |S|
sobre el total, es decir,
que  ΣΣ ppii = 1.= 1.
Observar que  0 ≤≤ ppii

•• Observar que  0

≤≤ 1  y1  y  que

Entropía

H(S) =

Da una medida del “desorden” o caos en las
proporciones. Alta entropía es poco orden (proporciones
iguales o parecidas) y baja entropía es mucho orden
(proporciones distintas).

Ejemplo: para c = 2, p1 = 0.6, p2 = 0.4,

> -0.6 * log2(0.6) - 0.4 * log2(0.4)

[1] 0.9709506

Gráfico para c = 2

Ganancia de información
Si elegimos dividir por el atributo a, ¿cuánto ganamos en
información en relación a antes de la división por a?

El siguiente criterio usa la entropía y la entropía condicional:

Se determina entonces cuál atributo a da el máximo
valor para IG(T,a). Ese es el a que se usa para dividir.

dito bancario
Ejemplo: créédito bancario
Ejemplo: cr

(cid:1)(cid:1) Se empez

n para
a usar ML como aplicacióón para

Se empezóó a usar ML como aplicaci
s de la crisis
esto especialmente despuéés de la crisis
esto especialmente despu
financiera de 2007/2008, para automatizar los
financiera de 2007/2008, para automatizar los
ditos.
pedidos de crééditos.
pedidos de cr
(cid:1)(cid:1) El modelo de
ya que
n sirvióó ya que
rboles de decisióón sirvi
El modelo de áárboles de decisi
stico usando
puede formular un modelo estadíístico usando
puede formular un modelo estad
rminos entendibles por un grupo amplio.
ttéérminos entendibles por un grupo amplio.
Esta automatizacióón ayuda a minimizar errores
n ayuda a minimizar errores
que de otro modo provocaríían an ““ppéérdidas
que de otro modo provocar
institucióón.n.
instituci

(cid:1)(cid:1) Esta automatizaci

para la
rdidas”” para la

Recolección de datos

> credit <- read.csv("credit.csv")

> str(credit)

'data.frame':1000 obs. of 17 variables:
$ checking_balance : Factor w/ 4 levels "< 0 DM","> 200
DM",..
$ months_loan_duration: int 6 48 12 ...
$ credit_history : Factor w/ 5 levels "critical","good",..
$ purpose : Factor w/ 6 levels "business","car",..
$ amount : int 1169 5951 2096 ...

Tabla

> table(credit$checking_balance)

< 0 DM
274

> 200 DM
63

1 - 200 DM
269

unknown
394

> table(credit$savings_balance)

< 100 DM  > 1000 DM  100 - 500 DM  500 - 1000 DM  unknown
603

183

103

63

48

> table(credit$default)

no
700

yes
300

Conjunto de entrenamiento

> set.seed(123)
> train_sample <- sample(1000, 900)

> str(train_sample)

int [1:900] 288 788 409 881 937 46 525 887 548 453 ...

Entrenamiento

> credit_train <- credit[train_sample, ]
> credit_test <- credit[-train_sample, ]

> prop.table(table(credit_train$default))

no
0.7033333  0.2966667

yes

> prop.table(table(credit_test$default))
yes
0.33

no
0.67

Invocación

> credit_model <- C5.0(credit_train[-17], credit_train$default)

> credit_model

Call:
C5.0.default(x = credit_train[-17], y = credit_train$default)
Classification Tree
Number of samples: 900

Number of predictors: 16
Tree size: 57
Non-standard options: attempt to group attributes

Árbol obtenido

Para ver las decisiones en el árbol:

> summary(credit_model)

Esto devuelve lo siguiente (que muestra

sólo algunas ramas):

rbol obtenido
ÁÁrbol obtenido

Lo anterior muestra algunas de las primeras
•• Lo anterior muestra algunas de las primeras
ramas, y puede leerse como sigue:
ramas, y puede leerse como sigue:

1. Si el balance de cuentas es desconocido o >
1. Si el balance de cuentas es desconocido o >
200 DM, clasificarlo como ““default no factible
200 DM, clasificarlo como

default no factible””..

2. En caso contrario, si el balance de cuentas <
2. En caso contrario, si el balance de cuentas <
0 DM o entre 1 y 200 DM, y credit history es
0 DM o entre 1 y 200 DM, y credit history es
default
perfecta or muy buena, clasificarlo como ““default
perfecta or muy buena, clasificarlo como
factible””..
factible

n del modelo
Evaluacióón del modelo
Evaluaci

•• Los n

ntesis indican el núúmero mero
meros entre parééntesis indican el n
Los núúmeros entre par
de ejemplos que satisficieron el criterio para esa
de ejemplos que satisficieron el criterio para esa
decisióón, y el n
decisi
incorrectamente por esta decisióón.n.
incorrectamente por esta decisi

mero de clasificados
n, y el núúmero de clasificados

Por ej., 412/50 indica que de los 412 ejemplos
•• Por ej., 412/50 indica que de los 412 ejemplos
en los que se tomóó la decisi
en los que se tom
default pero fueron clasificados incorrectamente
default pero fueron clasificados incorrectamente
como default no factible.
como default no factible.

n, 50 hicieron
la decisióón, 50 hicieron

Ventajas y desventajas
Ventajas y desventajas

para todo propóósitosito””..

, en forma trivial).
priroi, en forma trivial).

(cid:1)(cid:1) Se trata de un clasificador
Se trata de un clasificador ““para todo prop
(cid:1)(cid:1) Maneja valores num
Maneja valores numééricos o nominales.
ricos o nominales.
(cid:1)(cid:1) Se adapta al uso de valores desconocidos (a
Se adapta al uso de valores desconocidos (a priroi
(cid:1)(cid:1) Puede servir para
grandes o chicos.
datasets grandes o chicos.
Puede servir para datasets
(cid:1)(cid:1) El resultado puede interpretarse con facilidad sin uso de backgr
El resultado puede interpretarse con facilidad sin uso de background
ound
todos involucrados.
tico ni acostumbramiento a los méétodos involucrados.
matemmatemáático ni acostumbramiento a los m
(cid:1)(cid:1) Se consigue un
rbol, lo que permitiráá una clasificaci
Se consigue un áárbol, lo que permitir
de la prediccióón.n.
de la predicci
se usen.
Permite descubrir o comprobar la relevancia en los atributos que se usen.
Si un atributo tomase muchos valores, la ““binarizaci
puede determinar
binarizacióónn”” puede determinar
áárboles lineales, esto es, poco eficientes para la etapa de predi
Puede presentar dificultad cuando las divisiones máás adecuadas no sean
s adecuadas no sean
con cortes paralelos a los ejes de coordenadas (es decir, cuando se se
con cortes paralelos a los ejes de coordenadas (es decir, cuando
ngulos).
requieran rectas divisorias que tengan otros áángulos).
requieran rectas divisorias que tengan otros
Pequeñños cambios en los datos pueden producir grandes cambios en la
os cambios en los datos pueden producir grandes cambios en la
decisiones que arroja.
decisiones que arroja.

(cid:1)(cid:1) Permite descubrir o comprobar la relevancia en los atributos que
(cid:1)(cid:1) Si un atributo tomase muchos valores, la

(cid:1)(cid:1) Puede presentar dificultad cuando las divisiones m

rboles lineales, esto es, poco eficientes para la etapa de predicciccióón.n.

n eficiente a la hora
una clasificacióón eficiente a la hora

(cid:1)(cid:1) Peque

(cid:1)(cid:1) Los Los áárboles grandes pueden ser dif

ciles de interpretar y pueden presentar
rboles grandes pueden ser difííciles de interpretar y pueden presentar

intuitivas.
decisiones antianti intuitivas.
decisiones

IREP
IREP

Reduced Error

(cid:1)(cid:1) Incremental
(cid:1)(cid:1) Es una combinaci

Incremental Reduced
Es una combinacióón den de
(cid:1)(cid:1) prepre poda: eliminar algunos
(cid:1)(cid:1) post poda: eliminar algunas ramas del

Prunning
Error Prunning

tems de la entrada
poda: eliminar algunos íítems de la entrada

rbol obtenido
post poda: eliminar algunas ramas del áárbol obtenido

(cid:1)(cid:1) El El áárbol resultante podr

s eficiente, pero
rbol resultante podráá ser mser máás eficiente, pero

las reglas resultantes podráán resultar m
las reglas resultantes podr
complejas.
complejas.

n resultar máás s

RIPPER
RIPPER

(cid:1)(cid:1) Repeated Incremental Pruning to Produce Error
Repeated Incremental Pruning to Produce Error
Reduction
Reduction
(cid:1)(cid:1) Es una mejora sobre IREP
Es una mejora sobre IREP
(cid:1)(cid:1) Idea:
Idea:
repetir
repetir

agranda
agranda
poda
poda

hasta que se cumpla cierta condicióónn
hasta que se cumpla cierta condici
optimiza
optimiza

