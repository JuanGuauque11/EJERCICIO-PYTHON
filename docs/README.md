# Documentación mínima

Este proyecto consiste en un único archivo `ejemplo.py` que:

1. Carga el dataset Iris de `scikit-learn`.
2. Entrena un clasificador K-Nearest Neighbors.
3. Evalúa la precisión y muestra el resultado.
4. Solicita medidas de una flor y predice su especie.

El `README.md` de la raíz ya contiene todo lo necesario para ejecutar el
programa; esta página (en `docs/`) añade una breve descripción técnica
para quienes quieran entender rápidamente cómo está estructurado.

---

## Visión técnica rápida

- **Lenguaje**: Python 3.7+
- **Dependencia**: `scikit-learn` (modelo KNN)
- **Archivo principal**: `ejemplo.py` (≈40 líneas)

El script carga el dataset Iris, divide los datos (70/30), entrena un
clasificador K-Nearest Neighbors con `k=3`, evalúa su precisión y luego
permite introducir medidas de una flor para predecir su especie.

```python
iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target,
												 test_size=0.3, random_state=42)
modelo = KNeighborsClassifier(n_neighbors=3)
modelo.fit(X_train, y_train)
precision = accuracy_score(y_test, modelo.predict(X_test))
```

## Flujo de ejecución

```mermaid
flowchart LR
	A[Inicio] --> B[Cargar Iris]
	B --> C[Dividir datos]
	C --> D[Entrenar KNN]
	D --> E[Evaluar precisión]
	E --> F[Entrada del usuario]
	F --> G[Predecir especie]
	G --> H[Fin]
```

Con esto el lector tiene una visión técnica clara sin exceso de longitud.
## 📞 Información Adicional

- **Repositorio**: [GitHub](https://github.com/JuanGuauque11/EJERCICIO-PYTHON)
- **Rama de Documentación**: `feature/documentation`
- **Última Actualización**: 2026

---

**¿Listo para comenzar?** Dirigirse a [Instalación de Python](01_INSTALACION_PYTHON.md) para los primeros pasos.
