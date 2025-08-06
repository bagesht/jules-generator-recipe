from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

# Get the absolute path to the directory containing this script
script_dir = os.path.dirname(os.path.abspath(__file__))
# Construct the absolute path to recipes.json
recipes_path = os.path.join(script_dir, 'recipes.json')

@app.route('/api/recipes', methods=['GET'])
def get_recipes():
    ingredients = request.args.getlist('ingredients')

    with open(recipes_path) as f:
        recipes = json.load(f)

    if not ingredients:
        return jsonify(recipes)

    matched_recipes = []
    for recipe in recipes:
        if all(ingredient in recipe['ingredients'] for ingredient in ingredients):
            matched_recipes.append(recipe)

    return jsonify(matched_recipes)

if __name__ == '__main__':
    app.run(debug=True)
