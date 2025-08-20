import sqlite3


cn = sqlite3.connect('al.db')
cur = cn.cursor()


cur.execute('''
    CREATE TABLE IF NOT EXISTS AL (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        time TEXT NOT NULL
    )
''')


def list_videos():
    cur.execute("SELECT * FROM AL")
    rows = cur.fetchall()
    if not rows:
        print("No videos found.")
    else:
        print("\n--- Video List ---")
        for row in rows:
            print(f"ID: {row[0]} | Name: {row[1]} | Time: {row[2]}")


def add_video(name, time):
    cur.execute("INSERT INTO AL (name, time) VALUES (?, ?)", (name, time))
    cn.commit()
    print("✅ Video added successfully!")


def update_video(video_id, new_name, new_time):
    cur.execute("UPDATE AL SET name = ?, time = ? WHERE id = ?",
                (new_name, new_time, video_id))
    if cur.rowcount == 0:
        print("⚠️ No video found with that ID.")
    else:
        print("✅ Video updated successfully!")
    cn.commit()


def delete_video(video_id):
    cur.execute("DELETE FROM AL WHERE id = ?", (video_id,))
    if cur.rowcount == 0:
        print("⚠️ No video found with that ID.")
    else:
        print("✅ Video deleted successfully!")
    cn.commit()


def main():
    while True:
        print("\n=== YouTube Manager App ===")
        print("1. List Videos")
        print("2. Add Video")
        print("3. Update Video")
        print("4. Delete Video")
        print("5. Exit App")

        op = input("Enter your option: ")

        match op:
            case '1':
                list_videos()

            case '2':
                name = input("Enter the video name: ")
                time = input("Enter the video time: ")
                add_video(name, time)

            case '3':
                try:
                    video_id = int(input("Enter video ID to update: "))
                    name = input("Enter the new video name: ")
                    time = input("Enter the new video time: ")
                    update_video(video_id, name, time)
                except ValueError:
                    print("⚠️ Invalid ID. Please enter a number.")

            case '4':
                try:
                    video_id = int(input("Enter video ID to delete: "))
                    delete_video(video_id)
                except ValueError:
                    print("⚠️ Invalid ID. Please enter a number.")

            case '5':
                print("👋 Exiting app. Goodbye!")
                break

            case _:
                print("⚠️ Invalid Choice, please try again.")

    cn.close()


if __name__ == "__main__":
    main()
