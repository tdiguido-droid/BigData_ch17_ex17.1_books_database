# CIS 2532 Advanced Python Programming
# Exercise 17.1 – Books Database
# Tom DiGuido

import sqlite3

def main():
    connection = sqlite3.connect("books.db")
    cursor = connection.cursor()

    print("A) Authors' last names (descending order):")
    cursor.execute("SELECT last FROM authors ORDER BY last DESC")
    for row in cursor.fetchall():
        print(row[0])

    print("\nB) Book titles (ascending order):")
    cursor.execute("SELECT title FROM titles ORDER BY title ASC")
    for row in cursor.fetchall():
        print(row[0])

    print("\nC) Books written by Paul Deitel:")
    cursor.execute("""
        SELECT titles.title, titles.copyright, titles.isbn
        FROM authors
        INNER JOIN author_ISBN ON authors.id = author_ISBN.id
        INNER JOIN titles ON titles.isbn = author_ISBN.isbn
        WHERE authors.first = 'Paul' AND authors.last = 'Deitel'
        ORDER BY titles.title
    """)
    for row in cursor.fetchall():
        print(row)

    print("\nD) Inserting new author:")
    cursor.execute(
        "INSERT INTO authors (first, last) VALUES ('Jane', 'Doe')"
    )
    connection.commit()
    print("Author Jane Doe inserted.")

    print("\nE) Inserting new title and linking it to Jane Doe:")
    cursor.execute("""
        INSERT INTO titles (isbn, title, edition, copyright)
        VALUES ('9999999998', 'Learning Databases with Python', 1, '2025')
    """)
    cursor.execute("""
        INSERT INTO author_ISBN (id, isbn)
        VALUES (
            (SELECT id FROM authors WHERE first='Jane' AND last='Doe'),
            '9999999998'
        )
    """)
    connection.commit()
    print("Book inserted and linked to Jane Doe.")

    connection.close()

if __name__ == "__main__":
    main()
