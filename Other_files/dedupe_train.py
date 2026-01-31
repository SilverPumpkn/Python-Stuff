import dedupe
from dedupe import labeler
import pandas as pd

# Load the data into a Pandas DataFrame
data = pd.read_csv('C:/Users/Sai Kumar/Downloads\DETAILS_ALT_IDS_REVIEW_FOR_UNMERGE.csv')

# Define the fields that you want to use for matching
fields = [
    {'field': 'FULL_NM', 'type': 'String'},
    {'field': 'X_SRC_ADDR_LN_1', 'type': 'String'},
    {'field': 'X_SRC_ADDR_LN_2', 'type': 'String'},
    {'field': 'X_SRC_ADDR_LN_3', 'type': 'String'},
    {'field': 'X_SRC_CITY', 'type': 'String'},
    {'field': 'X_SRC_STATE', 'type': 'String'},
    {'field': 'X_SRC_PSTL_CD', 'type': 'String'},
    {'field': 'X_SRC_CNTRY_CD', 'type': 'String'},
]

# Create a Dedupe object and pass in the fields to be used
deduper = dedupe.Dedupe(fields)

# Prepare the training data
deduper.prepare_training(data.to_dict(orient='records'))

# Start the interactive training mode
# Prepare the training data
deduper.prepare_training(data.to_dict(orient='records'))

# Save the learned settings to a file
with open('dedupe_learned_settings.pickle', 'wb') as f:
    deduper.write_training(f)
