import pandas as pd

# Load Kaggle dataset
movies = pd.read_csv("data/recommendation_system.csv")
# User input
movie_name = input("Enter a movie name: ")

# Find movie
selected = movies[movies["Title"].str.contains(movie_name, case=False, na=False)]

if len(selected) > 0:
    genre = selected.iloc[0]["Genres"]
    
    # Recommend movies of same type
    recommendations = movies[movies["Genres"].str.contains(genre.split("|")[0])]
    
    print("\nBecause you liked:", selected.iloc[0]["Title"])
    print("You may also like:")
    print(recommendations["Title"].head(10))
else:
    print("\nMovie not found in dataset.")