
class Movie:
    def __init__(self, movie_id, title, genre, release_date):
        self.movie_id = movie_id
        self.title = title
        self.genre = genre
        self.release_date = release_date

    def display_movie(self):
        print("ID:", self.movie_id)
        print("Title:", self.title)
        print("Genre:", self.genre)
        print("Release date:", self.release_date)


class MovieCollection:
    def __init__(self):
        self.movies = []

    def add_movie(self):
        movie_id = input("Enter movie ID: ")

        for movie in self.movies:
            if movie.movie_id == movie_id:
                print("Movie ID already exists!")
                return

        title = input("Enter movie title: ")
        genre = input("Enter movie genre: ")
        release_date = input("Enter release date: ")

        movie = Movie(movie_id, title, genre, release_date)

        self.movies.append(movie)
        print("Movie added successfully!")

    def edit_movie(self):
        movie_id = input("Enter the ID of the movie to edit: ")

        for movie in self.movies:
            if movie.movie_id == movie_id:
                print("Leave a field empty if you don't want to change it.")

                new_title = input("Enter new title: ")
                new_genre = input("Enter new genre: ")
                new_date = input("Enter new release date: ")

                if new_title != "":
                    movie.title = new_title

                if new_genre != "":
                    movie.genre = new_genre

                if new_date != "":
                    movie.release_date = new_date

                print("Movie updated successfully!")
                return

        print("Movie not found!")

    def delete_movie(self):
        movie_id = input("Enter the ID of the movie to delete: ")

        for movie in self.movies:
            if movie.movie_id == movie_id:
                self.movies.remove(movie)
                print("Movie deleted successfully!")
                return

        print("Movie not found!")

    def search_movie(self):
        movie_id = input("Enter movie ID to search: ")

        for movie in self.movies:
            if movie.movie_id == movie_id:
                print("Movie found!")
                movie.display_movie()
                return

        print("Movie not found!")


collection = MovieCollection()

while True:
    print("\n--- MOVIE COLLECTION MANAGEMENT ---")
    print("1. Add Movie")
    print("2. Edit Movie")
    print("3. Delete Movie")
    print("4. Search Movie")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        collection.add_movie()

    elif choice == "2":
        collection.edit_movie()

    elif choice == "3":
        collection.delete_movie()

    elif choice == "4":
        collection.search_movie()

    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")


