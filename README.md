# Audiolibros Pro

Un reproductor de audiolibros moderno y elegante construido con Python y PySide6. Diseñado específicamente para recordar exactamente dónde dejaste cada audiolibro.

![Vista previa](https://via.placeholder.com/800x450?text=Audiolibros+Pro+Preview)

## ✨ Características

- **Persistencia Inteligente**: Recuerda la posición de reproducción automáticamente al cerrar o cambiar de archivo.
- **Interfaz Moderna**: Diseño oscuro basado en la estética Zinc/Slate con bordes redondeados y micro-animaciones.
- **Historial Reciente**: Acceso rápido a los últimos 10 audiolibros abiertos.
- **Control Total**: Reproducir, pausar, detener, búsqueda por barra de progreso y control de volumen integrado.
- **Automatización**: Script de inicio que configura el entorno conda automáticamente.

## 🚀 Instalación y Uso

### Alternativa A: Usando el script automatizado (Recomendado)

Simplemente ejecuta el script en Bash que cargará las variables de entorno, creará el entorno conda si no existe e iniciará la aplicación:

```bash
chmod +x run_app.sh
./run_app.sh
```

### Alternativa B: Manual

1. Crea un entorno conda:
   ```bash
   conda create -n audiolibros_env python=3.11 -y
   ```
2. Instala las dependencias:
   ```bash
   conda run -n audiolibros_env pip install -r requirements.txt
   ```
3. Ejecuta la aplicación:
   ```bash
   conda run -n audiolibros_env python main.py
   ```

## 🛠️ Tecnologías

- **Python 3.11**
- **PySide6** (Qt for Python)
- **QtMultimedia** (con soporte FFmpeg)
- **python-dotenv**

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Consulta el archivo [LICENSE](LICENSE) para más detalles.
