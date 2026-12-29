import json
import os
from rapidfuzz import fuzz, process
import string

DATA_FILE = "contacts.json"


class Phone_book_Manager:
    def __init__(self):
        self.contacts = self.load_contacts()

    def load_contacts(self):
        if not os.path.exists(DATA_FILE):
            return {}
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return {}

    def save_contacts(self):
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(self.contacts, file, indent=4)

    def normalize(self, name):
        translator = str.maketrans(string.punctuation, ' ' * len(string.punctuation))
        return ' '.join(name.translate(translator).split()).lower()

    def Add_Contacts(self):
        name = input("Enter name: ")
        while True:
            number = input("Enter number: ")
            if len(number) == 10 and number.isdigit():
                break
            else:
                print("Enter valid 10-digit number")

        normalize_name = self.normalize(name)
        normalize_items = [(self.normalize(key), value) for key, value in self.contacts.items()]
        if (normalize_name, number) in normalize_items:
            print("The contact already existed")
            return False
        else:
            self.contacts[name] = number
            self.save_contacts()
            print("The contact added succesfully")
            return True

    def Search_Contacts(self, name=None, number=None):
        if not name and not number:
            print("Please provide either name or number to search contact")
            return False
        if name:
            if name in self.contacts.keys():
                print("From exact match:")
                print(f"{name} - {self.contacts[name]}")
                return

            normalize_name = self.normalize(name)
            normalize_key = {self.normalize(key): (key) for key, values in self.contacts.items()}
            # normalizing exact match
            if normalize_name in normalize_key:
                print("From normalizing match:")
                print(f"{normalize_key[normalize_name]} - {self.contacts[normalize_key[normalize_name]]}")
                return

            for normalize, original in normalize_key.items():
                if normalize_name in normalize.split():
                    print("From word splitting:")
                    print(f"{original} - {self.contacts[original]}")
                    return

            score = process.extract(normalize_name, normalize_key.keys(), limit=5)
            if score and len(score) >= 2 and score[0][1] >= 65 and score[1][1] >= 65:
                first_match = score[0][0]
                second_match = score[1][0]
                print(f"Multiple matches found - {score[:2]}")
                print(f"Did you mean {normalize_key[first_match]} or {normalize_key[second_match]}, type exact Name or others for relevant names:")
                choice = input(f"Enter {normalize_key[first_match]} or {normalize_key[second_match]} or others:")
                normalize_choice = self.normalize(choice)
                if normalize_choice == first_match:
                    print(f"{normalize_key[first_match]} - {self.contacts[normalize_key[first_match]]}")
                    return True
                elif normalize_choice == second_match:
                    print(f"{normalize_key[second_match]} - {self.contacts[normalize_key[second_match]]}")
                    return True
                elif normalize_choice == "others":
                    print("Other names:")
                    for i, s in enumerate(score[2:]):
                        print(f"{i+1}: {s}")
                else:
                    print("Please try with correct name")
                    return False
            elif score and score[0][1] >= 65:
                best_match = score[0][0]
                print(f"{normalize_key[best_match]} - {self.contacts[normalize_key[best_match]]}")
                return True
            else:
                print(f"{name} Contact not found, try using correct name")
                return False

        if number:
            number_key = {}
            for name, nums in self.contacts.items():
                if nums in number_key.keys():
                    number_key[nums].append(name)
                else:
                    number_key[nums] = [name]

            if number in number_key.keys():
                if len(number_key[number]) > 1:
                    print(f"Multiple matches found : {number} - {number_key[number]}")
                    user_choice = input("Enter exact name or, 'no' for cancel: ")
                    if user_choice in number_key[number]:
                        print(f"{user_choice} - {number}")
                    elif user_choice.lower() == "no":
                        print("search cancelled")
                    else:
                        print("No matches in multiple names")
                else:
                    print(f"{number_key[number][0]} - {number}")
            else:
                print("No number to search")

    def Delete_Contacts(self, name=None, number=None):
        if not name and not number:
            print("Please provide either name or number to delete contacts")
        if name:
            normalize_name = self.normalize(name)
            normalize_key = {self.normalize(key): key for key, values in self.contacts.items()}
            if normalize_name in normalize_key:
                del self.contacts[normalize_key[normalize_name]]
                self.save_contacts()
                print("The contact deleted succesfully using normalize exact match")
                return True

            else:
                score = process.extract(normalize_name, normalize_key.keys(), limit=5)
                if score and len(score) >= 2 and score[0][1] >= 65 and score[1][1] >= 65:
                    print(f"multiple matches found: {score[0][0]} and {score[1][0]}")
                    print("Type which name want to delete:")
                    choice = input(f"Enter {score[0][0]} or {score[1][0]} :")
                    normalize_choice = self.normalize(choice)
                    if normalize_choice == score[0][0]:
                        del self.contacts[normalize_key[score[0][0]]]
                        self.save_contacts()
                        print("contact deleted succesfully using process.extract with multiple matches")
                        return True
                    elif normalize_choice == score[1][0]:
                        del self.contacts[normalize_key[score[1][0]]]
                        self.save_contacts()
                        print("contact deleted succesfully using process.extract with multiple matches")
                        return True
                    else:
                        print("Enter correct contact to delete:")
                        return False
                elif score and score[0][1] >= 65:
                    print(f"Contact to be deleted {normalize_key[score[0][0]]}")
                    choice = input("Enter yes for delete no for cancel :")
                    normalize_choice = self.normalize(choice)
                    if normalize_choice == "yes":
                        del self.contacts[normalize_key[score[0][0]]]
                        self.save_contacts()
                        print("contact deleted using process.extract with exact match")
                        return True
                    elif normalize_choice == "no":
                        print(f"The {normalize_key[score[0][0]]} contact not deleted")
                        return False
                else:
                    print(f"The contact {name} not matched to delete")
                    return False
        if number:
            for key, value in list(self.contacts.items()):
                if number == value:
                    del self.contacts[key]
                    self.save_contacts()
                    print("The contact deleted with number succesfully")
                    return True
            print("contact not found to delete")
            return False

    def Merge_Contacts(self):
        number_counts = {}
        for name, number in self.contacts.items():
            if number in number_counts:
                number_counts[number].append(name)
            else:
                number_counts[number] = [name]
        duplicates = {num: names for num, names in number_counts.items() if len(names) > 1}

        if duplicates:
            print("Duplicate numbers found:", duplicates)
            print("If you want to merge type(yes/no)")
            choice = input("Enter (yes/no):")
            if choice.lower() == "yes":
                for number, names in duplicates.items():
                    for i, name in enumerate(names):
                        print(f"{i+1}. {name} - {number}")
                keep = {}
                for number, names in duplicates.items():
                    while True:
                        try:
                            index = int(input(f"Enter index number which contacts want to keep {number} in-")) - 1
                            if index < 0 or index >= len(names):
                                print("Please enter correct index")
                            else:
                                break
                        except ValueError:
                            print("Invalid input, please enter valid index")
                    keep[number] = names[index]
                for name in names:
                    if name != keep[number]:
                        del self.contacts[name]
                self.save_contacts()
                print("Duplicate Contacts merged successfully")
            else:
                print("Contacts not merged")
        else:
            print("No duplicates")
        print()
        print(self.contacts)

    def Update_Contacts(self, name=None, number=None):
        if not name and not number:
            print("Please provide either name or number to update contact")
        if name:
            normalize_name = self.normalize(name)
            normalize_key = {self.normalize(key): key for key, values in self.contacts.items()}
            if normalize_name in normalize_key.keys():
                print(f"Updating contact list with {name}")
                print("Want to update either name or number")
                choice = input("Enter name or number to update:")
                if choice.lower() == "name":
                    new_name = input("Enter New name:")
                    normalize_new_name = self.normalize(new_name)
                    if not normalize_new_name.replace(' ', '').isalpha():
                        print("Invalid input, please type letters")
                        return False
                    elif normalize_new_name in normalize_key.keys():
                        print(f"Name {new_name} already exists")
                        return False
                    else:
                        value = self.contacts[normalize_key[normalize_name]]
                        del self.contacts[normalize_key[normalize_name]]
                        self.contacts[new_name] = value
                        self.save_contacts()
                        print("After updating name")
                        print(self.contacts)
                        return True
                elif choice.lower() == "number":
                    new_number = input("Enter New number:")

                    self.contacts[normalize_key[normalize_name]] = new_number
                    self.save_contacts()
                    print("After updating number")
                    print(self.contacts)
                    return True
                else:
                    print("invalid name or number to update contact")
                    return False
            else:
                print(f"{name} name not matched to update")
                return False

        elif number:
            if number in self.contacts.values():
                for key, value in self.contacts.items():
                    if number == value:
                        print(f"Updating contact with {number}")
                        print("Want to update name or number:")
                        choice = input("Enter name or number to update:")
                        if choice.lower() == "name":
                            new_name = input("Enter New name :")
                            normalize_key = {self.normalize(key): key for key, values in self.contacts.items()}
                            normalize_new_name = self.normalize(new_name)
                            if not normalize_new_name.replace(' ', '').isalpha():
                                print("invalid input, please enter letters")
                                return False
                            elif normalize_new_name in normalize_key:
                                print(f"Name {new_name} already exists try with another name")
                                return False
                            else:
                                old_value = self.contacts[key]
                                del self.contacts[key]
                                self.contacts[new_name] = old_value
                                self.save_contacts()
                                print("After updating contact name using number")
                                print(self.contacts)
                                return True
                        elif choice.lower() == "number":
                            new_number = input("Enter New number:")
                            self.contacts[key] = new_number
                            self.save_contacts()
                            print("After updating contact number using number")
                            print(self.contacts)
                            return True
                        else:
                            print("invalid name or number to update contact")
                            return False
            else:
                print(f"The {number} not matched to update")
                return False

    def Display_All(self):
        has_duplicates = False
        for name, number in self.contacts.items():
            if list(self.contacts.values()).count(number) > 1:
                has_duplicates = True
                break
        if has_duplicates:
            print("Duplicate numbers found, Merge process initiated:")
            self.Merge_Contacts()
        else:
            print(self.contacts)


if __name__ == "__main__":
    phone_book = Phone_book_Manager()

    while True:
        print("\n--- PHONE BOOK MANAGER ---")
        print("1. Add Contact")
        print("2. Search Contact (by Name or Number)")
        print("3. Update Contact (by Name or Number)")
        print("4. Delete Contact (by Name or Number)")
        print("5. Merge Duplicate Contacts")
        print("6. Display All Contacts")
        print("7. Exit")

        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            phone_book.Add_Contacts()

        elif choice == "2":
            mode = input("Search by (name/number): ").strip().lower()
            if mode == "name":
                name = input("Enter name to search: ").strip()
                phone_book.Search_Contacts(name=name)
            elif mode == "number":
                number = input("Enter number to search: ").strip()
                phone_book.Search_Contacts(number=number)
            else:
                print("Invalid choice. Enter 'name' or 'number'.")

        elif choice == "3":
            mode = input("Update by (name/number): ").strip().lower()
            if mode == "name":
                name = input("Enter name to update: ").strip()
                phone_book.Update_Contacts(name=name)
            elif mode == "number":
                number = input("Enter number to update: ").strip()
                phone_book.Update_Contacts(number=number)
            else:
                print("Invalid choice. Enter 'name' or 'number'.")

        elif choice == "4":
            mode = input("Delete by (name/number): ").strip().lower()
            if mode == "name":
                name = input("Enter name to delete: ").strip()
                phone_book.Delete_Contacts(name=name)
            elif mode == "number":
                number = input("Enter number to delete: ").strip()
                phone_book.Delete_Contacts(number=number)
            else:
                print("Invalid choice. Enter 'name' or 'number'.")

        elif choice == "5":
            phone_book.Merge_Contacts()

        elif choice == "6":
            phone_book.Display_All()

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please select an option from 1 to 7.")
