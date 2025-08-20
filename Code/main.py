
import json

# cp koro


def loading():
    try:
        with open('yt.txt', 'r') as f:
            t = json.load(f)

            return t
    except FileNotFoundError:
        return []


def helper(vids):
    with open('yt.txt', 'w') as f:
        json.dump(vids, f)


def list_all_videos(vids):
    print("\n")
    print("*" * 90)
    for i, video in enumerate(vids, start=1):
        print(f"{i}. {video['name']}, Duration: {video['time']} ")
    print("\n")
    print("*" * 90)


def add_video(vids):
    name = input("Enter video name: ")
    time = input("Enter video time: ")
    vids.append({'name': name, 'time': time})
    helper(vids)


def update_video(vids):
    list_all_videos(vids)
    i = int(input("Enter the video number to update "))
    if 1 <= i <= len(vids):
        name = input("Enter the new video name")
        time = input("Enter the new video time")
        vids[i-1] = {'name': name, 'time': time}
        helper(vids)
    else:
        print("Invalid index selected")


def delete_video(vids):
    list_all_videos(vids)
    i = int(input("Enter the video number to be deleted "))

    if 1 <= i <= len(vids):
        del vids[i-1]
        helper(vids)
    else:
        print("Invalid video index selected")


def main():
    vids = loading()
    while True:
        print("\n Youtube Manager | choose an option ")
        print("1. List all yt vids ")
        print("2. Add a yt video ")
        print("3. Update a yt video details ")
        print("4. Delete a yt video ")
        print("5. Exit the app ")
        choice = input("Enter your choice: ")

        match choice:
            case '1':
                list_all_videos(vids)
            case '2':
                add_video(vids)
            case '3':
                update_video(vids)
            case '4':
                delete_video(vids)
            case '5':
                break
            case _:
                print("Invalid Choice")


if __name__ == "__main__":
    main()
