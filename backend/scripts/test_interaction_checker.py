import time
import requests
import json

BASE_URL = "http://localhost:8081/api/interactions/check"

def run_tests():
    print("=" * 60)
    print("MEDINTEL AI — INTERACTION CHECKER VERIFICATION SUITE")
    print("=" * 60)

    test_cases = [
        ("TEST 1: Stereochemical Pair", "(R)-warfarin", "(S)-Warfarin", "STEREOCHEMICAL_RELATIONSHIP"),
        ("TEST 2: Verified DDI Pair", "Glyburide", "Topamax", "INTERACTION_VERIFIED"),
        ("TEST 3: Bidirectional DDI Pair", "Topamax", "Glyburide", "INTERACTION_VERIFIED"),
        ("TEST 4: Unmatched Valid Pair", "Paracetamol", "Abilify", "NO_VERIFIED_INTERACTION"),
        ("TEST 5: Single Unknown Drug", "Unknown drug", "Paracetamol", "DRUG_NOT_FOUND"),
        ("TEST 6: Dual Unknown Drugs", "Unknown drug 1", "Unknown drug 2", "DRUG_NOT_FOUND"),
    ]

    passed_count = 0
    total_count = len(test_cases)

    # Wait for Spring Boot to be ready
    for _ in range(10):
        try:
            r = requests.get(f"{BASE_URL}?drug1=Paracetamol&drug2=Abilify", timeout=2)
            if r.status_code == 200:
                break
        except Exception:
            time.sleep(2)

    for test_label, d1, d2, expected_state in test_cases:
        print(f"\n--- Running {test_label} ('{d1}' + '{d2}') ---")
        try:
            resp = requests.post(BASE_URL, json={"drug1": d1, "drug2": d2}, timeout=15)
            data = resp.json().get("data", {})

            actual_state = data.get("statusState")
            message = data.get("message")
            warning_note = data.get("warningNote")

            print(f"Status Code:    {resp.status_code}")
            print(f"Status State:   {actual_state}")
            print(f"Message:        {message}")
            print(f"Warning Note:   {warning_note}")

            if actual_state == expected_state:
                print(">>> TEST PASSED! <<<")
                passed_count += 1
            else:
                print(f">>> TEST FAILED! Expected '{expected_state}', got '{actual_state}' <<<")

        except Exception as e:
            print(f">>> TEST FAILED WITH EXCEPTION: {e} <<<")

    print("\n" + "=" * 60)
    print(f"TEST SUITE SUMMARY: {passed_count}/{total_count} PASSED")
    print("=" * 60)

if __name__ == "__main__":
    run_tests()
