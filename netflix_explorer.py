
import pandas as pd
import numpy as np

# Load Netflix dataset
df = pd.read_csv("../05_Dataset/netflix_titles.csv")

# Data Cleaning
df["director"] = df["director"].fillna("Not Listed")
df["cast"] = df["cast"].fillna("Not Listed")
df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Not Rated")

# Fix duration values incorrectly stored in rating
wrong_rating = df["rating"].str.contains(r"^\d+ min$", na=False)
df.loc[wrong_rating, "duration"] = df.loc[wrong_rating, "rating"]
df.loc[wrong_rating, "rating"] = "Not Rated"

df = df.dropna(subset=["date_added"])
df["date_added"] = pd.to_datetime(
    df["date_added"].str.strip(), errors="coerce"
)
df = df.dropna(subset=["date_added"])
df["year_added"] = df["date_added"].dt.year
df["duration"] = df["duration"].fillna("Unknown")


def count_content():
    print("\n--- Movies vs TV Shows ---")
    print(df["type"].value_counts())


def titles_each_year():
    print("\n--- Titles Added Each Year ---")
    print(df["year_added"].value_counts().sort_index())


def top_countries():
    print("\n--- Top 10 Countries ---")
    countries = df["country"].str.split(",").explode().str.strip()
    countries = countries[countries != "Unknown"]
    print(countries.value_counts().head(10))


def top_genres():
    print("\n--- Top 5 Genres ---")
    genres = df["listed_in"].str.split(",").explode().str.strip()
    print(genres.value_counts().head(5))


def rating_distribution():
    print("\n--- Rating Distribution ---")
    print(df["rating"].value_counts())


def release_years():
    print("\n--- Release Year Analysis ---")
    print("Oldest release:", df["release_year"].min())
    print("Newest release:", df["release_year"].max())


def search_titles():
    keyword = input("\nEnter a title keyword: ").strip()
    result = df[df["title"].str.contains(keyword, case=False, na=False)]

    if not result.empty:
        print(result[["title", "type", "release_year", "rating"]].to_string(index=False))
        print("Total matches:", len(result))
    else:
        print("No matching titles found.")


def content_by_year():
    year = input("\nEnter the year content was added: ")

    if year.isdigit():
        result = df[df["year_added"] == int(year)]
        print(result[["title", "type", "year_added"]].head(20).to_string(index=False))
        print("Total titles added:", len(result))
    else:
        print("Please enter a valid year.")


def unique_countries():
    countries = df["country"].str.split(",").explode().str.strip()
    countries = countries[countries != "Unknown"].dropna()

    print("\n--- Unique Countries ---")
    print("Total unique countries:", countries.nunique())


def release_statistics():
    years = df["release_year"].dropna()

    print("\n--- Release Year Statistics ---")
    print("Mean:", np.mean(years))
    print("Median:", np.median(years))
    print("Standard Deviation:", np.std(years))
    print("Minimum:", np.min(years))
    print("Maximum:", np.max(years))


# Interactive Menu
while True:
    print("\n========== NETFLIX CONTENT EXPLORER ==========")
    print("1. Count Movies vs TV Shows")
    print("2. Titles Added Each Year")
    print("3. Top 10 Content-Producing Countries")
    print("4. Top 5 Genres")
    print("5. Rating Distribution")
    print("6. Oldest and Newest Release Year")
    print("7. Search Titles by Keyword")
    print("8. Find Content Added in a Specific Year")
    print("9. Total Unique Countries")
    print("10. Release Year Statistics (NumPy)")
    print("0. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        count_content()
    elif choice == "2":
        titles_each_year()
    elif choice == "3":
        top_countries()
    elif choice == "4":
        top_genres()
    elif choice == "5":
        rating_distribution()
    elif choice == "6":
        release_years()
    elif choice == "7":
        search_titles()
    elif choice == "8":
        content_by_year()
    elif choice == "9":
        unique_countries()
    elif choice == "10":
        release_statistics()
    elif choice == "0":
        print("Thank you for using Netflix Content Explorer!")
        break
    else:
        print("Invalid choice. Please try again.")
