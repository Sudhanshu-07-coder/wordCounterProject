# Define Function for Countin words..
def wordCounter(fileName):
    try:
        with open(fileName, 'r', encoding='utf-8') as openFile:
            text = openFile.read()
            words = text.split()
            return len(words)

    except FileNotFoundError:
        print("Error: The file was not found.Please Try Again...")
    except Exception as error:
        print("An unexpected error occurred:", error)


if __name__ == "__main__":
    filename = input("Enter the file path or name with extension: ")
    total_words = wordCounter(filename)

    if total_words is not None:
        print("Total number of words in the given file are:", total_words)

