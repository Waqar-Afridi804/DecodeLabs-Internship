"""
Simple Recommendation System
--------------------------------
A beginner-friendly Python program that recommends items (Movies & Books)
based on user preferences (genres/interests) using set similarity logic.

Files in Project:
1. main.py - Complete source code with dataset and recommendation engine.
2. README.md - Documentation, instructions, and explanation.
"""

# ==========================================
# 1. DATASET OF ITEMS (Movies & Books)
# ==========================================
ITEMS_DATASET = [
    {
        "id": 1,
        "title": "Inception",
        "type": "Movie",
        "genres": {"Sci-Fi", "Action", "Thriller", "Mind-Bending"},
        "rating": 8.8,
        "description": "A thief who steals corporate secrets through dream-sharing technology is given the inverse task of planting an idea."
    },
    {
        "id": 2,
        "title": "Interstellar",
        "type": "Movie",
        "genres": {"Sci-Fi", "Drama", "Adventure", "Space"},
        "rating": 8.7,
        "description": "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival."
    },
    {
        "id": 3,
        "title": "The Dark Knight",
        "type": "Movie",
        "genres": {"Action", "Crime", "Drama", "Superhero"},
        "rating": 9.0,
        "description": "Batman faces his greatest challenge against the Joker, a criminal mastermind bent on causing chaos."
    },
    {
        "id": 4,
        "title": "Superbad",
        "type": "Movie",
        "genres": {"Comedy", "Teen", "Friendship"},
        "rating": 7.6,
        "description": "Two high school boys attempt to buy alcohol for a party, leading to a series of hilarious misadventures."
    },
    {
        "id": 5,
        "title": "The Hobbit",
        "type": "Book",
        "genres": {"Fantasy", "Adventure", "Magic"},
        "rating": 8.9,
        "description": "A reluctant Hobbit named Bilbo Baggins sets out on an epic quest to reclaim a lost kingdom from a dragon."
    },
    {
        "id": 6,
        "title": "Dune",
        "type": "Book",
        "genres": {"Sci-Fi", "Fantasy", "Adventure", "Space"},
        "rating": 8.6,
        "description": "A young noble becomes embroiled in a struggle for control over the desert planet Arrakis and its precious spice."
    },
    {
        "id": 7,
        "title": "Sherlock Holmes: A Study in Scarlet",
        "type": "Book",
        "genres": {"Mystery", "Crime", "Detective", "Thriller"},
        "rating": 8.2,
        "description": "The legendary detective Sherlock Holmes solves his very first case alongside Dr. John Watson."
    },
    {
        "id": 8,
        "title": "The Notebook",
        "type": "Movie",
        "genres": {"Romance", "Drama"},
        "rating": 7.8,
        "description": "A poor young man falls in love with a rich young woman, giving her a sense of freedom, but they are soon separated."
    },
    {
        "id": 9,
        "title": "Harry Potter and the Sorcerer's Stone",
        "type": "Book",
        "genres": {"Fantasy", "Magic", "Adventure", "Teen"},
        "rating": 8.7,
        "description": "An orphaned boy discovers he is a wizard and attends a magical school filled with mystery and danger."
    },
    {
        "id": 10,
        "title": "The Hangover",
        "type": "Movie",
        "genres": {"Comedy", "Friendship"},
        "rating": 7.7,
        "description": "Three buddies wake up from a bachelor party in Las Vegas with no memory of the previous night and the groom missing."
    }
]


# ==========================================
# 2. SIMILARITY LOGIC (Preference Matching)
# ==========================================
def calculate_similarity_score(user_preferences: set, item_genres: set) -> float:
    """
    Calculates similarity between user preferences and item genres.
    Uses Jaccard Similarity formula:
    Similarity = (Number of Matching Genres) / (Total Unique Genres in Combined Sets)
    
    Returns a score between 0.0 and 1.0 (or percentage).
    """
    if not user_preferences or not item_genres:
        return 0.0
    
    intersection = user_preferences.intersection(item_genres)  # Common genres
    union = user_preferences.union(item_genres)                # All unique genres
    
    similarity = len(intersection) / len(union)
    return round(similarity * 100, 1)  # Convert to percentage rounded to 1 decimal


def get_recommendations(user_preferences: set, top_n: int = 5) -> list:
    """
    Ranks items based on their similarity score to user preferences.
    """
    scored_items = []
    
    for item in ITEMS_DATASET:
        match_score = calculate_similarity_score(user_preferences, item["genres"])
        if match_score > 0:  # Only recommend items with at least one matching genre
            # Make a copy of item dict and add match_score
            item_copy = item.copy()
            item_copy["match_score"] = match_score
            scored_items.append(item_copy)
    
    # Sort items by match_score descending, then by item rating descending
    sorted_items = sorted(
        scored_items,
        key=lambda x: (x["match_score"], x["rating"]),
        reverse=True
    )
    
    return sorted_items[:top_n]


# ==========================================
# 3. HELPER FUNCTIONS FOR USER INTERFACE
# ==========================================
def get_all_available_genres() -> list:
    """Collects and returns a sorted list of all unique genres in the dataset."""
    all_genres = set()
    for item in ITEMS_DATASET:
        all_genres.update(item["genres"])
    return sorted(list(all_genres))


def display_genre_menu(all_genres: list):
    """Prints numbered list of available genres for easy user selection."""
    print("\n" + "=" * 50)
    print("        SELECT YOUR FAVORITE GENRES / INTERESTS")
    print("=" * 50)
    for index, genre in enumerate(all_genres, start=1):
        print(f" [{index:2d}] {genre}")
    print("=" * 50)


def display_recommendations(user_preferences: set, recommendations: list):
    """Formats and prints the top recommendations in a clean interface."""
    print("\n" + "=" * 60)
    print("                RECOMMENDED FOR YOU")
    print("=" * 60)
    print(f" Your Preferences: {', '.join(sorted(user_preferences))}")
    print("-" * 60)
    
    if not recommendations:
        print("\n No items matched your selected preferences. Try selecting more genres!")
        print("=" * 60)
        return

    for rank, item in enumerate(recommendations, start=1):
        print(f"\n #{rank} | {item['title']} ({item['type']})")
        print(f"    Match Score : {item['match_score']}% match")
        print(f"    Rating      : ⭐ {item['rating']} / 10")
        print(f"    Genres      : {', '.join(sorted(item['genres']))}")
        print(f"    Description : {item['description']}")
    
    print("=" * 60)


# ==========================================
# 4. MAIN PROGRAM EXECUTION
# ==========================================
def main():
    print("\n" + "*" * 60)
    print("      WELCOME TO THE SIMPLE RECOMMENDATION SYSTEM")
    print("*" * 60)
    print(" Find movies and books tailored specifically to your interests!")
    
    all_genres = get_all_available_genres()

    while True:
        display_genre_menu(all_genres)
        print("\nEnter genre numbers separated by commas (e.g., 1, 3, 5):")
        user_input = input(" > ").strip()

        if not user_input:
            print("\n [!] You didn't enter anything. Please try again.")
            continue

        # Parse user choices
        selected_genres = set()
        choices = user_input.split(",")
        
        for choice in choices:
            choice = choice.strip()
            if choice.isdigit():
                num = int(choice)
                if 1 <= num <= len(all_genres):
                    selected_genres.add(all_genres[num - 1])
        
        if not selected_genres:
            print("\n [!] Invalid selection. Please enter numbers corresponding to genres.")
            continue

        # Generate recommendations
        recommendations = get_recommendations(selected_genres, top_n=5)
        
        # Display recommendations
        display_recommendations(selected_genres, recommendations)

        # Ask to run again
        print("\nWould you like to try another preference search? (y/n):")
        again = input(" > ").strip().lower()
        if again != 'y':
            print("\nThank you for using the Recommendation System! Goodbye! 👋\n")
            break


if __name__ == "__main__":
    main()
