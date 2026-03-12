# Instalación de Python

Siga estos pasos para instalar Python y dejar el entorno listo para ejecutar el
script.

## Windows

1. Abra el navegador en https://www.python.org/downloads/windows/
2. Descargue el instalador de la versión recomendada (3.11+).
3. Ejecute el instalador:
   - Marque **Add Python to PATH**.
   - Haga clic en *Install Now*.


- Verifique que aparezca la casilla **Add Python to PATH** antes de continuar.
4. Verifique la instalación en PowerShell:

```powershell
python --version
pip --version
```

Si recibe un error de permiso, ejecute la terminal como administrador.

## Linux (Ubuntu/Debian)

```bash
sudo apt update
sudo apt install python3 python3-pip
python3 --version
pip3 --version
```

> En otras distribuciones, use el gestor correspondiente (`dnf`, `pacman`,
> etc.).

## Entorno virtual (opcional)

```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# Linux
python3 -m venv venv
source venv/bin/activate
```

Instale las dependencias dentro del entorno:

```bash
pip install scikit-learn
```

Con esto Python está listo para el proyecto.
