def show_menu():
    print("\nMarkdown Generator")
    print("1. Add Heading")
    print("2. Add Bold Text")
    print("3. Add List Item")
    print("4. Save and Exit")

def get_choice():
    return input("Enter your choice: ")

def get_text():
    return input("Enter text: ")

def format_heading(text):
    return "# " + text + "\n"

def format_bold(text):
    return "**" + text + "**" + "\n"

def format_list(text):
    return "- " + text + "\n"

def save_to_file(content, filename="README.md"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

def main():
    content = ""
    while True:
        show_menu()
        choice = get_choice()

        if choice == "1":
            text = get_text()
            # Call a function to format the text as a heading and add it to content

        elif choice == "2":
            text = get_text()
            # Call a function to format the text as bold and add it to content

        elif choice == "3":
            text = get_text()
            # Call a function to format the text as a list item and add it to content

        elif choice == "4":
            # Call a function to save the content to a file
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.")
