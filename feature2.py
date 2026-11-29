
ratings = []


def add_rating():
    movie_id = input("Enter movie ID: ")

    movie_exists = False

    for movie in movies:
        if movie["id"] == movie_id:
            movie_exists = True
            break

    if not movie_exists:
        print("Movie does not exist!")
        return

    for rating in ratings:
        if rating["movie_id"] == movie_id:
            print("This movie already has a rating!")
            return

    score = float(input("Enter rating (1-10): "))

    if score < 1 or score > 10:
        print("Rating must be between 1 and 10!")
        return

    review = input("Write your review: ")

    rating = {
        "movie_id": movie_id,
        "score": score,
        "review": review
    }

    ratings.append(rating)

    print("Rating and review added successfully!")


def view_rating():
    movie_id = input("Enter movie ID: ")

    for rating in ratings:
        if rating["movie_id"] == movie_id:
            print("Rating:", rating["score"])
            print("Review:", rating["review"])
            return

    print("No rating found for this movie!")


def edit_rating():
    movie_id = input("Enter movie ID: ")

    for rating in ratings:
        if rating["movie_id"] == movie_id:

            new_score = input("Enter new rating: ")
            new_review = input("Enter new review: ")

            if new_score != "":
                score = float(new_score)

                if score < 1 or score > 10:
                    print("Rating must be between 1 and 10!")
                    return

                rating["score"] = score

            if new_review != "":
                rating["review"] = new_review

            print("Rating updated successfully!")
            return

    print("Rating not found!")


while True:
    print("\n--- MOVIE RATINGS ---")
    print("1. Add Rating")
    print("2. View Rating")
    print("3. Edit Rating")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_rating()

    elif choice == "2":
        view_rating()

    elif choice == "3":
        edit_rating()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
