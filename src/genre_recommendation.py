import pandas as pd

# Load dataset (movies.csv from Kaggle)
movies = pd.read_csv("data/recommendation_system.csv")

# User input
genre = input("Enter movie genre: ")

# Find movies
found = movies[movies["Genres"].str.contains(genre, case=False, na=False)]

# If–Else condition
if len(found) > 0:
    print("\nMovies found:")
    print(found["Title"].head(10))
else:
    print("\nSorry! No movies found for this genre.")