
class Rating:
    def __init__(self, movie_id, score, review):
        self.movie_id = movie_id
        self.score = score
        self.review = review

    def display_rating(self):
        print("Rating:", self.score)
        print("Review:", self.review)


class RatingManager:
    def __init__(self, movie_collection):
        self.ratings = []
        self.movie_collection = movie_collection

    def add_rating(self):
        movie_id = input("Enter movie ID: ")

        movie_exists = False

        for movie in self.movie_collection.movies:
            if movie.movie_id == movie_id:
                movie_exists = True
                break

        if not movie_exists:
            print("Movie does not exist!")
            return

        for rating in self.ratings:
            if rating.movie_id == movie_id:
                print("This movie already has a rating!")
                return

        score = float(input("Enter rating (1-10): "))

        if score < 1 or score > 10:
            print("Rating must be between 1 and 10!")
            return

        review = input("Write your review: ")

        rating = Rating(movie_id, score, review)
        self.ratings.append(rating)

        print("Rating and review added successfully!")

    def view_rating(self):
        movie_id = input("Enter movie ID: ")

        for rating in self.ratings:
            if rating.movie_id == movie_id:
                rating.display_rating()
                return

        print("No rating found for this movie!")

    def edit_rating(self):
        movie_id = input("Enter movie ID: ")

        for rating in self.ratings:
            if rating.movie_id == movie_id:

                new_score = input("Enter new rating: ")
                new_review = input("Enter new review: ")

                if new_score != "":
                    score = float(new_score)

                    if score < 1 or score > 10:
                        print("Rating must be between 1 and 10!")
                        return

                    rating.score = score

                if new_review != "":
                    rating.review = new_review

                print("Rating updated successfully!")
                return

        print("Rating not found!")


# Connect Feature 2 to Feature 1
collection = MovieCollection()
rating_manager = RatingManager(collection)

while True:
    print("\n--- MOVIE RATINGS ---")
    print("1. Add Rating")
    print("2. View Rating")
    print("3. Edit Rating")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        rating_manager.add_rating()

    elif choice == "2":
        rating_manager.view_rating()

    elif choice == "3":
        rating_manager.edit_rating()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
