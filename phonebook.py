from connect import conn, cur
import csv

while True:
    print("\n1 - Add / Update")
    print("2 - Show (paginated)")
    print("3 - Search")
    print("4 - Delete")
    print("5 - Import CSV")
    print("0 - Exit")

    choice = input("Choose: ")

    # UPSERT
    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")

        cur.execute("CALL public.upsert_contact(%s::text, %s::text)", (name, phone))
        conn.commit()

    # PAGINATION
    elif choice == "2":
        limit = int(input("Limit: "))
        offset = int(input("Offset: "))

        cur.execute(
            "SELECT * FROM get_contacts_paginated(%s, %s)",
            (limit, offset)
        )
        for row in cur.fetchall():
            print(row)

    # SEARCH (FUNCTION)
    elif choice == "3":
        text = input("Search: ")

        cur.execute(
            "SELECT * FROM search_contacts(%s)",
            (text,)
        )
        print(cur.fetchall())

    # DELETE
    elif choice == "4":
        value = input("Name or phone: ")

        cur.execute("CALL delete_contact(%s)", (value,))
        conn.commit()

    # CSV → BULK INSERT
    elif choice == "5":
        names = []
        phones = []

        with open("contacts.csv", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                names.append(row[0])
                phones.append(row[1])

        cur.execute(
            "CALL bulk_insert_contacts(%s, %s)",
            (names, phones)
        )
        conn.commit()

    elif choice == "0":
        break

cur.close()
conn.close()