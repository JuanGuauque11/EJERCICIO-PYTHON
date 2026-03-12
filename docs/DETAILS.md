# Detalles técnicos

A continuación hay un resumen de los componentes internos y conceptos clave.

## Dataset Iris

- 150 muestras, 4 características (largo/ancho de sépalo y pétalo)
- 3 especies: setosa, versicolor, virginica
- Cargado con `sklearn.datasets.load_iris()`

## Algoritmo: K-Nearest Neighbors (KNN)

- Clasificación supervisada
- Vecino más cercano k=3
- Funciona calculando distancias Euclidianas entre puntos

## Proceso en el código

1. Carga del dataset
2. División de datos (70 %/30 %)
3. Creación de `KNeighborsClassifier(n_neighbors=3)`
4. Entrenamiento con `fit`
5. Predicción sobre el conjunto de prueba
6. Evaluación con `accuracy_score`

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

iris = load_iris()
X = iris.data
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)
modelo = KNeighborsClassifier(n_neighbors=3)
modelo.fit(X_train, y_train)
pred = modelo.predict(X_test)
print("Precisión:", accuracy_score(y_test, pred))
```

## Diagrama de flujo

```mermaid
flowchart TD
    A[Inicio] --> B[Cargar datos]
    B --> C[Dividir en entrenamiento/prueba]
    C --> D[Entrenar KNN]
    D --> E[Evaluar precisión]
    E --> F[Solicitar entrada]
    F --> G[Predecir especie]
    G --> H[Fin]
```

## Mejoras posibles

- Normalizar características (StandardScaler)  
- Ajustar el valor de k con validación cruzada  
- Añadir manejo de errores para entradas inválidas  
- Guardar el modelo con `pickle`  

> Estas ideas pueden servir para extender el ejercicio si decides
> agregar más páginas más adelante.
