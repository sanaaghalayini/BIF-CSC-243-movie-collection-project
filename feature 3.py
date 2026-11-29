
class MovieStatistics:
    def __init__(self, movie_collection, rating_manager):
        self.movie_collection = movie_collection
        self.rating_manager = rating_manager

    def average_rating(self):

        if len(self.rating_manager.ratings) == 0:
            print("No ratings available!")
            return

        total = 0

        for rating in self.rating_manager.ratings:
            total += rating.score

        average = total / len(self.rating_manager.ratings)

        print("Average movie rating:", average)

    def highest_rated_movie(self):

        if len(self.rating_manager.ratings) == 0:
            print("No ratings available!")
            return

        highest = self.rating_manager.ratings[0].score

        for rating in self.rating_manager.ratings:
            if rating.score > highest:
                highest = rating.score

        print("Highest rating:", highest)
        print("Highest-rated movie(s):")

        for rating in self.rating_manager.ratings:
            if rating.score == highest:

                for movie in self.movie_collection.movies:
                    if movie.movie_id == rating.movie_id:
                        print(movie.title)


# Connect Feature 3 to Features 1 and 2
statistics = MovieStatistics(collection, rating_manager)

while True:
    print("\n--- MOVIE STATISTICS ---")
    print("1. Average Rating")
    print("2. Highest-Rated Movie")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        statistics.average_rating()

    elif choice == "2":
        statistics.highest_rated_movie()

    elif choice == "3":
        print("Returning...")
        break

    else:
        print("Invalid choice!")
