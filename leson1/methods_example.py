

def my_function(var_1: int | float,
                var_2=2) -> None:
    """
    :return:
    """
    print(f"\n Hello from a function\n "
          f"var_1={var_1}\n "
          f"var_2={var_2}\n")


def my_function_2(*args):
    print("Type:", type(args))
    print("First argument:", args[0])
    print("Second argument:", args[1])
    print("All arguments:", args)



def my_function_3(**kid):
    print(f"His last name is {kid["lname"]}"
          f"\n{kid["age"]}")


def countdown(n:int):
    """

    :param n:
    :return:
    """
    if n <= 0:
        print("Done!")
    else:
        print(n)
        countdown(n - 1)


if __name__ == "__main__":

    # var_1 = 4
    # VAR_2 = "sTAS"
    # my_function(var_1, VAR_2)
    # my_function_2(var_1, VAR_2)

    # my_function_3(fname="Tobias",
    #               lname="Refsnes",
    #               age=12)

    # countdown(n=3)


    # n * factorial(n - 1)
    # 5! -> 5 * 4 * 3 * 2 * 1
    pass