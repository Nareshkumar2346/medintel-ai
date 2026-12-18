import time
import requests
import json
import psycopg2

BASE_URL = "http://127.0.0.1:8000"

def run_e2e_benchmarks():
    print("=" * 60)
    print("MEDINTEL AI — EMPIRICAL BENCHMARK & E2E TESTING")
    print("=" * 60)

    # 1. Health & Status Check
    t0 = time.perf_counter()
    r_health = requests.get(f"{BASE_URL}/health").json()
    t_health = time.perf_counter() - t0
    print(f"1. GET /health Status: {r_health.get('status')} ({t_health*1000:.2f} ms)")
    print(f"   Provider: {r_health.get('provider')}, Model: {r_health.get('model')}")

    r_status = requests.get(f"{BASE_URL}/api/ai/status").json()
    print(f"2. GET /api/ai/status: {r_status.get('status')} (Configured: {r_status.get('is_configured')})")

    # 2. Test Real DDI Query from Database (Glyburide + Topamax)
    print("\n3. Testing DDI Query with Real Dataset Pair (Glyburide + Topamax)...")
    payload_ddi = {
        "message": "Can Glyburide interact with Topamax?",
        "conversation_id": "benchmark_session_1"
    }

    t_ddi_start = time.perf_counter()
    r_ddi = requests.post(f"{BASE_URL}/api/ai/chat", json=payload_ddi).json()
    t_ddi_end = time.perf_counter() - t_ddi_start

    print(f"   Success: {r_ddi.get('success')}")
    print(f"   Total Response Latency: {t_ddi_end:.4f} seconds")
    print(f"   AI Message Response:\n   {r_ddi.get('message')}")
    print(f"   Sources: {r_ddi.get('sources')}")

    # 3. Fetch Empirical Metrics from Provider Status
    r_status_after = requests.get(f"{BASE_URL}/api/ai/status").json()
    metrics = r_status_after.get("metrics", {})

    print("\n" + "=" * 60)
    print("EMPIRICAL BENCHMARK PERFORMANCE RESULTS")
    print("=" * 60)
    print(f"Model Name:              {metrics.get('model_name')}")
    print(f"Model Loading Duration:  {metrics.get('model_load_time_sec')} seconds")
    print(f"Last Inference Latency: {metrics.get('last_inference_latency_sec')} seconds")
    print(f"Generated Tokens:        {metrics.get('last_tokens_generated')}")
    print(f"Tokens Per Second:       {metrics.get('last_tokens_per_sec')} tokens/sec")
    print(f"RAM Footprint (Peak):    {metrics.get('ram_usage_mb')} MB")
    print(f"CPU Utilization (Peak):  {metrics.get('cpu_utilization_pct')}%")
    print("=" * 60)

    # 4. Test Missing Interaction Pair Behavior
    print("\n4. Testing Missing Interaction Behavior (Non-existent Drug Pair)...")
    payload_missing = {
        "message": "Can XYZFakeDrug99 interact with ABCFakeDrug88?",
        "conversation_id": "benchmark_session_2"
    }
    r_missing = requests.post(f"{BASE_URL}/api/ai/chat", json=payload_missing).json()
    print(f"   Message Response:\n   {r_missing.get('message')}")

    # 5. Test Session Reset
    r_reset = requests.post(f"{BASE_URL}/api/ai/chat/reset", json={"conversation_id": "benchmark_session_1"}).json()
    print(f"\n5. POST /api/ai/chat/reset: {r_reset.get('message')}")

if __name__ == "__main__":
    run_e2e_benchmarks()
