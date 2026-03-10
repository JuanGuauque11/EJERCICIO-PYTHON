# =====================================
# IA INTERACTIVA - CLASIFICACIÓN IRIS
# =====================================

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# 1. Cargar dataset
iris = load_iris()
X = iris.data
y = iris.target

# 2. Dividir datos
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# 3. Crear modelo
modelo = KNeighborsClassifier(n_neighbors=3)

# 4. Entrenar
modelo.fit(X_train, y_train)

# 5. Evaluar precisión
predicciones = modelo.predict(X_test)
precision = accuracy_score(y_test, predicciones)

print("Precisión del modelo:", precision)
print("\n--- Ingrese las medidas de la flor ---")

# 6. Pedir datos al usuario
sepal_length = float(input("Largo del sépalo (cm): "))
sepal_width = float(input("Ancho del sépalo (cm): "))
petal_length = float(input("Largo del pétalo (cm): "))
petal_width = float(input("Ancho del pétalo (cm): "))

# 7. Crear nueva muestra
nueva_flor = [[sepal_length, sepal_width, petal_length, petal_width]]

# 8. Predecir
resultado = modelo.predict(nueva_flor)
nombre_flor = iris.target_names[resultado[0]]

print("\nLa flor predicha es:", nombre_flor)