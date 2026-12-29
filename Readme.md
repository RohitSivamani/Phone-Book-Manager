Phone Book Manager

A Python-based Command-Line Interface (CLI) contact management application featuring fuzzy string search powered by RapidFuzz. It enables fast, typo-tolerant lookups, automatic name normalization, duplicate detection, and contact merging through a clean interactive menu.

Features

Interactive CLI Menu: Manage all contact operations directly from the terminal using a simple menu loop (1–7).

Add Contacts with Validation: Validates 10-digit phone numbers and checks for duplicate entries using normalized names before saving.

Smart Multi-Tier Search (by Name or Number):

Exact Match lookup for instant results.

Normalized Match (ignores punctuation, extra spaces, and case sensitivity).

Word Splitting match to find contacts by partial names.

Fuzzy String Matching via RapidFuzz (process.extract, threshold ≥ 65) with interactive disambiguation when multiple similar matches are found.

Update Contacts: Modify a contact's name or number by searching with either their existing name or phone number.

Delete Contacts: Remove contacts accurately using normalized exact matching, fuzzy matching with confirmation prompts, or phone number lookup.

Duplicate Detection & Merging: Identifies contacts sharing the same phone number (Merge_Contacts() and automatic checks in Display_All()) and lets you choose which entry to keep.

Tech Stack

Language: Python 3.x (string standard library)

External Library: RapidFuzz (for fuzzy string matching)

Interface: Command-Line Interface (CLI)

Project Structure

Phone-Book-Manager/
├── Phone book Manager.py    # Main script containing Phone_book_Manager class & CLI menu
└── README.md                # Project documentation


How to Run

1. Clone the Repository

git clone https://github.com/RohitSivamani/Phone-Book-Manager.git
cd Phone-Book-Manager


2. Install the Required Dependency

pip install rapidfuzz


3. Run the Application

python "Phone book Manager.py"


Follow the on-screen menu options (1–7) to add, search, update, delete, merge, or display contacts.

Future Enhancements

Add persistent local storage using JSON or SQLite so contacts are saved between sessions.

Support international phone number formats and contact grouping (Family, Work, Friends).

Export saved contacts to CSV or vCard (.vcf) format.

Author

Dadi Rohith Sivamani Kumar

GitHub: @RohitSivamani

LinkedIn: Rohith Sivamani Kumar Dadi