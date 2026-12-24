day = 4

match day:
    case 1 | 2 | 3 | 4 | 5:
        print("It's a weekday")
    case 6 | 7:
        print("It's a weekend")
    case _:
        print("Invalid day")