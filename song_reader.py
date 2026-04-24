with open("topic.txt", "r") as file:
    songs = file.readlines()

for index,song in enumerate(songs):
    print(f"第{index+1}首歌是:{song.strip()}");

print("You have len(songs) topics to learn.")