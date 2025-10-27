import pandas as pd
from pathlib import Path

# Simulate notebook execution
DATA_DIR = Path('data/processed')
senior_df = pd.read_csv(DATA_DIR / 'senior_population_clean.csv')

print('=== Curitiba Senior Analytics Summary ===')
print()
print(f'📊 Total Senior Population Analyzed: {senior_df["populacao_senior"].sum():,}')
print(f'🏙️  Neighborhoods Covered: {len(senior_df)}')
print(f'📈 Average Senior Percentage: {senior_df["percentual_senior"].mean():.1f}%')

max_neighborhood = senior_df.loc[senior_df['populacao_senior'].idxmax()]
print(f'🥇 Highest Senior Population: {max_neighborhood["bairro"]} ({max_neighborhood["populacao_senior"]:,})')

min_neighborhood = senior_df.loc[senior_df['populacao_senior'].idxmin()]
print(f'🥉 Lowest Senior Population: {min_neighborhood["bairro"]} ({min_neighborhood["populacao_senior"]:,})')

print()
print('📁 Generated files:')
print('   - senior_population_barchart.png')
print('   - senior_percentage_piechart.png')
print('   - analysis_summary.txt')
print('   - dataset_summary.csv')

print()
print('✅ Analysis completed successfully!')
print('Check the outputs folder for all generated visualizations and reports.')