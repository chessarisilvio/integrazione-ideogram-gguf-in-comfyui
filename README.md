# Integrazione Ideogram GGUF in ComfyUI

Progetto per creare nodi personalizzati in ComfyUI che permettano l'utilizzo di modelli Ideogram in formato GGUF, ottimizzati per l'inferenza su schede grafiche con VRAM limitata (es. 8GB).

## Descrizione

Questo progetto mira a integrare i modelli Ideogram (testo-immagine) in formato GGUF all'interno di ComfyUI, fornendo nodi personalizzati per il caricamento e l'inferenza. L'obiettivo è permettere l'esecuzione efficiente su hardware con risorse VRAM limitate, come la NVIDIA RTX 3050 da 8GB.

## Architettura

- **IdeogramLoader**: nodo per caricare un modello Ideogram GGUF da percorso specificato o da variabile d'ambiente `IDEOGRAM_MODEL_PATH`.
- **IdeogramInference**: nodo per eseguire l'inferenza testo-immagine utilizzando il modello caricato, con parametri configurabili (prompt, dimensioni, steps, CFG, seed).
- Entrambi i nodi sono implementati come estensioni Python per ComfyUI e si integrano nello schema dei nodi personalizzati.
- Il progetto è strutturato per essere facilmente estendibile con ulteriori nodi di pre/post-processing.

## Installazione

1. Clonare il repository nella directory `custom_nodes` di ComfyUI:
   ```bash
   cd /path/to/comfyui/custom_nodes
   git clone https://github.com/tuo-utente/integrazione-ideogram-gguf-in-comfyui.git
   ```
2. Accedere alla directory del progetto e rendere eseguibile lo script di installazione:
   ```bash
   cd integrazione-ideogram-gguf-in-comfyui
   chmod +x install.sh
   ```
3. Eseguire lo script di installazione (installa le dipendenze Python richieste):
   ```bash
   ./install.sh
   ```
4. Riavviare ComfyUI per caricare i nuovi nodi.

## Uso

Dopo l'installazione, i nuovi nodi saranno disponibili nel menu di ComfyUI sotto la categoria "Ideogram GGUF".

### Passaggi per un test rapido

1. Avviare ComfyUI (assicurarsi di avere le dipendenze installate tramite `install.sh`):
   ```bash
   cd /path/to/comfyui
   python main.py --listen
   ```
2. Impostare la variabile d'ambiente per il percorso del modello GGUF:
   ```bash
   export IDEOGRAM_MODEL_PATH=/path/to/your/ideogram/model.gguf
   ```
   Sostituire `/path/to/your/ideogram/model.gguf` con il percorso effettivo del modello Ideogram in formato GGUF.
3. Nella interfaccia web di ComfyUI (di solito disponibile su http://127.0.0.1:8188):
   - Trascinare due nodi dalla categoria "Ideogram GGUF":
     - "IdeogramLoader"
     - "IdeogramInference"
   - Collegare l'output del modello del loader all'input del modello dell'inference
   - Configurare i parametri:
     - Nel IdeogramLoader:
       - `model_path`: lasciare vuoto per usare la variabile d'ambiente `IDEOGRAM_MODEL_PATH`, oppure impostare il percorso diretto
       - `n_ctx`: 512 (adattare in base alla lunghezza del prompt)
       - `n_batch`: 8
       - `seed`: 42 (o -1 per random)
     - Nel IdeogramInference:
       - `prompt`: "A beautiful landscape, sunset, mountains, 8k" (o il proprio prompt preferito)
       - `width`: 512
       - `height`: 512
       - `steps`: 20
       - `cfg`: 7.0
       - `seed`: -1 (per seed casuale)
4. Eseguire il workflow e osservare i risultati nella finestra di anteprima.

> **Nota importante**: Questo è uno stub dimostrativo. I nodi attualmente restituiscono un'immagine placeholder poiché il formato GGUF è principalmente progettato per modelli linguistici. Per una generazione effettiva di immagini da testo, sarebbe necessario un modello multimodale o un approccio diverso che supporti la generazione di immagini nel formato GGUF.

## Esempi

Lo script `test_demo.py` mostra un esempio di utilizzo programmatico dei nodi al di fuori dell'interfaccia ComfyUI, utile per verificare il caricamento e l'inferenza di base.

## Stato

✅ COMPLETATO — 2026-06-10
- Creazione struttura progetto
- Implementazione nodi GGUF stub (IdeogramLoader, IdeogramInference)
- Definizione dipendenze e script di installazione automatizzato
- Script di test e istruzioni per benchmark manuale
- Documentazione completa (README, PROGRESS, vault)

## Licenza

Questo progetto è rilasciato sotto licenza MIT - vedere il file LICENSE per i dettagli.

## Note sulla privacy

Questo repository non contiene informazioni sensibili. Tutte le configurazioni devono essere gestite tramite variabili d'ambiente o file .env (non incluso nel repository).