def main():
    def Add(dictionary):
        key = input("Enter name : ").strip().title()
        value = input("Enter number : ")
        dictionary[key] = value

    def Delete(dictionary):
        key = input("Enter name to delete : ").strip().title()

        if key in dictionary:
            del dictionary[key]

    def Search(dictionary):
        key = input("Enter key to search : ").strip().title()
        if key in dictionary:
            print(dictionary[key])
        else:
            print("Key is not in dictionary...")

    def print_Contacts(dictionary):
        sorted(dictionary)
        for diction in dictionary:
            print(f"{diction} = {dictionary[diction]}")


    contacts = {
        "Hassaan": "0324",
        "Subhan": "0345",
        "Hasnat": "0444",
        "Hashir": "0765",
        "Hajr": "0894"
    }

    while True:
        print("1. for ADDing contact.\n"
              "2. for Deleting contact.\n"
              "3. for Searching contact.\n"
              "4. for printing all contacts.\n"
              "5. for exit.")
        try:
            choice = int(input("Enter your Choice : "))
        except ValueError:
            print("Enter valid choice : ")

        match choice:
            case 1:
                Add(contacts)
            case 2:
                Delete(contacts)
            case 3:
                Search(contacts)
            case 4:
                print_Contacts(contacts)
            case 5:
                break

    

main()