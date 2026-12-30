
import pandas as pd

df = pd.read_csv("backend/data/raw/customer_support.csv")

df["normalized"] = (
    df["instruction"]
    .str.lower()
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
)

print("Original rows:", len(df))
print("Unique normalized messages:", df["normalized"].nunique())

duplicates = df[
    df.duplicated("normalized", keep=False)
].sort_values("normalized")

print("\nDuplicate message rows:", len(duplicates))

conflicts = (
    duplicates.groupby("normalized")
    .agg(
        category_count=("category", "nunique"),
        intent_count=("intent", "nunique")
    )
)

conflicts = conflicts[
    (conflicts["category_count"] > 1) |
    (conflicts["intent_count"] > 1)
]

print("\nMessages with conflicting labels:", len(conflicts))

print("\nExamples of conflicting labels:")

for message in conflicts.head(10).index:
    print("\nMessage:", message)

    print(
        duplicates[
            duplicates["normalized"] == message
        ][["category", "intent"]].drop_duplicates()
    )

