import pandas as pd
from sentence_transformers import SentenceTransformer

# Load CSV
ecds_df = pd.read_csv("ecds_codes_max.csv", usecols=["ECDS_SearchTerms", "SNOMED_UK_Preferred_Term"], dtype=str)  # from NHS ECDS Diagnosis Max dataset (ECDS v4.0) available from: https://digital.nhs.uk/data-and-information/data-collections-and-data-sets/data-sets/emergency-care-data-set-ecds/ecds-guidance
ecds_df = ecds_df[ecds_df.ECDS_SearchTerms != "Code deprecated"]
ecds_df = ecds_df.drop_duplicates("SNOMED_UK_Preferred_Term")

ecds_df.to_csv("ecds_df.csv")