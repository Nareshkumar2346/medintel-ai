import os
import sys
import logging
from pathlib import Path
from huggingface_hub import hf_hub_download

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger("download_model")

REPO_ID = "Qwen/Qwen2.5-3B-Instruct-GGUF"
FILENAME = "qwen2.5-3b-instruct-q4_k_m.gguf"
EXPECTED_BYTES = 2104932768  # ~1.96 GB

# Base directory for ai-service
BASE_DIR = Path(__file__).resolve().parent.parent
LOCAL_MODEL_DIR = BASE_DIR / "models" / "local"
TARGET_MODEL_PATH = LOCAL_MODEL_DIR / "model.gguf"


def download_local_model():
    """Downloads Qwen2.5-3B-Instruct-Q4_K_M GGUF model to ai-service/models/local/model.gguf."""
    logger.info("=" * 60)
    logger.info("MEDINTEL AI — LOCAL MODEL DOWNLOADER")
    logger.info("=" * 60)
    logger.info(f"Target Repository: {REPO_ID}")
    logger.info(f"Quantized File:    {FILENAME}")
    logger.info(f"Expected Size:     {EXPECTED_BYTES / (1024**3):.2f} GB ({EXPECTED_BYTES:,} bytes)")
    logger.info(f"Destination Path:  {TARGET_MODEL_PATH}")

    LOCAL_MODEL_DIR.mkdir(parents=True, exist_ok=True)

    if TARGET_MODEL_PATH.exists():
        actual_size = TARGET_MODEL_PATH.stat().st_size
        logger.info(f"Existing model file detected. Size: {actual_size / (1024**3):.2f} GB ({actual_size:,} bytes)")
        if abs(actual_size - EXPECTED_BYTES) < 1024 * 1024:  # Within 1MB
            logger.info("Existing model file size matches expected GGUF specification. Download skipped.")
            return TARGET_MODEL_PATH
        else:
            logger.warning("Existing model file size mismatch. Re-downloading...")

    try:
        logger.info("Downloading GGUF model weights from Hugging Face...")
        downloaded_path = hf_hub_download(
            repo_id=REPO_ID,
            filename=FILENAME,
            local_dir=str(LOCAL_MODEL_DIR),
            local_dir_use_symlinks=False,
        )

        # Rename to standardized model.gguf
        downloaded_file = Path(downloaded_path)
        if downloaded_file != TARGET_MODEL_PATH:
            if TARGET_MODEL_PATH.exists():
                TARGET_MODEL_PATH.unlink()
            downloaded_file.rename(TARGET_MODEL_PATH)

        final_size = TARGET_MODEL_PATH.stat().st_size
        logger.info("=" * 60)
        logger.info("MODEL DOWNLOAD COMPLETE")
        logger.info(f"Saved Path: {TARGET_MODEL_PATH}")
        logger.info(f"Final Size: {final_size / (1024**3):.2f} GB ({final_size:,} bytes)")
        logger.info("=" * 60)
        return TARGET_MODEL_PATH

    except Exception as e:
        logger.error(f"Failed to download local model: {e}")
        sys.exit(1)


if __name__ == "__main__":
    download_local_model()
