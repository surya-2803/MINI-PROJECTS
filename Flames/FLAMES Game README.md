# FLAMES Relationship Calculator

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen.svg)

A fun, interactive command-line Python script based on the classic childhood paper-and-pencil game **FLAMES**. Enter two names to discover the predicted relationship between them!

---

## Table of Contents
- [What is FLAMES?](#what-is-flames)
- [How It Works](#how-it-works)
- [Prerequisites](#prerequisites)
- [How to Run](#how-to-run)
- [Example Usage](#example-usage)
- [Notes & Limitations](#notes--limitations)
- [Contributing](#contributing)
- [License](#license)

---

## What is FLAMES?

**FLAMES** is a popular game used to determine the relationship status between two people based on the letters in their names. The acronym stands for:

* **F** - Friends
* **L** - Lovers
* **A** - Affectionate
* **M** - Marriage
* **E** - Enemies
* **S** - Siblings

## How It Works

1. **Input:** The program asks for two names (without spaces).
2. **Letter Cancellation:** It compares both names and removes all matching letters between them.
3. **Count:** It counts the total number of remaining unmatched letters.
4. **Elimination:** Using the count of remaining letters, it repeatedly cycles through the letters `F-L-A-M-E-S` and eliminates one letter at a time until only a single letter remains.
5. **Result:** The final remaining letter reveals the relationship outcome.

## Prerequisites

* **Python 3.x** installed on your system. No external libraries or dependencies are required.

## How to Run

1. Clone or download this repository, or save the code in a file named `flames.py`.
2. Open your terminal or command prompt.
3. Navigate to the directory where `flames.py` is located.
4. Run the script using the following command:

```bash
python flames.py
```

## Example Usage

```text
Type yes to try FLAMES or no to exit: yes
Enter the first name (without any space) : Romeo
Enter the second name (without any space) : Juliet
['r', 'm', 'o', 'j', 'u', 'l', 'i', 't'] Letters= 8
The realtionship is A: Affectionate

Type yes to try FLAMES or no to exit: no
Thank You for your Time
```

## Notes & Limitations

* **No Spaces Allowed:** Make sure to enter single names without spaces (e.g., `John` instead of `John Doe`), as the script will prompt you to try again if a space is detected.
* **Identical Names:** If both names contain the exact same letters (resulting in `0` remaining letters), the program will playfully notify you before defaulting to the last letter in the list (`S - Siblings`).
* *Disclaimer: This game is purely for entertainment purposes!*

## Contributing

Contributions, issues, and feature requests are welcome! Feel free to fork the repository and submit a pull request if you'd like to add features like full-name support or a GUI.

## License

This project is open-source and available under the [MIT License](https://opensource.org/licenses/MIT).