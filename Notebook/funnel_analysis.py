

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"C:\Users\Admin\OneDrive\Desktop\marketing_funnel_analysis\Dataset\olist_marketing_qualified_leads_dataset.csv")

plt.figure(figsize=(10,5))

df['landing_page_id'].value_counts().head(10).plot(kind='bar')

plt.title("Top 10 Landing Pages")
plt.ylabel("Leads")

plt.savefig(r"C:\Users\Admin\OneDrive\Desktop\marketing_funnel_analysis\Images\top_landing_pages.png")

plt.show() 
