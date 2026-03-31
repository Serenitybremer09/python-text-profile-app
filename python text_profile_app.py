# ---------------------------------------------------------
# Name: Serenity Bremer
# Date: March 2026
# Assignment: Chapter 40 Text Profile App
# Description:
# This program demonstrates the use of Python string methods
# and an external Python package called "Rich" to format
# output in the terminal. The program asks the user to enter
# a sentence, processes the text in several ways, and displays
# metadata about the text such as character count and word count.
# ---------------------------------------------------------

# Importing components from the Rich library.
# Rich allows us to display formatted text, tables, and panels
# in the terminal to make the output look nicer.
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

# Creating a console object from the Rich library.
# This object is used to print formatted output to the terminal.
console = Console()


# ---------------------------------------------------------
# About Section Function
# ---------------------------------------------------------
# This function displays information about the program.
# It explains what the application demonstrates and its purpose.
def show_about():

    # Text describing the application
    about_text = (
        "Text Profile App\n"
        "This program demonstrates:\n"
        "- string methods\n"
        "- text metadata\n"
        "- an About menu\n"
        "- an external library from PyPI"
    )

    # Display the information inside a Rich Panel
    console.print(Panel(about_text, title="About", expand=False))


# ---------------------------------------------------------
# Metadata Section Function
# ---------------------------------------------------------
# This function creates a formatted table that shows
# various statistics and transformations of the user's text.
def show_metadata(original_text, cleaned_text):

    # Create a table object with a title
    table = Table(title="Text Metadata")

    # Add columns to the table
    table.add_column("Property")
    table.add_column("Value")

    # Add rows showing text information and transformations
    table.add_row("Original Text", original_text)
    table.add_row("Cleaned Text", cleaned_text)

    # Character count counts all characters in the cleaned text
    table.add_row("Character Count", str(len(cleaned_text)))

    # Word count splits the sentence into words and counts them
    table.add_row("Word Count", str(len(cleaned_text.split())))

    # Display different string transformations
    table.add_row("Uppercase", cleaned_text.upper())
    table.add_row("Lowercase", cleaned_text.lower())
    table.add_row("Title Case", cleaned_text.title())

    # Print the table to the console
    console.print(table)


# ---------------------------------------------------------
# Main Program Function
# ---------------------------------------------------------
# The main function controls the flow of the program.
# It gathers user input, performs text processing, and
# displays the results.
def main():

    # Display a welcome panel when the program starts
    console.print(Panel("Welcome to the Text Profile App", title="Main Menu", expand=False))

    # Ask the user to enter a sentence or phrase
    user_text = input("Enter a short sentence or phrase: ")

    # Remove extra whitespace from the beginning and end of the text
    cleaned_text = user_text.strip()

    # Replace the word "python" with "Python"
    replaced_text = cleaned_text.replace("python", "Python")

    # Display the results of various string methods
    console.print("\nUpdated Text Results")

    # Show stripped text (text without extra spaces)
    console.print("Stripped text:", cleaned_text)

    # Convert the text to uppercase
    console.print("Uppercase:", cleaned_text.upper())

    # Convert the text to lowercase
    console.print("Lowercase:", cleaned_text.lower())

    # Convert the text to title case
    console.print("Title Case:", cleaned_text.title())

    # Show the text after replacing the word python
    console.print("Replaced Text:", replaced_text)

    # Center the text within 40 characters using dashes
    console.print("Centered Text:", cleaned_text.center(40, "-"))

    # Call the metadata function to display the table
    show_metadata(user_text, cleaned_text)

    # Call the about function to show information about the program
    show_about()


# ---------------------------------------------------------
# Program Entry Point
# ---------------------------------------------------------
# This ensures the main() function only runs when the file
# is executed directly, not when it is imported as a module.
if __name__ == "__main__":
    main()
    