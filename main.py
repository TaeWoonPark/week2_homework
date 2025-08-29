import sqlite3

DB_NAME = "database.sqlite"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGR NOT NULL
        )
    """)
    # 初期データの挿入(存在しない場合のみ)

    cursor.execute("SELECT name, age  FROM users")
    rows = cursor.fetchall()
    if not rows:
        cursor.executemany(
            "INSERT INTO users (name, age) VALUES(?, ?)", [("BOB", 15), ("Tom", 57), ("Ken", 73)]
        )
        conn.commit()
        conn.close()


def show_users():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT name, age FROM users;")
    users = cursor.fetchall()
    conn.close()

    if users:
        for user in users:
            print(f"Name: {user[0]} age: {user[1]}")
    else:
        print("No users found.")


def add_user():
    name = input("New user name > ")
    age_input = input("New user age > ")
    try:
        age = int(age_input)
    except ValueError:
        print("X 年齢は数字で入力してください。")
        return

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users(name, age) VALUES(?, ?);", (name, age))
    conn.commit()
    conn.close()
    print(f"Add new user: {name}")


def main():
    init_db()
    print("===== Welcome to CRM Application ===== ")
    print("[S]how: Show all users info")
    print("[A]dd: Add new user")
    print("[Q]uit: Quit The Application")
    print("=============================")

    while True:
        command = input("\nyour command > ").strip().upper()

        if command == "S":
            show_users()
        elif command == "A":
            add_user()
        elif command == "Q":
            print("Bye")
            break
        else:
            print(f"{command.lower()}: command not found")


if __name__ == "__main__":
    main()
