import dedupe
import pandas as pd

# Load the data into a Pandas DataFrame
data = pd.read_csv('C:/Users/Sai Kumar/Downloads/SFDC_Country_Dump.csv')

# Load the trained model from a file
with open('dedupe_model.pickle', 'rb') as f:
    deduper = deduper.load_training(f)

# Use the model to identify duplicate records
threshold = 0.5 # You can adjust this threshold as needed
clustered_dupes = deduper.match(data, threshold)

# Convert the clusters of duplicate record IDs to a list
cluster_membership = {}
for cluster_id, (cluster, score) in enumerate(clustered_dupes):
    for record_id in cluster:
        cluster_membership[record_id] = {'cluster_id': cluster_id, 'score': score}

# Add a column to the DataFrame with the cluster ID and score
data['cluster_id'] = data.index.map(lambda x: cluster_membership[x]['cluster_id'])
data['score'] = data.index.map(lambda x: cluster_membership[x]['score'])

# Save the results to a new CSV file
data.to_csv('dedupe_output.csv', index=False)
