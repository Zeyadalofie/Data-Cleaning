import pandas as pd

comments = pd.read_csv('./data/the-reddit-dataset-dataset-comments.csv')
post = pd.read_csv('./data/the-reddit-dataset-dataset-posts.csv')

def ExploreData(comments, post):
    
    return {
        "comments_info": comments.info(),
        "comments_description": comments.describe(),
        "comments_head": comments.head(),
        "post_info": post.info(),
        "post_description": post.describe(),
        "post_head": post.head()
}

ExploreData(comments, post)