import pandas as pd
import yaml
import os
from datetime import datetime

class DataValidator:
    def __init__(self, rules_path):
        with open(rules_path, 'r') as file:
            self.rules = yaml.safe_load(file)['rules']
        self.queries = []

    def validate(self, data_path):
        df = pd.read_csv(data_path)
        print(f"Loaded data from {data_path}, {len(df)} records.")
        
        # Convert dates if necessary
        if 'VisitDate' in df.columns:
            df['VisitDate'] = pd.to_datetime(df['VisitDate'], errors='coerce')

        for rule in self.rules:
            self._apply_rule(df, rule)
        
        return self.queries

    def _apply_rule(self, df, rule):
        column = rule['column']
        condition = rule['condition']
        rule_id = rule['id']
        message = rule['message']
        severity = rule['severity']
        target_area = rule.get('therapeutic_area', 'All')

        if column not in df.columns:
            print(f"Warning: Column {column} not found in dataset.")
            return

        # Filter by therapeutic area if needed
        if target_area != 'All':
            # Assuming there is a TherapeuticArea column
            if 'TherapeuticArea' in df.columns:
                target_df = df[df['TherapeuticArea'] == target_area]
            else:
                target_df = df
        else:
            target_df = df

        # Apply condition
        # We want to find rows where the condition is FALSE (violation)
        # So we look for ~ (condition)
        # But the condition is written as "what is valid". 
        # e.g. x <= 180. If x is 190, it's invalid.
        
        for index, row in target_df.iterrows():
            val = row[column]
            try:
                # Use a safe eval context
                # We pass 'pd' in case the rule uses pandas functions like pd.notna
                is_valid = eval(condition, {"x": val, "pd": pd})
                
                if not is_valid:
                    self.queries.append({
                        "RuleID": rule_id,
                        "SubjectID": row.get('SubjectID', 'Unknown'),
                        "Column": column,
                        "Value": str(val),
                        "Message": message,
                        "Severity": severity,
                        "DateRaised": datetime.now().strftime("%Y-%m-%d")
                    })
            except Exception as e:
                print(f"Error applying rule {rule_id} on row {index}: {e}")

    def save_queries(self, output_path):
        if not self.queries:
            print("No queries generated.")
            return
        
        queries_df = pd.DataFrame(self.queries)
        queries_df.to_csv(output_path, index=False)
        print(f"Saved {len(queries_df)} queries to {output_path}")

if __name__ == "__main__":
    # For testing
    validator = DataValidator('../config/validation_rules.yaml')
    validator.validate('../data/raw/clinical_data.csv')
    validator.save_queries('../data/processed/queries.csv')
