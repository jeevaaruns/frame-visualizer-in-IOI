
def LinearRecursion(n):

    if n == 0:
        print("BaseCase Reached")
        return

    print("Calling LinearRecursion(", n, ")")
    LinearRecursion(n - 1)
    print("Returning LinearRecursion(", n, ")")


def TailRecursion(n):

    if n == 0:
        print("BaseCase Reached")
        return

    print("Processing(", n, ")")
    TailRecursion(n - 1)


def HeadRecursion(n):

    if n == 0:
        print("BaseCase Reached")
        return

    HeadRecursion(n - 1)
    print("Returning (", n, ")")


def IncreaseRecursion(n):

    if n == 0:
        print("BaseCase Reached")
        return

    print("Increasing(", n, ")")
    IncreaseRecursion(n - 1)
    print("Decreasing(", n, ")")


def TreeRecursion(n):

    if n == 0:
        print("BaseCase Reached")
        return

    print("Processing(", n, ")")
    TreeRecursion(n - 1)
    TreeRecursion(n - 1)
    print("Returning(", n, ")")


n = int(input("Enter n: "))

print("\n--- Linear Recursion ---")
LinearRecursion(n)

print("\n--- Tail Recursion ---")
TailRecursion(n)

print("\n--- Head Recursion ---")
HeadRecursion(n)

print("\n--- Increase Recursion ---")
IncreaseRecursion(n)

print("\n--- Tree Recursion ---")
TreeRecursion(n)
