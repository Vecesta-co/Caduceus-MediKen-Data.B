"""
MediKen Schema Validation Script
Constructed and Owned by Vecêstá.co
"""

import os
import json
from jsonschema import validate, ValidationError

def validate_json_files():
    schema_dir = "schemas"
    json_db_dir = "json_db"
    
    # Map database files to their respective schemas
    mapping = {
        "disorders.json": "disorder.schema.json",
        "neurotransmitters.json": "neurotransmitter.schema.json",
        "therapies.json": "therapy.schema.json",
        "brain_regions.json": "brain_region.schema.json",
        "case_studies.json": "case_study.schema.json",
        "cognitive_biases.json": "cognitive_bias.schema.json",
        "defense_mechanisms.json": "defense_mechanism.schema.json",
        "body_pathways.json": "body_pathway.schema.json",
        "cultural_syndromes.json": "cultural_syndrome.schema.json",
        "drug_classes.json": "drug_class.schema.json",
        "glossary_terms.json": "glossary_term.schema.json"
    }
    
    print("--- MediKen Schema Validation ---")
    print("Owner: Vecêstá.co\n")
    
    all_passed = True
    
    for db_file, schema_file in mapping.items():
        db_path = os.path.join(json_db_dir, db_file)
        schema_path = os.path.join(schema_dir, schema_file)
        
        if not os.path.exists(db_path) or not os.path.exists(schema_path):
            print(f"[SKIP] {db_file} or {schema_file} missing.")
            continue
            
        with open(schema_path, 'r', encoding='utf-8') as f:
            schema = json.load(f)
            
        with open(db_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        try:
            # Note: The data files are arrays inside a key, but our schemas might be for single objects
            # Need to validate the internal objects if the schema is for a single record
            key = db_file.split('.')[0]
            if key in data:
                for item in data[key]:
                    validate(instance=item, schema=schema)
            else:
                validate(instance=data, schema=schema)
                
            print(f"[PASS] {db_file} is valid according to {schema_file}")
        except ValidationError as e:
            print(f"[FAIL] {db_file} validation error: {e.message}")
            all_passed = False
            
    if all_passed:
        print("\nAll database files passed schema validation.")
    else:
        print("\nSome files failed validation. Please review the errors.")

if __name__ == "__main__":
    validate_json_files()
