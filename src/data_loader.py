import json
def load_products(path="data/products.json"):
    with open(path) as f:
        return json.load(f)
def to_documents(products):
    return [f"{p['name']} is {p['description']}. Ingredients: {p['ingredients']}. Nutrition: {p['nutrition']}" for p in products]
