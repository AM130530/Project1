speed_limit = 67
fine_per_km = 6.7

print("       SPEED RADAR")

while True:
    speed = int(input("Enter vehicle speed (0 to stop): "))

    if speed == 0:
        print("Radar turned off.")
        break

    elif speed < 0:
        print("How r u going to move? Try again.")

    elif speed <= speed_limit:
        print("Normal speed. Plz Drive safely!")
        print("No fine.")

    else:
        excess_speed = speed - speed_limit
        fine = excess_speed * fine_per_km

        print("WARNING! ABOVE SPEED LIMIT!")
        print("You will be fined!")
        print("You were driving", excess_speed, "km/h over the limit.")
        print("Your fine is:", fine, "euros.")

