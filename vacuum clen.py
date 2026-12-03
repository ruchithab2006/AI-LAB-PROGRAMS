
def vacuum_cleaner():
    rooms = {
        "A": "Dirty",
        "B": "Dirty"
    }

    current_location = "A"

    print("VACUUM CLEANER AGENT")

    while "Dirty" in rooms.values():

        print("\nCurrent Location:", current_location)
        print("Room Status:", rooms)

        if rooms[current_location] == "Dirty":
            print("Room is Dirty. Cleaning...")
            rooms[current_location] = "Clean"
            print("Room cleaned successfully!")

        else:
            print("Room is already Clean.")

        if current_location == "A":
            current_location = "B"
        else:
            current_location = "A"

    print("\nAll rooms are Clean!")
    print("Final Room Status:", rooms)


vacuum_cleaner()
