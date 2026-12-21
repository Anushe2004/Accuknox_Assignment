from api_client import fetch_data_from_api, extract_relevant_data
from database import create_connection, create_books_table, insert_books_table, fetch_books

def display_books(books):
    if not books:
        return None

    print("\n-------BOOKS RETRIEVED FROM DATABASE-------------")
    for book in books:
        book_id, title, author, year, book_key = book
        print(f"Book_id : {book_id}")
        print(f"Title of the book: {title or 'Unknown'}")
        print(f"Author : {author or 'Unknown'}")
        print(f"Year : {year or 'Unknown'}")
        print(f"Book key : {book_key or 'Unknown'}")
        print("------------------------------------------------")

def main():
    api_url = "https://openlibrary.org/search.json"
    params = {
        "q": "python",
        "limit": 7,
        "fields": "title,author_name,first_publish_year,key"
    }

    data = fetch_data_from_api(api_url, params)
    if data is None:
        print("Unable to fetch data")
        return

    books = extract_relevant_data(data)
    print(f"Books fetched from api : {len(books)}")
    conn = create_connection("books.db")
    if conn is None:
        return 

    try:
        if not create_books_table(conn):
            return 
        if not insert_books_table(conn, books):
            print("Unable to insert book data")
            return
        stored_books = fetch_books(conn)
        display_books(stored_books)
    finally:
        conn.close()


if __name__ == '__main__':
    main()
    





    