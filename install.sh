#!/bin/bash
# install.sh - Installa le dipendenze e collega i nodi a ComfyUI

set -e  # Esci immediatamente se un comando fallisce

echo "=== Avvio installazione integrazione Ideogram GGUF in ComfyUI ==="

# Percorso dello script (directory del progetto)
PROJECT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
echo "Directory progetto: $PROJECT_DIR"

# Crea virtual environment se non esiste
VENV_DIR="$PROJECT_DIR/venv"
if [ ! -d "$VENV_DIR" ]; then
    echo "Creazione virtual environment in $VENV_DIR"
    python3 -m venv "$VENV_DIR"
else
    echo "Virtual environment già esistente in $VENV_DIR"
fi

# Attiva virtual environment
source "$VENV_DIR/bin/activate"

# Aggiorna pip
echo "Aggiornamento pip..."
pip install --upgrade pip

# Installa le dipendenze
echo "Installazione dipendenze da requirements.txt..."
pip install -r "$PROJECT_DIR/requirements.txt"

# Determina il percorso di ComfyUI
# Prima prova a leggere dalla variabile d'ambiente COMFYUI_PATH
if [ -n "$COMFYUI_PATH" ]; then
    COMFYUI_DIR="$COMFYUI_PATH"
    echo "Utilizzo COMFYUI_PATH dalla variabile d'ambiente: $COMFYUI_DIR"
else
    # Default: cerca una directory chiamata 'comfyui' nello stesso livello del progetto
    COMFYUI_DIR="$PROJECT_DIR/../comfyui"
    if [ ! -d "$COMFYUI_DIR" ]; then
        echo "Attenzione: directory ComfyUI non trovata in $COMFYUI_DIR"
        echo "Imposta la variabile d'ambiente COMFYUI_PATH con il percorso corretto di ComfyUI"
        echo "Esempio: export COMFYUI_PATH=/percorso/verso/comfyui"
        echo "Continuando comunque, ma il collegamento dei nodi potrebbe fallire."
    else
        echo "Utilizzo directory ComfyUI predefinita: $COMFYUI_DIR"
    fi
fi

# Assicurati che la directory custom_nodes esista
CUSTOM_NODES_DIR="$COMFYUI_DIR/custom_nodes"
if [ ! -d "$CUSTOM_NODES_DIR" ]; then
    echo "Creazione directory custom_nodes in $CUSTOM_NODES_DIR"
    mkdir -p "$CUSTOM_NODES_DIR"
fi

# Nome del collegamento per i nodi Ideogram GGUF
NODE_LINK_NAME="ideogram_gguf"
NODE_LINK_PATH="$CUSTOM_NODES_DIR/$NODE_LINK_NAME"

# Rimuovi eventuale collegamento esistente
if [ -L "$NODE_LINK_PATH" ] || [ -e "$NODE_LINK_PATH" ]; then
    echo "Rimozione collegamento esistente: $NODE_LINK_PATH"
    rm -rf "$NODE_LINK_PATH"
fi

# Crea collegamento simbolico alla directory nodes del progetto
echo "Creazione collegamento simbolico:"
echo "  Da: $PROJECT_DIR/nodes"
echo "  A:  $NODE_LINK_PATH"
ln -sf "$PROJECT_DIR/nodes" "$NODE_LINK_PATH"

echo "=== Installazione completata ==="
echo "Per utilizzare ComfyUI con i nuovi nodi:"
echo "1. Attiva il virtual environment: source $VENV_DIR/bin/activate"
echo "2. Avvia ComfyUI dalla sua directory (es. cd $COMFYUI_DIR && python main.py)"
echo "3. I nodi Ideogram GGUF saranno disponibili nella categoria '$NODE_LINK_NAME'"
echo ""
echo "Nota: Se hai modificato il percorso di ComfyUI, riesegui questo script dopo aver impostato COMFYUI_PATH."
deactivate