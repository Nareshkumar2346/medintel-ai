import os
import sys
import requests
import json
import time

BASE_URL = "http://127.0.0.1:8081"
AI_URL = "http://127.0.0.1:8000"

results = []

def record(test_name, success, detail=""):
    status = "PASS" if success else "FAIL"
    results.append({"test": test_name, "status": status, "detail": detail})
    print(f"[{status}] {test_name}: {detail}")

print("==================================================")
print("MEDINTEL AI — FULL SYSTEM VERIFICATION SUITE")
print("==================================================")

# 1. Health Checks
try:
    r = requests.get(f"{BASE_URL}/api/health", timeout=5)
    record("Backend Health", r.status_code == 200, f"HTTP {r.status_code} - {r.text[:60]}")
except Exception as e:
    record("Backend Health", False, str(e))

try:
    r = requests.get(f"{AI_URL}/health", timeout=5)
    record("FastAPI AI Health", r.status_code == 200, f"HTTP {r.status_code} - {r.text[:60]}")
except Exception as e:
    record("FastAPI AI Health", False, str(e))

# 2. Security Test: Privilege Escalation on Registration (ISSUE-SEC-01)
reg_email = f"audit_user_{int(time.time())}@medintel.test"
reg_payload = {
    "fullName": "Audit Tester",
    "email": reg_email,
    "password": "Password123!",
    "role": "ADMIN"  # Attempt to escalate to ADMIN
}
try:
    r = requests.post(f"{BASE_URL}/api/auth/register", json=reg_payload, timeout=5)
    data = r.json()
    created_role = data.get("data", {}).get("role")
    success = r.status_code == 200 and created_role == "USER"
    record("ISSUE-SEC-01 Privilege Escalation Prevention", success, f"Role requested: ADMIN -> Assigned: {created_role}")
except Exception as e:
    record("ISSUE-SEC-01 Privilege Escalation Prevention", False, str(e))

# Login as regular user
user_token = None
try:
    r = requests.post(f"{BASE_URL}/api/auth/login", json={"email": reg_email, "password": "Password123!"}, timeout=5)
    user_token = r.json().get("data", {}).get("token")
    record("Regular User Login", r.status_code == 200 and user_token is not None, "Obtained JWT")
except Exception as e:
    record("Regular User Login", False, str(e))

user_headers = {"Authorization": f"Bearer {user_token}"} if user_token else {}

# Login as ADMIN
admin_token = None
try:
    admin_email = os.getenv("MEDINTEL_ADMIN_EMAIL", "")
    admin_password = os.getenv("MEDINTEL_ADMIN_PASSWORD", "")
    if not admin_email or not admin_password:
        raise RuntimeError("MEDINTEL_ADMIN_EMAIL and MEDINTEL_ADMIN_PASSWORD env vars not set")
    r = requests.post(f"{BASE_URL}/api/auth/login", json={"email": admin_email, "password": admin_password}, timeout=5)
    admin_token = r.json().get("data", {}).get("token")
    record("Admin User Login", r.status_code == 200 and admin_token is not None, "Obtained Admin JWT")
except Exception as e:
    record("Admin User Login", False, str(e))

admin_headers = {"Authorization": f"Bearer {admin_token}"} if admin_token else {}

# 3. Security Test: Unauthenticated User Information Disclosure (ISSUE-SEC-02)
try:
    r = requests.get(f"{BASE_URL}/api/auth/users", timeout=5)
    record("ISSUE-SEC-02 Auth Users Leak Prevention", r.status_code == 404, f"HTTP {r.status_code} - {r.text[:60]}")
except Exception as e:
    record("ISSUE-SEC-02 Auth Users Leak Prevention", False, str(e))

try:
    r = requests.get(f"{BASE_URL}/api/auth/users/1", timeout=5)
    record("ISSUE-SEC-02 Auth User By ID Leak Prevention", r.status_code == 404, f"HTTP {r.status_code} - {r.text[:60]}")
except Exception as e:
    record("ISSUE-SEC-02 Auth User By ID Leak Prevention", False, str(e))

# 4. Security Test: Admin Backdoor Removed (ISSUE-SEC-04)
try:
    r = requests.post(f"{BASE_URL}/api/users/reset-gojo", timeout=5)
    record("ISSUE-SEC-04 Admin Backdoor Removal", r.status_code in [403, 404], f"HTTP {r.status_code}")
except Exception as e:
    record("ISSUE-SEC-04 Admin Backdoor Removal", False, str(e))

# 5. Security Test: Unauthenticated Mutation on Medical Catalog (ISSUE-SEC-03)
fake_drug = {"name": "MaliciousDrug", "genericName": "Hack", "description": "Exploit"}
try:
    r = requests.post(f"{BASE_URL}/api/drugs", json=fake_drug, timeout=5)
    record("ISSUE-SEC-03 Unauth Drug POST Blocked", r.status_code == 403, f"HTTP {r.status_code}")
except Exception as e:
    record("ISSUE-SEC-03 Unauth Drug POST Blocked", False, str(e))

try:
    r = requests.delete(f"{BASE_URL}/api/drugs/1", timeout=5)
    record("ISSUE-SEC-03 Unauth Drug DELETE Blocked", r.status_code == 403, f"HTTP {r.status_code}")
except Exception as e:
    record("ISSUE-SEC-03 Unauth Drug DELETE Blocked", False, str(e))

# Regular user forbidden from mutating catalog
try:
    r = requests.post(f"{BASE_URL}/api/drugs", json=fake_drug, headers=user_headers, timeout=5)
    record("ISSUE-SEC-03 Regular User Drug POST Blocked", r.status_code == 403, f"HTTP {r.status_code}")
except Exception as e:
    record("ISSUE-SEC-03 Regular User Drug POST Blocked", False, str(e))

# 6. Security Test: IDOR Protection on User Cabinet (ISSUE-SEC-05)
try:
    r = requests.get(f"{BASE_URL}/api/user-medications?email=target_other_user@medintel.test", headers=user_headers, timeout=5)
    record("ISSUE-SEC-05 Cabinet IDOR GET Blocked", r.status_code == 403, f"HTTP {r.status_code} - {r.text[:60]}")
except Exception as e:
    record("ISSUE-SEC-05 Cabinet IDOR GET Blocked", False, str(e))

try:
    malicious_med = {"userEmail": "target_other_user@medintel.test", "drugName": "Poison"}
    r = requests.post(f"{BASE_URL}/api/user-medications", json=malicious_med, headers=user_headers, timeout=5)
    record("ISSUE-SEC-05 Cabinet IDOR POST Blocked", r.status_code == 403, f"HTTP {r.status_code} - {r.text[:60]}")
except Exception as e:
    record("ISSUE-SEC-05 Cabinet IDOR POST Blocked", False, str(e))

# Own cabinet access works
try:
    r = requests.get(f"{BASE_URL}/api/user-medications?email={reg_email}", headers=user_headers, timeout=5)
    record("Own Cabinet GET Allowed", r.status_code == 200, f"HTTP {r.status_code}")
except Exception as e:
    record("Own Cabinet GET Allowed", False, str(e))

# 7. InteractionRequest DTO Fix (ISSUE-BE-01)
try:
    # Use drugA and drugB
    r1 = requests.post(f"{BASE_URL}/api/interactions/check", json={"drugA": "Warfarin", "drugB": "Aspirin"}, timeout=15)
    d1 = r1.json()
    status1 = d1.get("data", {}).get("statusState")
    # Use drug1 and drug2
    r2 = requests.post(f"{BASE_URL}/api/interactions/check", json={"drug1": "Warfarin", "drug2": "Aspirin"}, timeout=15)
    d2 = r2.json()
    status2 = d2.get("data", {}).get("statusState")

    dto_pass = (status1 == "INTERACTION_VERIFIED" and status2 == "INTERACTION_VERIFIED")
    record("ISSUE-BE-01 InteractionRequest DTO Symmetry", dto_pass, f"drugA/drugB: {status1}, drug1/drug2: {status2}")
except Exception as e:
    record("ISSUE-BE-01 InteractionRequest DTO Symmetry", False, str(e))

# 8. Database Baseline & Drug Catalog
try:
    r = requests.get(f"{BASE_URL}/api/drugs/names", timeout=10)
    drugs = r.json().get("data", [])
    count = len(drugs)
    record("Drug Catalog Baseline", count >= 3340, f"Fetched {count} master drugs")
except Exception as e:
    record("Drug Catalog Baseline", False, str(e))

# 9. Admin Stats Endpoint (Verify System Integration)
try:
    r = requests.get(f"{BASE_URL}/api/admin/stats", headers=admin_headers, timeout=5)
    stats = r.json().get("data", {})
    t_drugs = stats.get("totalDrugs")
    t_interactions = stats.get("totalInteractions")
    t_users = stats.get("totalUsers")
    db_status = stats.get("databaseStatus")
    ai_status = stats.get("aiServiceStatus")
    record("Admin Stats Integration", r.status_code == 200, f"Drugs: {t_drugs}, Interactions: {t_interactions}, Users: {t_users}, DB: {db_status}, AI: {ai_status}")
except Exception as e:
    record("Admin Stats Integration", False, str(e))

# 10. AI Service Evidence Retrieval & Grounded Question
try:
    evidence_payload = {"query": "Warfarin bleeding risk", "explicit_drugs": ["Warfarin"]}
    r_ev = requests.post(f"{AI_URL}/evidence", json=evidence_payload, timeout=15)
    ev_res = r_ev.json()
    items = ev_res.get("evidence_items", [])
    consulted = ev_res.get("sources_consulted", [])
    record("Live Internet Evidence Retrieval", r_ev.status_code == 200 and len(items) > 0, f"HTTP {r_ev.status_code}, Items: {len(items)}, Consulted: {len(consulted)}")
except Exception as e:
    record("Live Internet Evidence Retrieval", False, str(e))

try:
    chat_payload = {
        "message": "What is the primary boxed warning for Warfarin?",
        "explicit_drugs": ["Warfarin"]
    }
    r = requests.post(f"{AI_URL}/chat", json=chat_payload, timeout=90)
    ai_res = r.json()
    ans = ai_res.get("answer", "")
    sources = ai_res.get("sources", [])
    findings = ai_res.get("findings", [])
    record("Live Internet AI Grounding (LLM)", r.status_code == 200 and len(ans) > 20, f"Answer len: {len(ans)}, Sources: {len(sources)}, Findings: {len(findings)}")
except Exception as e:
    record("Live Internet AI Grounding (LLM)", False, str(e))

print("==================================================")
pass_count = sum(1 for r in results if r["status"] == "PASS")
fail_count = sum(1 for r in results if r["status"] == "FAIL")
print(f"VERIFICATION SUMMARY: {pass_count}/{len(results)} PASSED ({pass_count/len(results)*100:.1f}%)")
if fail_count > 0:
    print(f"FAILED TESTS: {fail_count}")
    sys.exit(1)
else:
    print("ALL TESTS PASSED PERFECTLY!")
    sys.exit(0)
