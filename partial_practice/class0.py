PROGRAMACION 3 


CLASE 1

#ejercicio: 
#definir x = una lista cualquiera de números, otra w = una lista cualquiera de números,


#1) verificar que la suma de los elementos de w es 1 y que todos están entre 0 y 1 inclusive
#2) calcular el promedio ponderado de x con las ponderaciones de w

#nota: en breve escribiremos funciones que hagan esto y más


#el factorial de n es 1*2*3*...*n, si n >0; si n == 0, se define como 1

def fact(n):
 p=1
 for i in range(1,n+1):
   p*=i
 return p


print(fact(10))

#print(f(4,5,6))


def fact2(n):
 p=1
 i=1
 while i<=n:
   p*=i
   i+=1
 return p

print(fact2(10))

#3) Lo mismo que el ej. 2 pero que sea una función la que calcule dicho promedio ponderado


#4) Def. una función que, dada una lista de valores numéricos, calcule su mediana 