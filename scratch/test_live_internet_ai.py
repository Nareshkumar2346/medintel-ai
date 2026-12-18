import urllib.request
import json
import time

base_backend = "http://localhost:8081"
base_fastapi = "http://localhost:8000"

def post_json(url, payload):
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            content = resp.read()
            dt = (time.time() - t0) * 1000
            return resp.status, dt, json.loads(content)
    except urllib.error.HTTPError as e:
        content = e.read()
        dt = (time.time() - t0) * 1000
        return e.code, dt, json.loads(content) if content else {}

print("=== 1. TESTING FASTAPI HEALTH & RETRIEVAL ENDPOINTS ===")
st, dt, res = post_json(f"{base_fastapi}/api/ai/evidence", {"query": "Can I take Aspirin with Warfarin?"})
print(f"FastAPI /evidence: HTTP {st}, statusState={res.get('status_state')}, items={len(res.get('evidence_items', []))}, latency={dt:.2f}ms")

print("\n=== 2. TESTING SPRING BOOT GROUNDED CHAT (:8081/api/ai/chat) ===")
st, dt, res = post_json(f"{base_backend}/api/ai/chat", {"message": "What are the boxed warnings and precautions for Warfarin?"})
print(f"Spring Boot Chat: HTTP {st}, statusState={res.get('status')}, latency={dt:.2f}ms")
print(f"Answer snippet: {res.get('message', '')[:180]}...")
print(f"Findings count: {len(res.get('findings', []))}, Warnings count: {len(res.get('warnings', []))}, Sources count: {len(res.get('sources', []))}")
if res.get('sources'):
    print(f"Sample source: {res['sources'][0].get('source')} | URL: {res['sources'][0].get('url')} | Date: {res['sources'][0].get('update_date')}")

print("\n=== 3. TESTING LIVE INTERACTION CHECKER (:8081/api/interactions/check) ===")
# A. Forward Pair: Aspirin + Warfarin
st, dt, res = post_json(f"{base_backend}/api/interactions/check", {"drugA": "Aspirin", "drugB": "Warfarin"})
data = res.get("data") or {}
print(f"Aspirin + Warfarin (Forward): HTTP {st}, statusState={data.get('statusState')}, severity={data.get('sourceSupportedSeverity')}, onlineSources={len(data.get('onlineSources') or [])}, latency={dt:.2f}ms")

# B. Reverse Pair: Warfarin + Aspirin
st, dt, res = post_json(f"{base_backend}/api/interactions/check", {"drugA": "Warfarin", "drugB": "Aspirin"})
data = res.get("data") or {}
print(f"Warfarin + Aspirin (Reverse): HTTP {st}, statusState={data.get('statusState')}, severity={data.get('sourceSupportedSeverity')}, onlineSources={len(data.get('onlineSources') or [])}, latency={dt:.2f}ms")

# C. High-risk pair: Naproxen + Cyclosporine
st, dt, res = post_json(f"{base_backend}/api/interactions/check", {"drugA": "Naproxen", "drugB": "Cyclosporine"})
data = res.get("data") or {}
print(f"Naproxen + Cyclosporine: HTTP {st}, statusState={data.get('statusState')}, severity={data.get('sourceSupportedSeverity')}, onlineSources={len(data.get('onlineSources') or [])}, latency={dt:.2f}ms")

# D. Clinically independent pair: Amoxicillin + Acetaminophen
st, dt, res = post_json(f"{base_backend}/api/interactions/check", {"drugA": "Amoxicillin", "drugB": "Acetaminophen"})
data = res.get("data") or {}
print(f"Amoxicillin + Acetaminophen: HTTP {st}, statusState={data.get('statusState')}, limitations={(data.get('limitations') or '')[:80]}..., latency={dt:.2f}ms")

# E. Unrecognized medication
st, dt, res = post_json(f"{base_backend}/api/interactions/check", {"drugA": "FakeChemXYZ123", "drugB": "Warfarin"})
data = res.get("data") or {}
print(f"FakeChemXYZ123 + Warfarin: HTTP {st}, statusState={data.get('statusState')}, missing={data.get('missingDrugName')}, latency={dt:.2f}ms")

# F. Stereochemical Pair: Warfarin + (R)-warfarin
st, dt, res = post_json(f"{base_backend}/api/interactions/check", {"drugA": "Warfarin", "drugB": "(R)-warfarin"})
data = res.get("data") or {}
print(f"Warfarin + (R)-warfarin: HTTP {st}, statusState={data.get('statusState')}, warningNote={(data.get('warningNote') or '')[:60]}..., latency={dt:.2f}ms")
