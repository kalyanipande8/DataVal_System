import pandas as pd
import numpy as np

class QueryManager:
    def __init__(self, queries_path):
        try:
            self.queries_df = pd.read_csv(queries_path)
            self.queries_df['Status'] = 'Open' # Initialize all as Open
            self.queries_df['ResolutionTime'] = np.nan
        except FileNotFoundError:
            print("Queries file not found.")
            self.queries_df = pd.DataFrame()

    def get_summary(self):
        if self.queries_df.empty:
            return "No queries to analyze."
        
        summary = self.queries_df.groupby(['Severity', 'Status']).size().reset_index(name='Count')
        return summary

    def resolve_queries(self, strategy='auto'):
        """
        Simulates query resolution.
        Strategy 'auto': Close all 'Medium' and 'Low' severity queries immediately.
        """
        if self.queries_df.empty:
            return

        if strategy == 'auto':
            # Simulate resolving Medium severity queries
            mask = self.queries_df['Severity'].isin(['Medium', 'Low'])
            self.queries_df.loc[mask, 'Status'] = 'Closed'
            # Simulate resolution time (random between 1-5 days for demo)
            self.queries_df.loc[mask, 'ResolutionTime'] = np.random.randint(1, 5, size=mask.sum())
            
            print(f"Auto-resolved {mask.sum()} queries.")

    def analyze_trends(self):
        """
        Analyze trends in queries.
        """
        if self.queries_df.empty:
            return {}

        total_queries = len(self.queries_df)
        open_queries = len(self.queries_df[self.queries_df['Status'] == 'Open'])
        avg_resolution_time = self.queries_df['ResolutionTime'].mean()

        return {
            "Total Queries": total_queries,
            "Open Queries": open_queries,
            "Avg Resolution Time (Days)": avg_resolution_time
        }

    def save_status(self, output_path):
        self.queries_df.to_csv(output_path, index=False)
        print(f"Saved query status to {output_path}")

if __name__ == "__main__":
    qm = QueryManager('../data/processed/queries.csv')
    print("Initial Summary:")
    print(qm.get_summary())
    
    qm.resolve_queries()
    
    print("\nPost-Resolution Summary:")
    print(qm.get_summary())
    
    print("\nTrends:")
    print(qm.analyze_trends())
    
    qm.save_status('../data/processed/queries_updated.csv')
