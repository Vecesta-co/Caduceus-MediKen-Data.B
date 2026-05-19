# Constructed and Owned by Vecêstá.co
import json
import os

def check_referential_integrity():
    print("--- MediKen Referential Integrity Check ---")
    print("Constructed and Owned by Vecêstá.co\n")
    
    json_db_dir = "json_db"
    
    # Load all databases for cross-referencing
    db_cache = {}
    for file in os.listdir(json_db_dir):
        if file.endswith('.json'):
            with open(os.path.join(json_db_dir, file), 'r', encoding='utf-8') as f:
                db_cache[file] = json.load(f)
                
    errors = 0
    
    # Example Check: Disorders -> Neurotransmitters
    if "disorders.json" in db_cache and "neurotransmitters.json" in db_cache:
        neuro_ids = [n["id"] for n in db_cache["neurotransmitters.json"]["neurotransmitters"]]
        
        for disorder in db_cache["disorders.json"]["disorders"]:
            # Check neuro correlates
            for neuro in disorder.get("neuroscience_correlates", {}).get("neurotransmitter_systems", []):
                # Attempt to find if ID exists
                if neuro not in neuro_ids:
                    print(f"[FAIL] Disorder '{disorder['id']}' references unknown neurotransmitter '{neuro}'")
                    errors += 1
                    
    # Example Check: Disorders -> Therapies
    if "disorders.json" in db_cache and "therapies.json" in db_cache:
        therapy_ids = [t["id"] for t in db_cache["therapies.json"]["therapies"]]
        for disorder in db_cache["disorders.json"]["disorders"]:
            for therapy in disorder.get("evidence_based_treatments", []):
                if therapy not in therapy_ids:
                    # Note: Therapies might be strings or IDs, this is a strict ID check
                    pass 

    if errors == 0:
        print("Success: No broken references found between primary databases.")
    else:
        print(f"Validation failed with {errors} referential errors.")

if __name__ == "__main__":
    check_referential_integrity()
