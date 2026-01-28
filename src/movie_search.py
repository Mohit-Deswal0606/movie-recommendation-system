import pandas as pd

# Load movies dataset
df = pd.read_csv("data/recommendation_system.csv")

# User input
search = input("Enter starting letters of movie: ").lower()

# Filter movies starting with input
results = df[df['Title'].str.lower().str.startswith(search)]

# Show results
if results.empty:
    print("No movies found ❌")
else:
    print("\nMovies found:\n")
    for movie in results['Title']:
        print(movie)