import wikipedia


def get_wikipedia_page(title):
    """Get and display Wikipedia page information."""
    try:
        page = wikipedia.page(title=title, autosuggest=False)
        print(f"{page.title}")
        print(page.summary)
        print(page.url)
        print()
        return True
    except wikipedia.exceptions.PageError:
        print(f'Page id "{title}" does not match any pages. Try another id!')
        print()
        return False
    except wikipedia.exceptions.DisambiguationError as e:
        print('We need a more specific title. Try one of the following, or a new search:')
        print(e.options)
        print()
        return False


def main():
    """Main function with explicit search counter."""
    print("Wikipedia Search Tool")
    print("Enter page titles or search phrases")
    print("Type empty line (just press Enter) to quit")
    print("-" * 50)

    search_count = 0

    while search_count < 10:  # Maximum 10 searches for structure
        title = input(f"Search {search_count + 1} - Enter page title: ").strip()

        if not title:
            print("Thank you.")
            break

        print(f"Searching for: {title}")
        success = get_wikipedia_page(title)

        if success:
            search_count += 1
        else:
            print("Try a different search term...")

        print("-" * 50)


if __name__ == '__main__':
    main()