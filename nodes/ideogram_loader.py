# Ideogram GGUF Model Loader Node for ComfyUI
# This node loads an Ideogram model in GGUF format for CPU-based inference.
# It avoids GPU usage by setting n_gpu_layers=0.

import os
import logging
from typing import Any, Dict, Tuple, Optional

# Try to import llama_cpp, but provide a clear error if not installed.
try:
    from llama_cpp import Llama
    LLAMA_CPP_AVAILABLE = True
except ImportError:
    LLAMA_CPP_AVAILABLE = False
    Llama = None  # type: ignore

logger = logging.getLogger(__name__)

class IdeogramLoader:
    """
    A ComfyUI node for loading Ideogram GGUF models.
    The model is loaded entirely in RAM (CPU) for compatibility with low-VRAM GPUs.
    """

    def __init__(self):
        self.model: Optional[Llama] = None
        self.model_path: str = ""

    @classmethod
    def INPUT_TYPES(cls) -> Dict[str, Any]:
        """
        Define the input types for the node.
        """
        return {
            "required": {
                "model_path": ("STRING", {
                    "default": "",
                    "placeholder": "path/to/model.gguf",
                    "tooltip": "Path to the Ideogram GGUF model file. Can be absolute or relative to the ComfyUI custom_nodes directory."
                }),
                "n_ctx": ("INT", {
                    "default": 512,
                    "min": 64,
                    "max": 4096,
                    "step": 64,
                    "tooltip": "Context size for the model. Adjust based on your prompt length and model capabilities."
                }),
                "n_batch": ("INT", {
                    "default": 8,
                    "min": 1,
                    "max": 512,
                    "step": 1,
                    "tooltip": "Batch size for prompt processing. Higher values may use more RAM but can be faster."
                }),
            },
            "optional": {
                "seed": ("INT", {
                    "default": -1,
                    "min": -1,
                    "max": 0xFFFFFFFF,
                    "tooltip": "Random seed for generation. Set to -1 for random seed."
                }),
            }
        }

    RETURN_TYPES = ("IDEOGRAM_MODEL",)
    RETURN_NAMES = ("model",)
    FUNCTION = "load_model"
    CATEGORY = "Ideogram GGUF"

    def load_model(self, model_path: str, n_ctx: int, n_batch: int, seed: int = -1) -> Tuple[Any]:
        """
        Load the Ideogram GGUF model from the specified path.

        Args:
            model_path: Path to the GGUF model file.
            n_ctx: Context size for the model.
            n_batch: Batch size for processing.
            seed: Random seed (-1 for random).

        Returns:
            A tuple containing the loaded model object.

        Raises:
            FileNotFoundError: If the model file does not exist.
            RuntimeError: If llama_cpp is not installed or model loading fails.
        """
        if not LLAMA_CPP_AVAILABLE:
            raise RuntimeError(
                "llama_cpp is not installed. Please install it via: "
                "pip install --user --break-system-packages llama-cpp-python"
            )

        # Expand environment variables and resolve relative paths
        model_path = os.path.expandvars(model_path.strip())
        if not model_path:
            raise ValueError("Model path cannot be empty.")

        # Check if file exists
        if not os.path.isfile(model_path):
            raise FileNotFoundError(f"Model file not found: {model_path}")

        logger.info(f"Loading Ideogram GGUF model from: {model_path}")
        logger.info(f"Context size: {n_ctx}, Batch size: {n_batch}, Seed: {seed}")

        # Load the model with CPU-only settings (n_gpu_layers=0)
        try:
            self.model = Llama(
                model_path=model_path,
                n_ctx=n_ctx,
                n_batch=n_batch,
                n_gpu_layers=0,  # Force CPU usage
                seed=seed if seed != -1 else None,
                verbose=False,  # Set to True for debugging
            )
            self.model_path = model_path
            logger.info("Model loaded successfully.")
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            raise RuntimeError(f"Model loading failed: {e}") from e

        return (self.model,)

    @classmethod
    def IS_CHANGED(cls, model_path: str, n_ctx: int, n_batch: int, seed: int) -> str:
        """
        ComfyUI uses this to determine if the node needs to be re-executed.
        We return a hash of the inputs to detect changes.
        """
        # Hash the inputs to detect changes
        m = hashlib.sha256()
        m.update(model_path.encode('utf-8'))
        m.update(str(n_ctx).encode('utf-8'))
        m.update(str(n_batch).encode('utf-8'))
        m.update(str(seed).encode('utf-8'))
        return m.hexdigest()


# Note: The actual model inference would be implemented in a separate node.
# This loader node only handles model loading and returns the model object
# for use by the inference node.