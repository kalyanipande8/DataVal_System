import pytest
import pandas as pd
import os
import sys

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from validator import DataValidator

def test_validator_initialization():
    rules_path = os.path.join(os.path.dirname(__file__), '..', 'config', 'validation_rules.yaml')
    validator = DataValidator(rules_path)
    assert len(validator.rules) > 0

def test_validation_logic():
    # Create a temporary dataframe
    data = {
        'SubjectID': [1, 2],
        'SystolicBP': [120, 200], # 200 should fail
        'VisitDate': ['2023-01-01', '2023-01-01']
    }
    df = pd.DataFrame(data)
    
    # Mock rules
    rules = [
        {
            'id': 'TEST001',
            'column': 'SystolicBP',
            'condition': 'x <= 180',
            'severity': 'High',
            'message': 'High BP',
            'therapeutic_area': 'All'
        }
    ]
    
    validator = DataValidator.__new__(DataValidator)
    validator.rules = rules
    validator.queries = []
    
    # We need to mock the _apply_rule or just call it directly if we can't mock easily
    # Let's just use the public method but we need a file path.
    # Instead, let's test _apply_rule directly since it takes a df
    
    validator._apply_rule(df, rules[0])
    
    assert len(validator.queries) == 1
    assert validator.queries[0]['SubjectID'] == 2
    assert validator.queries[0]['Value'] == '200'
