def average_rating():

    if len(ratings) == 0:
        print("No ratings available!")
        return

    total = 0

    for rating in ratings:
        total += rating["score"]

    average = total / len(ratings)

    print("Average movie rating:", average)


def highest_rated_movie():

    if len(ratings) == 0:
        print("No ratings available!")
        return

    highest = ratings[0]["score"]

    for rating in ratings:
        if rating["score"] > highest:
            highest = rating["score"]

    print("Highest rating:", highest)
    print("Highest-rated movie(s):")

    for rating in ratings:
        if rating["score"] == highest:

            for movie in movies:
                if movie["id"] == rating["movie_id"]:
                    print(movie["title"])




# FEATURE 3 MENU
while True:

    print("\n--- MOVIE STATISTICS ---")
    print("1. Average Rating")
    print("2. Highest-Rated Movie")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        average_rating()

    elif choice == "2":
        highest_rated_movie()

    
    elif choice == "3":
        print("Returning...")
        break

    else:
        print("Invalid choice!")
