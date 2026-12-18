import time
import threading
from typing import Optional, Any, Dict
from collections import OrderedDict


class EvidenceCache:
    """Thread-safe LRU cache with Time-To-Live (TTL) expiration."""

    def __init__(self, max_size: int = 500, ttl_seconds: int = 900):
        self.max_size = max_size
        self.ttl_seconds = ttl_seconds
        self._cache: OrderedDict[str, Dict[str, Any]] = OrderedDict()
        self._lock = threading.Lock()

    def get(self, key: str) -> Optional[Any]:
        normalized_key = key.strip().lower()
        with self._lock:
            if normalized_key not in self._cache:
                return None

            entry = self._cache[normalized_key]
            now = time.time()
            if now - entry["timestamp"] > self.ttl_seconds:
                # Expired
                del self._cache[normalized_key]
                return None

            # Move to end (LRU)
            self._cache.move_to_end(normalized_key)
            return entry["data"]

    def set(self, key: str, data: Any):
        normalized_key = key.strip().lower()
        with self._lock:
            if normalized_key in self._cache:
                self._cache.move_to_end(normalized_key)
            elif len(self._cache) >= self.max_size:
                # Evict oldest
                self._cache.popitem(last=False)

            self._cache[normalized_key] = {
                "timestamp": time.time(),
                "data": data
            }

    def clear(self):
        with self._lock:
            self._cache.clear()

    def size(self) -> int:
        with self._lock:
            return len(self._cache)


# Global singleton instance
global_evidence_cache = EvidenceCache(max_size=500, ttl_seconds=900)
