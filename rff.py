liked_songs = {
    "Shake It Off": {
        "artist": "Taylor Swift",
        "duration": (3, 23),
        "genre": "Pop"
    },
    "Shemesh": {
        "artist": "Mergi",
        "duration": (2, 33),
        "genre": "Israeli"
    },
    "Chop Suey!": {
        "artist": "System of a Down",
        "duration": (3, 30),
        "genre": "Metal"
    },
    "Mimaamakim": {
        "artist": "Idan Raichel",
        "duration": (4, 33),
        "genre": "Israeli"
    },
    "Do I Wanna Know?": {
        "artist": "Arctic Monkeys",
        "duration": (4, 26),
        "genre": "Rock"
    },
    "Love Story": {
        "artist": "Taylor Swift",
        "duration": (3, 55),
        "genre": "Pop"
    },
    "Bo’ee": {
        "artist": "Idan Raichel",
        "duration": (4, 45),
        "genre": "Israeli"
    }
}
def add_song():
    liked_songs["Todo Bom"] = {"artist": "Statik and Ben El",
        "duration": (3, 20),
        "genre": "pop"}
def ex2():
    maya_input = input("Enter song:")
    if maya_input in liked_songs:
        liked_songs.pop(maya_input)
def ex3():
    maya_input2 = input("Enter song:")
    for name, dict in liked_songs.items():
        if maya_input2 == dict["artist"]:
            liked_songs.pop(name)




