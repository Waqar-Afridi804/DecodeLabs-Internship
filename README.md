# 🎯 Simple Recommendation System

A clean, beginner-friendly Python implementation of a **Preference-Based Recommendation System**. This application allows users to select their favorite genres or interests and uses mathematical set-similarity logic (Jaccard Similarity) to recommend relevant movies and books.

---

## 📁 Project Structure

As per the key project requirement, this entire project is contained within **exactly two files**:

```
project 3/
├── main.py      # Main Python application with dataset, logic, and CLI
└── README.md    # Complete documentation and user guide
```

---

## ✨ Features

- **Interactive Selection**: Pick favorite genres using simple numbered menus.
- **Set Similarity Logic**: Uses Jaccard Similarity algorithm to match user preferences against item tags.
- **Ranked Recommendations**: Items are sorted by match score percentage and rating.
- **Detailed Item Card**: Displays title, media type (Movie/Book), match percentage, star rating, genre tags, and description.
- **Zero External Dependencies**: Runs out-of-the-box using standard Python standard library.

---

## 🧠 How Recommendation Matching Logic Works

The recommendation engine calculates similarity using **Jaccard Similarity** (also known as Tag Overlap ratio):

$$ \text{Similarity Score} = \frac{|\text{User Preferences} \cap \text{Item Genres}|}{|\text{User Preferences} \cup \text{Item Genres}|} \times 100\% $$

### 💡 Step-by-Step Example:

Suppose the user selects:
- **User Preferences**: `{"Sci-Fi", "Space", "Adventure"}`

Now evaluate an item like **Interstellar**:
- **Interstellar Genres**: `{"Sci-Fi", "Space", "Drama", "Adventure"}`

1. **Intersection (Matching Genres)**:  
   `{"Sci-Fi", "Space", "Adventure"}` $\rightarrow$ **3 common genres**

2. **Union (All Unique Genres Combined)**:  
   `{"Sci-Fi", "Space", "Adventure", "Drama"}` $\rightarrow$ **4 unique genres**

3. **Match Score Calculation**:  
   $$\frac{3}{4} \times 100\% = 75.0\% \text{ match}$$

Items with higher match scores are ranked higher. If two items have equal match scores, they are sorted by their IMDb/Book rating.

---

## 🚀 How to Run

### Prerequisites
- Python 3.6 or higher installed on your computer.

### Execution Command
Open your terminal/command prompt in the `project 3` directory and run:

```bash
python main.py
```

---

## 💻 Sample Output Demo

```text
************************************************************
      WELCOME TO THE SIMPLE RECOMMENDATION SYSTEM
************************************************************
 Find movies and books tailored specifically to your interests!

==================================================
        SELECT YOUR FAVORITE GENRES / INTERESTS
==================================================
 [ 1] Action
 [ 2] Adventure
 [ 3] Comedy
 [ 4] Crime
 [ 5] Detective
 [ 6] Drama
 [ 7] Fantasy
 [ 8] Friendship
 [ 9] Magic
 [10] Mind-Bending
 [11] Mystery
 [12] Romance
 [13] Sci-Fi
 [14] Space
 [15] Superhero
 [16] Teen
 [17] Thriller
==================================================

Enter genre numbers separated by commas (e.g., 1, 3, 5):
 > 2, 13, 14

============================================================
                RECOMMENDED FOR YOU
============================================================
 Your Preferences: Adventure, Sci-Fi, Space
------------------------------------------------------------

 #1 | Interstellar (Movie)
    Match Score : 75.0% match
    Rating      : ⭐ 8.7 / 10
    Genres      : Adventure, Drama, Sci-Fi, Space
    Description : A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.

 #2 | Dune (Book)
    Match Score : 75.0% match
    Rating      : ⭐ 8.6 / 10
    Genres      : Adventure, Fantasy, Sci-Fi, Space
    Description : A young noble becomes embroiled in a struggle for control over the desert planet Arrakis and its precious spice.

 #3 | Inception (Movie)
    Match Score : 40.0% match
    Rating      : ⭐ 8.8 / 10
    Genres      : Action, Mind-Bending, Sci-Fi, Thriller
    Description : A thief who steals corporate secrets through dream-sharing technology is given the inverse task of planting an idea.
============================================================
```

---


