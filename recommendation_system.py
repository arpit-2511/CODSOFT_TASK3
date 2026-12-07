
# Movie Recommendation System
# Content-Based Filtering

import math

movies = {
    "Inception": ["Action", "Sci-Fi", "Thriller"],
    "Interstellar": ["Sci-Fi", "Drama", "Adventure"],
    "The Matrix": ["Action", "Sci-Fi"],
    "The Dark Knight": ["Action", "Crime", "Drama"],
    "Avengers": ["Action", "Adventure", "Sci-Fi"],
    "Iron Man": ["Action", "Sci-Fi", "Adventure"],
    "Titanic": ["Romance", "Drama"],
    "The Notebook": ["Romance", "Drama"],
    "Frozen": ["Animation", "Family", "Adventure"],
    "Toy Story": ["Animation", "Family", "Comedy"],
    "Finding Nemo": ["Animation", "Family", "Adventure"],
    "John Wick": ["Action", "Thriller", "Crime"]
}


def cosine_similarity(movie1, movie2):

    all_genres = set()

    for genres in movies.values():
        all_genres.update(genres)

    vector1 = [1 if g in movie1 else 0 for g in all_genres]
    vector2 = [1 if g in movie2 else 0 for g in all_genres]

    dot_product = sum(a * b for a, b in zip(vector1, vector2))

    magnitude1 = math.sqrt(sum(a * a for a in vector1))
    magnitude2 = math.sqrt(sum(b * b for b in vector2))

    if magnitude1 == 0 or magnitude2 == 0:
        return 0

    return dot_product / (magnitude1 * magnitude2)


def recommend_movies(selected_movie):

    recommendations = []

    selected_genres = movies[selected_movie]

    for movie, genres in movies.items():

        if movie == selected_movie:
            continue

        similarity = cosine_similarity(
            selected_genres, genres
        )

        recommendations.append((movie, similarity))

    recommendations.sort(
        key=lambda x: x[1],
        reverse=True
    )

    print("\nRecommended Movies for You:")
    print("--------------------------------")

    for movie, score in recommendations[:5]:
        print(f"{movie} - Similarity: {score:.2f}")


def main():

    print("===================================")
    print("     MOVIE RECOMMENDATION SYSTEM")
    print("===================================")

    movie_list = list(movies.keys())

    print("\nAvailable Movies:")

    for i, movie in enumerate(movie_list, 1):
        print(f"{i}. {movie}")

    try:
        choice = int(input("\nSelect a movie number: "))

        if choice < 1 or choice > len(movie_list):
            print("Invalid movie selection!")
            return

        selected_movie = movie_list[choice - 1]

        print("\nYou selected:", selected_movie)

        recommend_movies(selected_movie)

    except ValueError:
        print("Please enter a valid number.")


if __name__ == "__main__":
    main()
