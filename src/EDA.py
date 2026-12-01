import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)


comments = pd.read_csv('./data/the-reddit-dataset-dataset-comments.csv')
post = pd.read_csv('./data/the-reddit-dataset-dataset-posts.csv')


def ExploreData(df, name):
    
    print(f"\n=========={name}==========")
    print(f"Shape: {df.shape}")
    print(f"\n==========Info==========")
    df.info()
    print(f"\n==========Description==========")
    print(df.describe())
    print(f"\n==========Head==========")
    print(df.head())


ExploreData(comments, "comments")
ExploreData(post, "posts")