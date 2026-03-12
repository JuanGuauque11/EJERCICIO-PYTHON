# Uso y funcionamiento del script

Este documento explica qué hace `ejemplo.py`, cómo ejecutarlo y qué librerías
requiere.

## Estructura general del script

El script es compacto (≈40 líneas) y sigue este flujo básico:

```mermaid
flowchart LR
   A[Inicio] --> B[Cargar Iris]
   B --> C[Dividir datos]
   C --> D[Entrenar KNN]
    D --> E[Evaluar precisión]
    E --> F[Solicitar datos usuario]
    F --> G[Predecir especie]
    G --> H[Fin]
```

## Librerías usadas

- `scikit-learn`: carga del dataset Iris, división de datos, modelo `KNeighborsClassifier` y métrica `accuracy_score`.

Instalación rápida:

```bash
pip install scikit-learn
```

## Ejecución

1. Abra una terminal (PowerShell, bash, etc.).
2. Sitúese en el directorio del proyecto (ajuste la ruta según corresponda):

   ```bash
   cd "d:\Universidad\Inteligencia artificial\EJERCICIO-PYTHON"
   ```

3. Ejecute el script:

   ```bash
   python ejemplo.py
   # o python3 ejemplo.py en Linux
   ```

4. Ingrese los valores que le pida (ejemplo de rango mostrado):

   - Largo del sépalo (4.3–7.9 cm)
   - Ancho del sépalo (2.0–4.4 cm)
   - Largo del pétalo (1.0–6.9 cm)
   - Ancho del pétalo (0.1–2.5 cm)

   El programa imprimirá la especie predicha.

## Código clave

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.3, random_state=42
)
modelo = KNeighborsClassifier(n_neighbors=3)
modelo.fit(X_train, y_train)
precision = accuracy_score(y_test, modelo.predict(X_test))
```

### Notas

- El código está diseñado para ser legible, no para producción.  
- Las entradas fuera de rango no generan validación; se espera que el usuario
   proporcione números plausibles.
