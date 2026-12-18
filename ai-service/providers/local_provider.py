import time
import os
import psutil
import logging
import threading
from typing import Dict, Any
from pathlib import Path
from providers.base_provider import BaseProvider
from core.settings import (
    LOCAL_MODEL_PATH,
    LOCAL_MODEL_CONTEXT_SIZE,
    LOCAL_MODEL_THREADS,
    LOCAL_MODEL_MAX_TOKENS,
)

logger = logging.getLogger("local_provider")


class LocalAIProvider(BaseProvider):

    def __init__(self):
        self.model_path = LOCAL_MODEL_PATH
        self.context_size = LOCAL_MODEL_CONTEXT_SIZE
        self.threads = LOCAL_MODEL_THREADS
        self.max_tokens = LOCAL_MODEL_MAX_TOKENS
        self.llm = None
        self._lock = threading.Lock()
        self._load_error = None

        # Empirical Performance Benchmark Storage
        self.metrics: Dict[str, Any] = {
            "model_name": "Qwen2.5-3B-Instruct-Q4_K_M.gguf",
            "model_load_time_sec": None,
            "last_inference_latency_sec": None,
            "total_tokens_generated": 0,
            "last_tokens_per_sec": None,
            "ram_usage_mb": None,
            "cpu_utilization_pct": None,
        }

    @property
    def is_configured(self) -> bool:
        return self.model_path.exists() and self.model_path.is_file()

    @property
    def status(self) -> str:
        if not self.is_configured:
            return "MODEL_NOT_FOUND"
        if self._load_error:
            return "MODEL_LOAD_ERROR"
        return "READY"

    def _init_model(self):
        """Thread-safe lazy initialization of the local GGUF model via llama-cpp-python."""
        if self.llm is not None or self._load_error is not None:
            return

        with self._lock:
            if self.llm is not None:
                return

            if not self.is_configured:
                error_msg = f"Local GGUF model file not found at: {self.model_path}"
                logger.error(error_msg)
                self._load_error = error_msg
                return

            try:
                logger.info("=" * 60)
                logger.info("LOADING LOCAL CPU GGUF MODEL")
                logger.info(f"Path:    {self.model_path}")
                logger.info(f"Context: {self.context_size}")
                logger.info(f"Threads: {self.threads}")
                logger.info("=" * 60)

                t0 = time.perf_counter()
                from llama_cpp import Llama

                self.llm = Llama(
                    model_path=str(self.model_path),
                    n_ctx=self.context_size,
                    n_threads=self.threads,
                    n_gpu_layers=0,  # CPU-only inference
                    verbose=False,
                )
                t1 = time.perf_counter()
                load_duration = t1 - t0

                self.metrics["model_load_time_sec"] = round(load_duration, 4)
                logger.info(f"Local CPU GGUF Model loaded successfully in {load_duration:.4f} seconds.")

            except Exception as e:
                error_msg = f"Failed to initialize local GGUF model: {str(e)}"
                logger.error(error_msg, exc_info=True)
                self._load_error = error_msg
                self.llm = None

    def generate(self, prompt: str) -> str:
        if not self.is_configured:
            raise Exception(f"Local GGUF model not found at {self.model_path}. Please run download script.")

        if self.llm is None:
            self._init_model()

        if self.llm is None or self._load_error:
            raise Exception(f"Local AI Service Error: {self._load_error or 'Model failed to load.'}")

        # Measure empirical RAM and CPU pre-inference
        process = psutil.Process(os.getpid())
        ram_mb_before = process.memory_info().rss / (1024 * 1024)

        t_start = time.perf_counter()

        with self._lock:
            try:
                response = self.llm(
                    prompt,
                    max_tokens=self.max_tokens,
                    temperature=0.2,
                    top_p=0.9,
                    stop=["<|im_end|>", "User:", "\n\nUser:"],
                )
            except Exception as e:
                logger.error(f"Error during local CPU inference: {e}")
                raise Exception(f"Local AI Model inference error: {str(e)}")

        t_end = time.perf_counter()
        inference_duration = t_end - t_start

        text_output = ""
        tokens_count = 0
        if response and "choices" in response and len(response["choices"]) > 0:
            text_output = response["choices"][0].get("text", "").strip()
        if response and "usage" in response:
            tokens_count = response["usage"].get("completion_tokens", 0)

        tokens_per_sec = round(tokens_count / inference_duration, 2) if inference_duration > 0 and tokens_count > 0 else 0.0
        ram_mb_after = process.memory_info().rss / (1024 * 1024)
        cpu_pct = psutil.cpu_percent(interval=None)

        # Record Empirical Benchmark Data
        self.metrics["last_inference_latency_sec"] = round(inference_duration, 4)
        self.metrics["total_tokens_generated"] += tokens_count
        self.metrics["last_tokens_generated"] = tokens_count
        self.metrics["last_tokens_per_sec"] = tokens_per_sec
        self.metrics["ram_usage_mb"] = round(ram_mb_after, 2)
        self.metrics["cpu_utilization_pct"] = cpu_pct

        logger.info(
            f"Local CPU Inference Complete: Latency={inference_duration:.2f}s, Tokens={tokens_count}, "
            f"Speed={tokens_per_sec} t/s, RAM={ram_mb_after:.1f}MB, CPU={cpu_pct}%"
        )

        return text_output or "Local MedIntel AI returned an empty response."

    def get_metrics(self) -> Dict[str, Any]:
        return self.metrics
