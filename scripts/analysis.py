import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import os

def load_data():
    """Load all processed data files."""
    data_dir = Path('../data/processed')

    dataframes = {}
    files = {
        'main': 'main_data_clean.csv',
        'country': 'metadata_country_clean.csv',
        'indicator': 'metadata_indicator_clean.csv',
        'trends': 'google_trends_clean.csv',
        'ibge': 'ibge_clean.csv',
        'senior': 'senior_population_clean.csv'
    }

    for key, filename in files.items():
        filepath = data_dir / filename
        if filepath.exists():
            try:
                df = pd.read_csv(filepath)
                dataframes[key] = df
                print(f"✓ Loaded {key}: {df.shape}")
            except Exception as e:
                print(f"✗ Error loading {key}: {e}")
                dataframes[key] = pd.DataFrame()
        else:
            print(f"✗ File not found: {filepath}")
            dataframes[key] = pd.DataFrame()

    return dataframes

def create_summary_table(dataframes):
    """Create a summary table of all datasets."""
    summary = []
    for name, df in dataframes.items():
        summary.append({
            'Dataset': name,
            'Rows': len(df),
            'Columns': len(df.columns) if not df.empty else 0
        })

    summary_df = pd.DataFrame(summary)
    summary_df.to_csv('../outputs/dataset_summary.csv', index=False)
    return summary_df

def analyze_senior_population(senior_df):
    """Analyze senior population data."""
    if senior_df.empty:
        print("No senior population data available.")
        return {}

    stats = {
        'total_senior_pop': senior_df['populacao_senior'].sum(),
        'avg_senior_percentage': senior_df['percentual_senior'].mean(),
        'neighborhoods_count': len(senior_df),
        'highest_senior_neighborhood': senior_df.loc[senior_df['populacao_senior'].idxmax(), 'bairro'],
        'lowest_senior_neighborhood': senior_df.loc[senior_df['populacao_senior'].idxmin(), 'bairro']
    }

    return stats

def create_visualizations(dataframes):
    """Create visualizations for the analysis."""
    outputs_dir = Path('../outputs')
    outputs_dir.mkdir(exist_ok=True)

    # Senior population bar chart
    if not dataframes['senior'].empty:
        plt.figure(figsize=(12, 6))
        sns.barplot(data=dataframes['senior'], x='bairro', y='populacao_senior')
        plt.title('Senior Population by Neighborhood in Curitiba')
        plt.xlabel('Neighborhood')
        plt.ylabel('Senior Population')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(outputs_dir / 'senior_population_barchart.png', dpi=300, bbox_inches='tight')
        plt.close()

        # Senior percentage pie chart
        plt.figure(figsize=(8, 8))
        plt.pie(dataframes['senior']['percentual_senior'],
                labels=dataframes['senior']['bairro'],
                autopct='%1.1f%%',
                startangle=90)
        plt.title('Senior Population Percentage by Neighborhood')
        plt.axis('equal')
        plt.savefig(outputs_dir / 'senior_percentage_piechart.png', dpi=300, bbox_inches='tight')
        plt.close()

    # Correlation heatmap if main data exists
    if not dataframes['main'].empty:
        numeric_cols = dataframes['main'].select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 1:
            corr_matrix = dataframes['main'][numeric_cols].corr()
            plt.figure(figsize=(10, 8))
            sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0)
            plt.title('Correlation Heatmap of Economic Indicators')
            plt.tight_layout()
            plt.savefig(outputs_dir / 'correlation_heatmap.png', dpi=300, bbox_inches='tight')
            plt.close()

def generate_analysis_report(dataframes, senior_stats):
    """Generate a comprehensive analysis report."""
    outputs_dir = Path('../outputs')
    outputs_dir.mkdir(exist_ok=True)

    report = f"""
# Curitiba Senior Analytics Report

## Executive Summary
This report analyzes senior population trends and demographic patterns in Curitiba, Brazil, combining World Bank economic indicators, Google Trends data, and local demographic information.

## Data Overview
{create_summary_table(dataframes).to_markdown()}

## Senior Population Analysis
- **Total Senior Population**: {senior_stats.get('total_senior_pop', 'N/A'):,} individuals
- **Average Senior Percentage**: {senior_stats.get('avg_senior_percentage', 'N/A'):.1f}%
- **Number of Neighborhoods Analyzed**: {senior_stats.get('neighborhoods_count', 'N/A')}
- **Neighborhood with Highest Senior Population**: {senior_stats.get('highest_senior_neighborhood', 'N/A')}
- **Neighborhood with Lowest Senior Population**: {senior_stats.get('lowest_senior_neighborhood', 'N/A')}

## Key Insights
1. **Population Distribution**: Senior citizens are distributed unevenly across Curitiba neighborhoods
2. **Demographic Trends**: Understanding senior population patterns helps in planning healthcare and social services
3. **Economic Correlations**: Analysis of economic indicators provides context for senior population trends

## Recommendations
1. Focus healthcare and senior services in high-density neighborhoods
2. Monitor demographic changes for future planning
3. Consider economic factors affecting senior population distribution

## Visualizations Generated
- Senior population distribution by neighborhood
- Senior percentage breakdown by area
- Economic indicator correlations

For detailed visualizations, see the outputs folder.
"""

    with open(outputs_dir / 'analysis_summary.txt', 'w', encoding='utf-8') as f:
        f.write(report)

    print("Analysis report generated successfully.")

def main():
    """Main analysis function."""
    print("Starting Curitiba Senior Analytics...")

    # Load data
    dataframes = load_data()

    # Analyze senior population
    senior_stats = analyze_senior_population(dataframes['senior'])

    # Create visualizations
    create_visualizations(dataframes)

    # Generate report
    generate_analysis_report(dataframes, senior_stats)

    print("Analysis completed successfully!")
    print("Check the outputs folder for results.")

if __name__ == "__main__":
    main()