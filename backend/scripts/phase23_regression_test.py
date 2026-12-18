import requests
import json

BASE_URL = "http://localhost:8081/api/interactions/check"

test_cases = [
    # 9 Mandatory Test Cases
    ("1. Paracetamol + Ibuprofen", "Paracetamol", "Ibuprofen", "INTERACTION_VERIFIED"),
    ("2. Glyburide + Topamax", "Glyburide", "Topamax", "INTERACTION_VERIFIED"),
    ("3. Topamax + Glyburide (Symmetric)", "Topamax", "Glyburide", "INTERACTION_VERIFIED"),
    ("4. Adalat CC + Acarbose", "Adalat CC", "Acarbose", "INTERACTION_VERIFIED"),
    ("5. Paracetamol + ABILIFY", "Paracetamol", "ABILIFY", "NO_VERIFIED_INTERACTION"),
    ("6. Metformin + Lisinopril", "Metformin", "Lisinopril", "NO_VERIFIED_INTERACTION"),
    ("7. (R)-warfarin + (S)-Warfarin", "(R)-warfarin", "(S)-Warfarin", "STEREOCHEMICAL_RELATIONSHIP"),
    ("8. NonExistentMedX99 + Paracetamol", "NonExistentMedX99", "Paracetamol", "DRUG_NOT_FOUND"),
    ("9. FakeDrugAlpha + FakeDrugBeta", "FakeDrugAlpha", "FakeDrugBeta", "DRUG_NOT_FOUND"),

    # Reverse-Ordering Verification Suite
    ("REV 1: Ibuprofen + Paracetamol", "Ibuprofen", "Paracetamol", "INTERACTION_VERIFIED"),
    ("REV 2: Topamax + Glyburide", "Topamax", "Glyburide", "INTERACTION_VERIFIED"),
    ("REV 3: Acarbose + Adalat CC", "Acarbose", "Adalat CC", "INTERACTION_VERIFIED"),
    ("REV 4: Azithromycin + Adalat CC", "Azithromycin", "Adalat CC", "INTERACTION_VERIFIED"),
    ("REV 5: Carbamazepine + Adalat CC", "Carbamazepine", "Adalat CC", "INTERACTION_VERIFIED"),
]

passed_count = 0
total_count = len(test_cases)

print("=" * 70)
print("MEDINTEL AI — PHASE 23 INTERACTION CHECKER REGRESSION SUITE")
print("=" * 70)

for title, d1, d2, expected_state in test_cases:
    print(f"\n--- Running {title} ---")
    try:
        resp = requests.get(f"{BASE_URL}?drug1={d1}&drug2={d2}", timeout=30)
        status_code = resp.status_code
        res_json = resp.json()
        data = res_json.get("data") or {}

        returned_state = data.get("statusState")
        message = data.get("message")
        interaction = data.get("interaction")

        print(f"Status Code:    {status_code}")
        print(f"Returned State: {returned_state}")
        print(f"Message:        {message}")
        if interaction:
            print(f"Interaction ID: {interaction.get('id')}")
            print(f"Severity:       {interaction.get('severity')}")
            print(f"Mechanism:      {interaction.get('interaction')}")

        if returned_state == expected_state:
            print(">>> TEST PASSED! <<<")
            passed_count += 1
        else:
            print(f">>> TEST FAILED! Expected {expected_state} but got {returned_state} <<<")
    except Exception as e:
        print(f">>> TEST ERROR: {e} <<<")

print("\n" + "=" * 70)
print(f"PHASE 23 REGRESSION SUMMARY: {passed_count}/{total_count} PASSED")
print("=" * 70)
