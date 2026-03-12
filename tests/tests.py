import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

test_df = pd.read_csv("TestSet.csv")

keys = test_df["SNOMED_UK_Preferred_Term"].to_list()
synonyms = test_df["Synonym"].to_list()
general = test_df["General"].to_list()
specific = test_df["Specific"].to_list()

ecds_df = pd.read_csv("ecds_df.csv")

# print(test_df[~test_df['SNOMED_UK_Preferred_Term'].isin(list(ecds_df["SNOMED_UK_Preferred_Term"]))]["SNOMED_UK_Preferred_Term"].to_list())

models = ["all-mpnet-base-v2", 
          "all-MiniLM-L6-v2", 
          "sentence-transformers/embeddinggemma-300m-medical", 
          "Qwen/Qwen3-Embedding-0.6B", 
          "pritamdeka/S-PubMedBert-MS-MARCO", 
          "pritamdeka/BioBERT-mnli-snli-scinli-scitail-mednli-stsb"]

overall_dict = {"Model": models, "Median Rank": [], "MRR": [], "Top 1": [], "Top 10": [], "Top 20": [], "Max Rank": []}
synonym_dict = {"Model": models, "Median Rank": [], "MRR": [], "Top 1": [], "Top 10": [], "Top 20": [], "Max Rank": []}
general_dict = {"Model": models, "Median Rank": [], "MRR": [], "Top 1": [], "Top 10": [], "Top 20": [], "Max Rank": []}
specific_dict = {"Model": models, "Median Rank": [], "MRR": [], "Top 1": [], "Top 10": [], "Top 20": [], "Max Rank": []}

def find_ranks(embedded_df, keys, synonyms, general, specific):
    rank_df = pd.DataFrame()
    rank_df["Key"] = keys
    for inputs in [synonyms, general, specific]:
        name = "Synonyms" if inputs == synonyms else "General" if inputs == general else "Specific"
        ranks = []
        n = 0
        for v in inputs:
            output = keys[n]
            input_embedding = model.encode([v])
            sims = cosine_similarity(input_embedding, list(embedded_df["embedding"]))[0]
            sorted_indices = sims.argsort()[::-1]
            correct_index = embedded_df.index[embedded_df["SNOMED_UK_Preferred_Term"] == output]
            rank = list(sorted_indices).index(correct_index) + 1
            ranks.append(rank)
            n += 1
        rank_df[name] = ranks

    return rank_df     

for m in models:
    print(m)
    model = SentenceTransformer(m)
    # generate reference embeddings
    output_embeddings = []
    for i, row in ecds_df.iterrows():
        keywords = [kw.strip() for kw in row["ECDS_SearchTerms"].split(",")]
        keywords.append(row["SNOMED_UK_Preferred_Term"])
        keyword_embeddings = model.encode(keywords)
        avg_embedding = keyword_embeddings.mean(axis=0)
        output_embeddings.append(avg_embedding)
    ecds_df["embedding"] = output_embeddings

    ranks_df = find_ranks(embedded_df=ecds_df, keys=keys, synonyms=synonyms, general=general, specific=specific)
    overall_ranks = ranks_df[["Synonyms", "General", "Specific"]].values.flatten()
    synonyms_ranks = ranks_df["Synonyms"].values
    general_ranks = ranks_df["General"].values
    specific_ranks = ranks_df["Specific"].values
    for ranks, d in zip([overall_ranks, synonyms_ranks, general_ranks, specific_ranks], [overall_dict, synonym_dict, general_dict, specific_dict]):
        d["Median Rank"].append(np.median(ranks))
        d["MRR"].append((1 / ranks).mean())
        d["Top 1"].append((ranks <= 1).sum() / len(ranks))
        d["Top 10"].append((ranks <= 10).sum() / len(ranks))
        d["Top 20"].append((ranks <= 20).sum() / len(ranks))
        d["Max Rank"].append(ranks.max())

pd.DataFrame(overall_dict).to_csv("overall_results.csv", index=False)
pd.DataFrame(synonym_dict).to_csv("synonym_results.csv", index=False)
pd.DataFrame(general_dict).to_csv("general_results.csv", index=False)
pd.DataFrame(specific_dict).to_csv("specific_results.csv", index=False)