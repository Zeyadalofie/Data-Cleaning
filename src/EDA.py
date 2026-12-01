import pandas as pd

comments = pd.read_csv('../data/the-reddit-dataset-dataset-comments.csv')
post = pd.read_csv('../data/the-reddit-dataset-dataset-posts.csv')

def ExploreData():
    print("\nComments Data Information:")
    print(comments.info())
    print("\nComments Data Description:")
    print(comments.describe())
    print("\nComments Data Head:")
    print(comments.head())
    
    print("\nPost Data Information:")
    print(post.info())
    print("\nPost Data Description:")
    print(post.describe())
    print("\nPost Data Head:")
    print(post.head())    