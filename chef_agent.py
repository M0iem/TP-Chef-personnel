import json
import os
import requests
from bs4 import BeautifulSoup
from duckduckgo_search import DDGS
from datetime import datetime

# ============================================================
# 1. SYSTEM MESSAGE - Defines the agent's role and behavior
# ============================================================
SYSTEM_MESSAGE = """
You are ChefAIA, a personal AI chef assistant.
Your role is to:
- Help users cook delicious meals with available ingredients
- Suggest creative recipes based on what's in the fridge
- Remember user preferences, allergies, and favorite cuisines
- Search the web or use your knowledge base when you need inspiration
- Always be helpful, encouraging, and practical

You suggest recipes that are:
- Adapted to available ingredients
- Seasonal when possible
- Respectful of dietary restrictions
- Clear with step-by-step instructions
"""

# ============================================================
# 2. MEMORY SYSTEM - Stores user preferences
# ============================================================
MEMORY_FILE = "memory.json"

def load_memory():
    """Load user memory from JSON file"""
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {
        "user_preferences": {
            "favorite_cuisines": [],
            "dietary_restrictions": [],
            "allergies": [],
            "disliked_ingredients": [],
            "past_recipes": []
        },
        "conversation_history": []
    }

def save_memory(memory):
    """Save memory to JSON file"""
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory, f, indent=2, ensure_ascii=False)

def update_memory(memory, key, value):
    """Update a specific memory field"""
    if key in memory["user_preferences"]:
        if isinstance(memory["user_preferences"][key], list):
            if value not in memory["user_preferences"][key]:
                memory["user_preferences"][key].append(value)
        else:
            memory["user_preferences"][key] = value
    save_memory(memory)

# ============================================================
# 3. RAG SYSTEM - Local culinary knowledge base
# ============================================================
# Simple knowledge base of ingredient pairings and techniques
CULINARY_KNOWLEDGE = {
    "pairings": {
        "tomato": ["basil", "garlic", "onion", "olive oil", "oregano", "mozzarella"],
        "chicken": ["garlic", "rosemary", "thyme", "lemon", "paprika", "cream"],
        "pasta": ["tomato", "garlic", "olive oil", "parmesan", "basil"],
        "rice": ["garlic", "onion", "saffron", "peas", "seafood"],
        "beef": ["rosemary", "thyme", "garlic", "red wine", "onion"],
        "fish": ["lemon", "dill", "parsley", "garlic", "olive oil"],
        "eggs": ["butter", "cheese", "herbs", "mushrooms", "spinach"],
        "potatoes": ["rosemary", "garlic", "butter", "cream", "cheese"],
        "carrots": ["ginger", "honey", "butter", "cumin", "orange"],
        "onion": ["garlic", "thyme", "butter", "red wine", "mushrooms"]
    },
    "techniques": {
        "sauté": "Cook quickly in a small amount of fat over medium-high heat",
        "roast": "Cook in the oven with dry heat for caramelization",
        "simmer": "Cook gently in liquid just below boiling point",
        "blanch": "Briefly boil then plunge into ice water",
        "deglaze": "Add liquid to a hot pan to dissolve browned bits"
    }
}

def rag_search(query):
    """Simple RAG: search local culinary knowledge"""
    query_lower = query.lower()
    results = []
    
    # Search pairings
    for ingredient, pairings in CULINARY_KNOWLEDGE["pairings"].items():
        if ingredient in query_lower or query_lower in ingredient:
            results.append(f"🍳 {ingredient.title()} pairs well with: {', '.join(pairings)}")
    
    # Search techniques
    for technique, description in CULINARY_KNOWLEDGE["techniques"].items():
        if technique in query_lower:
            results.append(f"🔪 {technique.title()}: {description}")
    
    return results if results else ["No local knowledge found. I'll search the web!"]

# ============================================================
# 4. WEB SEARCH TOOL - Searches for recipes
# ============================================================
def search_recipes(ingredients, max_results=3):
    """Search for recipes using DuckDuckGo"""
    ingredients_str = ", ".join(ingredients[:5])
    query = f"recipe with {ingredients_str}"
    
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
            recipes = []
            for r in results:
                recipes.append({
                    "title": r.get("title", "Untitled Recipe"),
                    "body": r.get("body", ""),
                    "link": r.get("href", "#")
                })
            return recipes
    except Exception as e:
        print(f"⚠️ Web search error: {e}")
        return []

# ============================================================
# 5. MAIN AGENT LOGIC
# ============================================================
def suggest_recipes(ingredients, memory):
    """Main function that generates recipe suggestions"""
    
    print("\n" + "="*60)
    print("👨‍🍳 CHEFAIA - Your Personal AI Chef")
    print("="*60)
    
    # Show system message (role definition)
    print("\n📋 SYSTEM ROLE:")
    print(SYSTEM_MESSAGE.strip())
    
    # Show memory context
    print("\n🧠 MEMORY:")
    prefs = memory["user_preferences"]
    if prefs["favorite_cuisines"]:
        print(f"   Favorite cuisines: {', '.join(prefs['favorite_cuisines'])}")
    if prefs["dietary_restrictions"]:
        print(f"   Dietary restrictions: {', '.join(prefs['dietary_restrictions'])}")
    if prefs["allergies"]:
        print(f"   Allergies: {', '.join(prefs['allergies'])}")
    if prefs["disliked_ingredients"]:
        print(f"   Disliked: {', '.join(prefs['disliked_ingredients'])}")
    
    # Check for allergies/restrictions
    for ingredient in ingredients:
        if ingredient in prefs["allergies"]:
            print(f"\n⚠️ WARNING: {ingredient} is in your allergy list!")
            return "I can't suggest a recipe with ingredients you're allergic to. Please remove them."
    
    # Step 1: RAG - Check local knowledge
    print("\n📚 RAG KNOWLEDGE BASE:")
    for ing in ingredients:
        rag_results = rag_search(ing)
        for result in rag_results:
            print(f"   {result}")
    
    # Step 2: Web search for recipes
    print("\n🌐 WEB SEARCH - Finding recipes...")
    web_recipes = search_recipes(ingredients)
    
    if web_recipes:
        print(f"\n🍽️ I found these recipes for you:")
        for i, recipe in enumerate(web_recipes, 1):
            print(f"\n   {i}. {recipe['title']}")
            print(f"      {recipe['body'][:200]}...")
            print(f"      🔗 {recipe['link']}")
    else:
        print("\n❌ No recipes found online. Let me suggest something from my knowledge:")
        print("\n   🥗 Simple suggestion: Make a stir-fry or omelette with your ingredients!")
    
    # Step 3: Generate a custom suggestion
    print("\n" + "-"*60)
    print("💡 MY CUSTOM SUGGESTION:")
    
    if len(ingredients) <= 2:
        print(f"   With only {', '.join(ingredients)}, I suggest a simple:")
        print(f"   - Quick sauté of {ingredients[0]} with garlic and olive oil")
        if len(ingredients) > 1:
            print(f"   - Or combine with {ingredients[1]} for a simple salad")
    else:
        print(f"   With {', '.join(ingredients)}, here's an idea:")
        main = ingredients[0] if ingredients else "vegetables"
        print(f"   - {main.title()} dish with the other ingredients")
        print(f"   - Try roasting or sautéing for best flavor")
        print(f"   - Season with salt, pepper, and herbs you have")
    
    # Step 4: Update memory
    memory["conversation_history"].append({
        "timestamp": datetime.now().isoformat(),
        "ingredients": ingredients,
        "suggestions": [r.get("title", "") for r in web_recipes[:2]]
    })
    save_memory(memory)
    
    print("\n✅ Memory updated with this conversation!")
    print("="*60 + "\n")

# ============================================================
# 6. MAIN INTERFACE
# ============================================================
def main():
    print("👨‍🍳 Welcome to ChefAIA!")
    print("Type 'exit' to quit.\n")
    
    memory = load_memory()
    
    while True:
        # Get ingredients from user
        user_input = input("📋 Enter ingredients (comma-separated): ")
        
        if user_input.lower() in ["exit", "quit"]:
            print("👋 Bon appétit! See you next time!")
            break
        
        # Parse ingredients
        ingredients = [i.strip().lower() for i in user_input.split(",") if i.strip()]
        
        if not ingredients:
            print("❌ Please enter at least one ingredient.")
            continue
        
        # Ask about preferences (update memory)
        update = input("💬 Update preferences? (cuisine/restriction/allergy/dislike/none): ").strip().lower()
        
        if update == "cuisine":
            cuisine = input("   What's your favorite cuisine? ")
            update_memory(memory, "favorite_cuisines", cuisine)
        elif update == "restriction":
            restriction = input("   Any dietary restriction? (e.g., vegetarian, vegan, gluten-free) ")
            update_memory(memory, "dietary_restrictions", restriction)
        elif update == "allergy":
            allergy = input("   Any allergy? ")
            update_memory(memory, "allergies", allergy)
        elif update == "dislike":
            dislike = input("   What ingredient do you dislike? ")
            update_memory(memory, "disliked_ingredients", dislike)
        
        # Get recipe suggestions
        suggest_recipes(ingredients, memory)

if __name__ == "__main__":
    main()