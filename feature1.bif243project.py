
movies = []

def add_movie():
    movie_id = input("Enter movie ID: ")

    for movie in movies:
        if movie["id"] == movie_id:
            print("Movie ID already exists!")
            return

    title = input("Enter movie title: ")
    genre = input("Enter movie genre: ")
    release_date = input("Enter release date: ")

    movie = {
        "id": movie_id,
        "title": title,
        "genre": genre,
        "release_date": release_date
    }

    movies.append(movie)
    print("Movie added successfully!")


def edit_movie():
    movie_id = input("Enter the ID of the movie to edit: ")

    for movie in movies:
        if movie["id"] == movie_id:
            print("Leave a field empty if you don't want to change it.")

            new_title = input("Enter new title: ")
            new_genre = input("Enter new genre: ")
            new_date = input("Enter new release date: ")

            if new_title != "":
                movie["title"] = new_title

            if new_genre != "":
                movie["genre"] = new_genre

            if new_date != "":
                movie["release_date"] = new_date

            print("Movie updated successfully!")
            return

    print("Movie not found!")


def delete_movie():
    movie_id = input("Enter the ID of the movie to delete: ")

    for movie in movies:
        if movie["id"] == movie_id:
            movies.remove(movie)
            print("Movie deleted successfully!")
            return

    print("Movie not found!")


def search_movie():
    movie_id = input("Enter movie ID to search: ")

    for movie in movies:
        if movie["id"] == movie_id:
            print("Movie found!")
            print("ID:", movie["id"])
            print("Title:", movie["title"])
            print("Genre:", movie["genre"])
            print("Release date:", movie["release_date"])
            return

    print("Movie not found!")


while True:
    print("\n--- MOVIE COLLECTION MANAGEMENT ---")
    print("1. Add Movie")
    print("2. Edit Movie")
    print("3. Delete Movie")
    print("4. Search Movie")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_movie()

    elif choice == "2":
        edit_movie()

    elif choice == "3":
        delete_movie()

    elif choice == "4":
        search_movie()

    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")
