# main.py
from song import Song
from playlist import Playlist
from utils import filter_songs, shuffle_playlist
from queue_stack import PlayQueue, ListeningHistory

# Song library
song_library = [
    Song("Shape of You", "Ed Sheeran", 4.2),
    Song("Blinding Lights", "The Weeknd", 3.5),
    Song("Levitating", "Dua Lipa", 3.9)
]

playlist = Playlist()
play_queue = PlayQueue()
history = ListeningHistory()

def show_menu():
    print("\n=== Music Playlist Manager ===")
    print("1. View song library")
    print("2. Filter songs by artist")
    print("3. Add song to playlist")
    print("4. Play next song")
    print("5. Play previous song")
    print("6. Show playlist")
    print("7. Shuffle playlist")
    print("8. Add song to play queue")
    print("9. Party mode (upvote song)")
    print("10. Show listening history")
    print("0. Exit")

def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n--- Song Library ---")
            for i, song in enumerate(song_library, 1):
                print(f"{i}. {song}")

        elif choice == "2":
            artist = input("Enter artist name to filter: ")
            filtered = filter_songs(song_library, artist)
            print(f"\n--- Songs by {artist} ---")
            for song in filtered:
                print(song)

        elif choice == "3":
            print("\n--- Add Song to Playlist ---")
            for i, song in enumerate(song_library, 1):
                print(f"{i}. {song}")
            song_choice = int(input("Select song number: ")) - 1
            playlist.add_song(song_library[song_choice])
            print(f"Added '{song_library[song_choice].title}' to playlist.")

        elif choice == "4":
            # Check priority queue first
            next_song = play_queue.pop() or playlist.play_next()
            if next_song:
                print(f"Now playing: {next_song}")
                history.push(next_song)
            else:
                print("No songs to play!")

        elif choice == "5":
            prev_song = playlist.play_previous()
            if prev_song:
                print(f"Playing previous: {prev_song}")
                history.push(prev_song)
            else:
                print("No previous song!")

        elif choice == "6":
            print("\n--- Playlist ---")
            playlist.show()

        elif choice == "7":
            shuffle_playlist(playlist)
            print("Playlist shuffled!")

        elif choice == "8":
            print("\n--- Add Song to Play Queue ---")
            for i, song in enumerate(song_library, 1):
                print(f"{i}. {song}")
            song_choice = int(input("Select song number: ")) - 1
            play_queue.add(song_library[song_choice])
            print(f"Added '{song_library[song_choice].title}' to queue.")

        elif choice == "9":
            print("\n--- Party Mode: Upvote a Song ---")
            for i, song in enumerate(song_library, 1):
                print(f"{i}. {song}")
            song_choice = int(input("Select song number to upvote: ")) - 1
            song_library[song_choice].upvotes += 1
            play_queue.add_priority(song_library[song_choice])
            print(f"Upvoted '{song_library[song_choice].title}' and added to party queue!")

        elif choice == "10":
            history.show()

        elif choice == "0":
            print("Exiting Music Playlist Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
