import numpy as np
import random
import math


def h(p1,p2):
  if p1==0 or p2==0:
    return 0
  return -p1*math.log2(p1)-p2*math.log2(p2)


#humedad:
print(h(3/5,2/5) - 2/5 * h(1,0) - 3/5 * h(1/3,2/3))

#temperatura:
print(h(3/5,2/5) - 2/5 * h(1/2,1/2) - 2/5 * h(1,0) - 1/5 * h(1,0))

#exit()

# 	  tiempo 		humedad temperatura
#0 	soleado 	baja 	  templado
#1 	soleado 	baja 	  caluroso
#2 	soleado 	alta 	  caluroso
#3 	lluvioso 	alta 	  templado
#4 	lluvioso 	alta 	  frio



from sklearn import tree
X = [[0, 0], [1, 1], [2,2], [3,3]]
Y = [0,1,2,3]
clf = tree.DecisionTreeClassifier()
clf = clf.fit(X, Y)
print(clf.predict([[4, 4]]))






import matplotlib.pyplot as plt


from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score


iris = load_iris()
X = iris.data  
y = iris.target


#print(X)
#print(Y)
#exit()

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state = 9)
    
    
    
tree_clf = DecisionTreeClassifier(random_state=1)



tree_clf.fit(X_train, y_train)


y_pred = tree_clf.predict(X_test)
print("y_pred = ",y_pred)
accuracy = accuracy_score(y_test, y_pred)
print(f'Accuracy: {accuracy}')


plt.figure(figsize=(18, 15))
tree.plot_tree(tree_clf, filled=True, feature_names=iris.feature_names,
          class_names=iris.target_names)

plt.show()