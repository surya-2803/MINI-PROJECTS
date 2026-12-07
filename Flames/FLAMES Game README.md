<p align="center">
  <img src="[https://share.google/rehzbwd1qqogmevci](https://www.google.com/imgres?imgurl=https://m.media-amazon.com/images/M/MV5BYTNiOTQxYWYtMTU1ZC00Zjc3LTgxYWQtZDBkNThhZjY1ZGNhXkEyXkFqcGc@._V1_QL75_UX388_.jpg&tbnid=NNdlMbp6cpKYDM&vet=1&imgrefurl=https://www.imdb.com/title/tt7927936/mediaindex/&docid=5ETnFxlWscyqyM&w=388&h=218&hl=en-GB&source=sh/x/im/m1/4&kgs=11e9bf9a30f1f920&shem=epsd1,nisbtsa2,nisbtsal,rimspwouoe&utm_source=epsd1,nisbtsa2,nisbtsal,rimspwouoe,sh/x/im/m1/4#sv=CAMSZBoyKhBlLTg5YVl2Ukt2eF9pX1BNMg44OWFZdlJLdnhfaV9QTToOR0EzM3hXREpocmNJdE0gBCokCg5OTmRsTWJwNmNwS1lETRIQZS04OWFZdlJLdnhfaV9QTRgAMAFKBAgBEAIYByCphrzvCEoIEAIYASACKAE)" alt="FLAMES Game Banner" width="650" />
</p>

<h1 align="center">FLAMES</h1>

<p align="center">
  A classic pen-and-paper relationship compatibility game implemented in Python.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" alt="Python 3.x" />
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License" />
  <img src="https://img.shields.io/badge/Interface-CLI-lightgrey" alt="CLI Interface" />
</p>

---

## Table of Contents
- [About the Game](#about-the-game)
- [How It Works](#how-it-works)
- [Getting Started](#getting-started)
- [Example Run](#example-run)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)

---

## About the Game

**FLAMES** is a popular childhood word game used to predict the relationship between two people based on the letters in their names. Each letter in **FLAMES** stands for a relationship outcome:

| Letter | Meaning |
| :--- | :--- |
| **F** | Friends |
| **L** | Lovers |
| **A** | Affectionate |
| **M** | Marriage |
| **E** | Enemies |
| **S** | Siblings |

---

## How It Works

1. **Input Names:** Enter two single-word names (spaces are not allowed).
2. **Cancel Common Letters:** Matching characters between both names are removed one-for-one.
3. **Count Remaining Letters:** The total number of leftover characters is calculated.
4. **Elimination Loop:** Starting from `F`, the script counts through `F-L-A-M-E-S` using the remaining letter count and eliminates the letter it lands on, repeating until only one letter remains.

---

## Getting Started

### Prerequisites
* Python 3.6 or higher

### Run the Script
1. Clone the repository or download `flames.py`:
   ```bash
   git clone https://github.com/your-username/flames.git
   cd flames
   ```
2. Run the program:
   ```bash
   python flames.py
   ```

---

## Example Run

```text
Type yes to try FLAMES or no to exit: yes
Enter the first name (without any space) : alex
Enter the second name (without any space) : sam
['l', 'e', 'x', 's', 'm'] Letters= 5
The realtionship is E: Enemies

Type yes to try FLAMES or no to exit: no
Thank You for your Time
```

---

## Project Structure

```text
flames/
├── flames.py        # Main CLI game script
└── README.md        # Project documentation
```

---

## Contributing

Contributions are welcome! Feel free to fork the repository and submit a pull request for improvements such as:
* Supporting full names with spaces
* Fixing minor output typos (e.g., `realtionship` → `relationship`)
* Adding a GUI or web interface

---

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
