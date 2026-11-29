class SaveLoad:
    def __init__(self, movie_collection, rating_manager):
        self.movie_collection = movie_collection
        self.rating_manager = rating_manager

    def save_data(self):

        try:
            with open("movies.txt", "w") as file:
                for movie in self.movie_collection.movies:
                    file.write(
                        movie.movie_id + "," +
                        movie.title + "," +
                        movie.genre + "," +
                        movie.release_date + "\n"
                    )

            with open("ratings.txt", "w") as file:
                for rating in self.rating_manager.ratings:
                    file.write(
                        rating.movie_id + "," +
                        str(rating.score) + "," +
                        rating.review + "\n"
                    )

            print("Data saved successfully!")

        except OSError:
            print("Error saving data!")

    def load_data(self):

        try:
            with open("movies.txt", "r") as file:
                self.movie_collection.movies.clear()

                for line in file:
                    parts = line.strip().split(",")

                    if len(parts) == 4:
                        movie = Movie(
                            parts[0],
                            parts[1],
                            parts[2],
                            parts[3]
                        )
                        self.movie_collection.movies.append(movie)

            with open("ratings.txt", "r") as file:
                self.rating_manager.ratings.clear()

                for line in file:
                    parts = line.strip().split(",")

                    if len(parts) == 3:
                        rating = Rating(
                            parts[0],
                            float(parts[1]),
                            parts[2]
                        )
                        self.rating_manager.ratings.append(rating)

            print("Data loaded successfully!")

        except FileNotFoundError:
            print("Saved files not found!")

        except (ValueError, IndexError):
            print("Error reading saved data!")