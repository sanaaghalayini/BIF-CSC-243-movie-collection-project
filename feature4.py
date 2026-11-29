def recommend_movies():

    genre = input("Enter your preferred genre: ")
    min_rating = float(input("Enter minimum rating (1-10): "))

    if min_rating < 1 or min_rating > 10:
        print("Invalid rating!")
        return

    found = False

    for movie in movies:

        if movie["genre"].lower() == genre.lower():

            for rating in ratings:

                if movie["id"] == rating["movie_id"]:

                    if rating["score"] >= min_rating:

                        print("\nRecommended Movie:")
                        print("ID:", movie["id"])
                        print("Title:", movie["title"])
                        print("Genre:", movie["genre"])
                        print("Release date:", movie["release_date"])
                        print("Rating:", rating["score"])

                        found = True

    if not found:
        print("No movies match your preferences!")



while True:

    print("\n--- MOVIE RECOMMENDATIONS ---")
    print("1. Get Movie Recommendations")
    print("2. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        recommend_movies()

    elif choice == "2":
        print("Returning...")
        break

    else:
        print("Invalid choice!")
