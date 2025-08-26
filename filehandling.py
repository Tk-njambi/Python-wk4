def modify_text(text):
    # Example modification: convert text to uppercase
    return text.upper()

def main():
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
        return
    except IOError:
        print(f"Error: Cannot read file '{filename}'.")
        return

    modified_content = modify_text(content)

    try:
        with open("newfile.pdf", 'w', encoding='utf-8') as outfile:
            outfile.write(modified_content)
        print("Modified content written to 'newfile.pdf'.")
    except IOError:
        print("Error: Could not write to 'newfile.pdf'.")

if __name__ == "__main__":
    main()
