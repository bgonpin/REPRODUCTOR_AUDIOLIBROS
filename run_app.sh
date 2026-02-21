#!/bin/bash

# Cargar variables de entorno desde .env
if [ -f .env ]; then
    export $(grep -v '^#' .env | xargs)
fi

ENV_NAME=${CONDA_ENV_NAME:-"audiolibros_env"}

echo "--- Iniciando $APP_NAME ---"

# Verificar si conda está instalado
if ! command -v conda &> /dev/null; then
    echo "Error: Conda no está instalado o no está en el PATH."
    exit 1
fi

# Verificar si el entorno existe, si no, crearlo
if ! conda info --envs | grep -q "$ENV_NAME"; then
    echo "Creando el entorno conda: $ENV_NAME..."
    conda create -n "$ENV_NAME" python=3.11 -y
    echo "Instalando dependencias desde requirements.txt..."
    conda run -n "$ENV_NAME" pip install -r requirements.txt
else
    echo "El entorno $ENV_NAME ya existe."
    # Opcional: actualizar dependencias
    # conda run -n "$ENV_NAME" pip install -r requirements.txt
fi

echo "Ejecutando la aplicación..."
conda run -n "$ENV_NAME" python main.py
