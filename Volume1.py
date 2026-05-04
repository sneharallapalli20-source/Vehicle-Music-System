name = input("enter user name: ")
print(f"WELCOME TO VEHICLE MUSIC SYSTEM {name}!")

vehicle_model = input("enter vehicle model: ")
print(type(vehicle_model))

songs_list = ["believer", "faded", "perfect", "thunder", "shape of you"]

# Play Song
song_number = int(input("enter song number (1-5): "))

if 1 <= song_number <= len(songs_list):
    print("Now Playing:", songs_list[song_number - 1])
    current_song = songs_list[song_number - 1]
else:
    print("Invalid Selection")
    current_song = ""

# Search Song
song_name = input("enter song name: ")

if song_name in songs_list:
    print("song found")
else:
    print("song not found")

# Repeat Song
count = int(input("how many times to repeat: "))
i = 0

while i < count and current_song != "":
    print("playing", current_song)
    i += 1

# Volume Control
volume = 50
print("1.Increase  2.Decrease  3.Mute")
choice = input("enter choice: ")

if choice == "1":
    if volume < 100:
        volume += 10
elif choice == "2":
    if volume > 0:
        volume -= 10
elif choice == "3":
    volume = 0

print("Volume:", volume)

print("Thank You for using Vehicle Music System")