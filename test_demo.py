#!/usr/bin/env python3
"""
Test demo for Ideogram GGUF ComfyUI nodes.
This script demonstrates how to use the nodes by showing their configuration.
It does not require a GPU or actual model files to run.
"""

import os
import sys

def main():
    print("=== Ideogram GGUF ComfyUI Nodes - Test Demo ===\n")

    # Try to import the nodes
    try:
        # Add the current directory to the path so we can import the nodes
        sys.path.append(os.path.join(os.path.dirname(__file__), 'nodes'))
        from ideogram_loader import IdeogramLoader
        from ideogram_inference import IdeogramInference
        print("✓ Nodi importati con successo\n")
    except ImportError as e:
        print(f"✗ Errore nell'importare i nodi: {e}")
        print("  Assicurati di essere nella directory del progetto e che la cartella 'nodes' esista.\n")
        return

    # Create instances of the nodes
    loader = IdeogramLoader()
    inference = IdeogramInference()

    # Show loader configuration
    print("--- Configurazione IdeogramLoader ---")
    loader_input_types = loader.INPUT_TYPES()
    for key, value in loader_input_types.get('required', {}).items():
        if isinstance(value, tuple) and len(value) > 0 and isinstance(value[0], str):
            # For STRING types, show the default/placeholder
            print(f"  {key}: {value[0]} (default/placeholder)")
        else:
            # For INT types, show the default and range
            print(f"  {key}: {value}")
    for key, value in loader_input_types.get('optional', {}).items():
        print(f"  {key} (opzionale): {value}")
    print()

    # Show inference configuration
    print("--- Configurazione IdeogramInference ---")
    inference_input_types = inference.INPUT_TYPES()
    for key, value in inference_input_types.get('required', {}).items():
        if isinstance(value, tuple) and len(value) > 0 and isinstance(value[0], str):
            print(f"  {key}: {value[0]} (default/placeholder)")
        else:
            print(f"  {key}: {value}")
    print()

    # Example usage (without actually loading a model)
    print("--- Esempio di utilizzo (senza caricamento modello reale) ---")
    print("# In ComfyUI, collegheresti i nodi così:")
    print("1. IdeogramLoader -> IdeogramInference")
    print("2. Parametri di esempio:")
    print("   model_path: os.environ.get('IDEOGRAM_MODEL_PATH', 'models/ideogram.gguf')")
    print("   n_ctx: 512")
    print("   n_batch: 8")
    print("   seed: 42")
    print("   prompt: 'A beautiful landscape, sunset, mountains, 8k'")
    print("   width: 512")
    print("   height: 512")
    print("   steps: 20")
    print("   cfg: 7.0")
    print("   seed: -1 (random)")
    print()

    # Check for model path in environment (optional)
    model_path_env = os.environ.get('IDEOGRAM_MODEL_PATH')
    if model_path_env:
        print(f"✓ Variabile d'ambiente IDEOGRAM_MODEL_PATH trovata: {model_path_env}")
        print("  Per eseguire un test reale, decommenta la sezione di caricamento modello qui sotto.")
    else:
        print("⚠ Variabile d'ambiente IDEOGRAM_MODEL_PATH non impostata.")
        print("  Per testare con un modello reale, imposta:")
        print("    export IDEOGRAM_MODEL_PATH=/path/to/your/ideogram/model.gguf")
        print("  oppure modifica lo script per utilizzare un percorso relativo.")

    print("\n--- Nota importante ---")
    print("Questo è uno stub: i nodi non eseguono effettivamente la generazione di immagini")
    print("perché il formato GGUF è principalmente per modelli linguistici. Per un'implementazione")
    print("reale, sarebbe necessario un modello multimodale o un approccio diverso.")
    print("\nTest demo completato.")

if __name__ == "__main__":
    main()