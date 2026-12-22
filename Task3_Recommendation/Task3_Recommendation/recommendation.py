movies = {
    "action": ["John Wick", "Mad Max"],
    "comedy": ["The Mask", "Home Alone"],
    "romance": ["The Notebook", "Titanic"],
    "horror": ["The Conjuring", "Insidious"],
    "sci-fi": ["Interstellar", "Inception"]
}

print("===== MOVIE RECOMMENDATION SYSTEM =====")

while True:
    print("\nAvailable Genres:")
    print("Action | Comedy | Romance | Horror | Sci-fi")
    print("Type 'exit' to quit.")

    choice = input("\nEnter your preferred genre: ").lower().strip()

    if choice == "exit":
        print("Thank you for using Movie Recommendation System!")
        break

    if choice in movies:
        print("\nRecommended Movies for", choice.title(), ":")
        for movie in movies[choice]:
            print("-", movie)
    else:
        print("\nSorry! Genre not available. Please try again.")

