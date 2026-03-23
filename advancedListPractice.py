# Jeremías Branger
# 3/23/26
# More advanced list practice

def main():

    # This is a list containing 3 items, all strings
    animals = ["dog", "cat", "bird"]
    # This is a list containing 3 items, all ints
    nums = [7,2,99]


    # Indexed positions and slicing
    # We can pull out a single item from the list
    print(nums[0])
    # We can pull out from the right w negatives
    print(nums[-1])
    # We can pull multiple values at once using slicing
    print(nums[0:2])  # Pulls out 7 n 2 but not 99
    # What would this pull out
    print(animals[1:3])
    # We can emit positions sometimes
    # If i want to start at 0 I can omit the 0 like this
    print(nums[:2])  # Pulls out 7 n 2 but not 99
    print(nums[1:])

    print("\n")

    # in and not in operator
    # Will return True or False
    print(99 in nums)
    print(99 not in nums)
    print(8 not in nums)
    print(8 in nums)
    print("dog" in animals)
    print("dog" not in animals)
    print("Apple" in animals)
    print("Apple" not in animals)

    print("\n")

    # In will return True if item in list
    if 99 in nums:
        print("99 is almost 100")

    # Not in will return True if the item in list
    if "hamster" not in animals:
        print("A hamster is an animal too")


    print("\n")

    # This is an example of using a for loop to populate a list when need 3 things
    for i in range(3):
        animal = input("Please enter a type of animal that you like: ")
        if animal in animals:
            print("That animal is already in the list")
        else:
            print("Let's add that animal to the list!")
            animals.append(animal)
            print(animals)
    print("\n")

    animal = ""

    while animal not in animals:
        animal = input("Please enter a type of animal that you like: ")
        if animal in animals:
            print("That animal is already in the list")
            animal = ""
        else:
            print("Let's add that animal to the list!")
            animals.append(animal)

        print(animals)

    print("Bye")

    myName = "Jeremías"
    names = []


    for i in range(6):
        firstName = input("Please enter a first name: ")
        names.append(firstName)
        if firstName == myName:
            print("No way you guessed my name, CHEATER!")
        else:
            names.append(firstName)
    if myName not in names:
        print("Aw, you never guessed my name, I guess I'll put it in too though!")
        names.append(myName)
    print(sorted(names))

    favNum = 3
    guesses = []
    while favNum not in guesses:
        guess = int(input("Guess a number betweem 1-20: "))
        if guess in guesses:
            print("You already guessed this")
        else:
            guesses.append(guess)

    print(f"It took you {len(guesses)} guesses to guess my fav number!")
    print(guesses)


main()