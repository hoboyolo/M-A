from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.feature_extraction.text import TfidfVectorizer


def load_deals(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Could not find data file: {path}")

    lines = path.read_text(encoding='utf-8-sig', errors='replace').splitlines()
    header_row = None
    for idx, line in enumerate(lines):
        if 'Deal ID' in line:
            header_row = idx
            break

    if header_row is None:
        raise ValueError(f"Could not find the header row in {path}")

    df = pd.read_csv(path, skiprows=header_row, header=0, encoding='utf-8-sig')
    return df


# 1. LOAD AND CLEAN
data_file = Path(__file__).resolve().with_name('dealwatch_dealdatabase_2026_6_3 - Results.csv')
df = load_deals(data_file)
df['Deal Value USD (mn)'] = pd.to_numeric(df['Deal Value USD (mn)'], errors='coerce')
df = df.dropna(subset=['Deal Value USD (mn)', 'Target\'s Main Industry', 'Country/Region of Target'])

# --- PROJECT 1: GEOPOLITICAL FLOW ---
def analyze_geopolitics(df):
    flow = df.groupby(['Country/Region of Buyer', 'Country/Region of Target']).size().reset_index(name='Count')
    top_flows = flow.sort_values('Count', ascending=False).head(10)
    print("\n--- Top 10 M&A Capital Flows ---")
    print(top_flows)

# --- PROJECT 2: INDUSTRY CONSOLIDATION ---
def analyze_consolidation(df):
    # Count deals per industry
    industry_activity = df['Target\'s Main Industry'].value_counts().head(10)
    # Calculate average deal size per industry
    industry_value = df.groupby('Target\'s Main Industry')['Deal Value USD (mn)'].mean().sort_values(ascending=False).head(10)
    
    print("\n--- Top 10 Active Industries (Consolidation) ---")
    print(industry_activity)

# --- PROJECT 3: SENTIMENT ENGINE (NLP) ---
def analyze_sentiment(df):
    # Vectorize the Synopsis text to find top keywords
    tfidf = TfidfVectorizer(stop_words='english', max_features=10)
    synopses = df['Deal Synopsis'].fillna('').astype(str)
    tfidf_matrix = tfidf.fit_transform(synopses)
    
    keywords = tfidf.get_feature_names_out()
    print("\n--- Top Keywords in Deal Synopses ---")
    print(keywords)

# RUN ALL
analyze_geopolitics(df)
analyze_consolidation(df)
analyze_sentiment(df)

# Visualize Consolidation
plt.figure(figsize=(10, 6))
df['Target\'s Main Industry'].value_counts().head(10).plot(kind='bar', color='teal')
plt.title('Most Active Industries for M&A')
plt.ylabel('Number of Deals')
plt.show()