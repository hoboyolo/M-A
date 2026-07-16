# Global M&A Intelligence Project

This project provides a comprehensive analytical pipeline for processing large-scale Mergers & Acquisitions (M&A) data. By leveraging `pandas` for data manipulation, `scikit-learn` for natural language processing, and `matplotlib` for visualization, the tool extracts structural insights from global deal databases.

## 🚀 Key Features

* **Geopolitical Flow Analysis:** Identifies the primary corridors of capital by mapping buyer and target regions.
* **Industry Consolidation Index:** Ranks industries by deal volume to highlight sectors undergoing significant restructuring or consolidation.
* **Sentiment Engine (NLP):** Uses TF-IDF vectorization to distill thousands of deal synopses into the top 10 thematic drivers behind market activity.

## 📊 Sample Insights

### Top M&A Capital Flows

The analysis reveals a high degree of domestic deal-making, particularly within major emerging markets:

* **China to China:** 138 deals
* **India to India:** 124 deals
* **Brazil to Brazil:** 21 deals

### Market Consolidation

The most active sectors for consolidation are currently dominated by the **TMT (Technology, Media, and Telecom)** and **Semiconductor** industries, indicating a high-paced "race to scale" in software and hardware production.

### Thematic Drivers

Top keywords extracted from deal synopses—such as **'technology'**, **'capital'**, and **'services'**—underscore a market-wide focus on digital transformation and strategic investment.


## 📈 Visualizing Market Activity

The project includes an integrated visualization module that generates a bar chart of the most active M&A industries, allowing for quick executive-level interpretation of market trends.

---

*Created for DealWatch Analytics | Data source: ISI Markets*
