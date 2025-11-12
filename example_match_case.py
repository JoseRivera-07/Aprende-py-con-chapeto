status = "on"

match status:
    case "enable":
        print("The sistem is a on")
    case "disable":
        print("The sistem is a off")
    case _:
        print("Error")