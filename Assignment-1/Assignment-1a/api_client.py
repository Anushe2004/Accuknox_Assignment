import requests

def fetch_data_from_api(api_url, params=None):
    try:
        response = requests.get(api_url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from API: {e}")
        return None

def extract_relevant_data(data):
    if not data:
        return []

    relevant_data = []
    books = data.get('docs', [])
    for item in books:
        relevant_item = {
            'author_name': item.get('author_name', []),
            'first_publish_year': item.get('first_publish_year', None),
            'key': item.get('key', None),
            'title': item.get('title', None)

        }
        relevant_data.append(relevant_item)
    return relevant_data


def display_books(books):
    if not books:
        print("No books found")
        return

    for book in books:
        print(f"\nTitle: {book['title'] if book['title'] else 'Unknown'}")
        print(f"\nAuthor(s): {', '.join(book['author_name']) if book['author_name'] else 'Unknown'}")
        print(f"\nFirst Published year: {book['first_publish_year'] if book['first_publish_year'] else 'Unknown'}")
        print(f"\nkey: {book['key'] if book['key'] else 'Unknown'}")
        
def main():
    api_url = "https://openlibrary.org/search.json"
    params = {
    'q': 'python',
    'limit': 10,
    'fields': 'title,author_name,first_publish_year,key'
}
    data = fetch_data_from_api(api_url, params)
    if data is None:
        print("No data fetched from API.")
        return

    relevant_books = extract_relevant_data(data)
    display_books(relevant_books)

if __name__ == '__main__':
    main()