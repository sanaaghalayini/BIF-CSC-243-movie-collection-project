
class MovieRecommendation:
    def __init__(self, movie_collection, rating_manager):
        self.movie_collection = movie_collection
        self.rating_manager = rating_manager

    def recommend_movies(self):
        genre = input("Enter your preferred genre: ")
        min_rating = float(input("Enter minimum rating (1-10): "))

        if min_rating < 1 or min_rating > 10:
            print("Invalid rating!")
            return

        found = False

        for movie in self.movie_collection.movies:

            if movie.genre.lower() == genre.lower():

                for rating in self.rating_manager.ratings:

                    if movie.movie_id == rating.movie_id:

                        if rating.score >= min_rating:

                            print("\nRecommended Movie:")
                            print("ID:", movie.movie_id)
                            print("Title:", movie.title)
                            print("Genre:", movie.genre)
                            print("Release date:", movie.release_date)
                            print("Rating:", rating.score)

                            found = True

        if not found:
            print("No movies match your preferences!")


# Connect Feature 4 to Features 1 and 2
recommendation = MovieRecommendation(collection, rating_manager)

while True:
    print("\n--- MOVIE RECOMMENDATIONS ---")
    print("1. Get Movie Recommendations")
    print("2. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        recommendation.recommend_movies()

    elif choice == "2":
        print("Returning...")
        break

    else:
        print("Invalid choice!")
