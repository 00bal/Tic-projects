# Smart Food Suggestion App 🍳

# Step 1: Store recipes
recipes = {
    "fried rice": ["rice", "egg", "oil", "carrot", "pepper"],
    "pancakes": ["flour", "egg", "milk", "sugar", "oil"],
    "scrambled eggs": ["egg", "salt", "oil"],
    "noodles": ["noodles", "egg", "pepper", "oil"],
    "yam porridge": ["yam", "oil", "pepper", "salt", "onion"],
    "omelette": ["egg", "onion", "pepper", "salt", "oil"]
}

# Step 2: Get ingredients from user
user_input = input("Enter the ingredients you have (comma-separated): ").lower()
user_ingredients = [item.strip() for item in user_input.split(",")]
min_match = int(input("Enter the minimum % match you want (e.g. 50): "))


# Step 3: Compare with recipes
results = []

for recipe, ingredients in recipes.items():
    # Count how many ingredients match
    have = [i for i in ingredients if i in user_ingredients]
    missing = [i for i in ingredients if i not in user_ingredients]

    percent = (len(have) / len(ingredients)) * 100

    results.append({
        "recipe": recipe,
        "percent": percent,
        "have": have,
        "missing": missing
    })

# Step 4: Sort recipes by percentage (most complete first)
results.sort(key=lambda x: x["percent"], reverse=True)

# Step 5: Display results
print("\n🍽️ Here are some foods you can make:\n")

for r in results:
    if r["percent"] >= min_match:  # Show only recipes you can partly make
        print(f"🍴 {r['recipe'].title()}")
        print(f"✅ You have: {', '.join(r['have']) if r['have'] else 'None'}")
        print(f"❌ Missing: {', '.join(r['missing']) if r['missing'] else 'None'}")
        print(f"📊 Match: {r['percent']:.0f}% ingredients available\n")


if r["percent"] < min_match:
        print("Sorry but theres no food available with the given paramaters")
 