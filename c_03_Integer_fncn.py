from http.client import responses
def int_check():
    """" Checks users enter on integer more than / equal to 13 """

    error = "Please enter an integer more than / equal to 13."

    while True:
        try:
            game_goal = int(input("what is the game goal?" ))

            if game_goal < 13:
                print(error)
            else:
                return responses


        except ValueError:
            print(error)

