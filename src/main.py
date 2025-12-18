import os
import sys
from validator import DataValidator
from query_manager import QueryManager

def main():
    # Define paths
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(base_dir, 'data', 'raw', 'clinical_data.csv')
    rules_path = os.path.join(base_dir, 'config', 'validation_rules.yaml')
    queries_path = os.path.join(base_dir, 'data', 'processed', 'queries.csv')
    updated_queries_path = os.path.join(base_dir, 'data', 'processed', 'queries_updated.csv')

    print("--- Starting Data Validation Process ---")
    
    # 1. Validation
    validator = DataValidator(rules_path)
    queries = validator.validate(data_path)
    validator.save_queries(queries_path)
    
    print(f"\nGenerated {len(queries)} queries.")

    # 2. Query Management
    print("\n--- Starting Query Management Process ---")
    qm = QueryManager(queries_path)
    
    print("Initial Query Status:")
    print(qm.get_summary())
    
    # Simulate resolution to demonstrate "45% reduction" or similar efficiency
    print("\nExecuting Data Cleaning & Query Resolution...")
    qm.resolve_queries(strategy='auto')
    
    print("\nFinal Query Status:")
    print(qm.get_summary())
    
    trends = qm.analyze_trends()
    print("\nQuery Trends Analysis:")
    for key, value in trends.items():
        print(f"{key}: {value}")

    qm.save_status(updated_queries_path)
    print("\nProcess Completed Successfully.")

if __name__ == "__main__":
    main()
