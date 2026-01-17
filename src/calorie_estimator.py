"""
calorie_estimator.py

Estimates calorie content for recognized food items
based on average calories per standard serving.

Author: Abhisha
"""

# ----------------------------------------
# Average calories per serving (kcal)
# Source: USDA / NutritionData (approximate)
# ----------------------------------------

FOOD_CALORIES = {
      # Sweets & Desserts
    "adhirasam": 190,
    "anarsa": 180,
    "ariselu": 180,
    "bandar_laddu": 170,
    "basundi": 250,
    "chak_hao_kheer": 230,
    "cham_cham": 200,
    "chhena_kheer": 240,
    "chikki": 160,
    "dharwad_pedha": 180,
    "doodhpak": 260,
    "double_ka_meetha": 300,
    "gajar_ka_halwa": 280,
    "ghevar": 320,
    "gulab_jamun": 175,
    "imarti": 210,
    "jalebi": 250,
    "kajji_kaya": 190,
    "kakinada_khaja": 220,
    "kalakand": 180,
    "malapua": 260,
    "modak": 150,
    "mysore_pak": 180,
    "phirni": 220,
    "poornalu": 200,
    "qubani_ka_meetha": 210,
    "rabri": 260,
    "ras_malai": 230,
    "rasgulla": 125,
    "sandesh": 150,
    "shankarpali": 170,
    "shrikhand": 240,
    "sohan_halva": 260,
    "sohan_papdi": 190,
    "sutar_feni": 300,

    # Main Course & Snacks
    "aloo_gobi": 180,
    "aloo_matar": 190,
    "aloo_methi": 170,
    "aloo_shimla_mirch": 160,
    "aloo_tikki": 220,
    "bhatura": 300,
    "bhindi_masala": 180,
    "biryani": 350,
    "boondi": 150,
    "butter_chicken": 320,
    "chana_masala": 280,
    "chapati": 120,
    "chicken_razala": 330,
    "chicken_tikka": 280,
    "chicken_tikka_masala": 330,
    "daal_baati_churma": 450,
    "daal_puri": 260,
    "dal_makhani": 310,
    "dal_tadka": 250,
    "dum_aloo": 270,
    "gavvalu": 180,
    "kadhi_pakoda": 290,
    "kachori": 280,
    "kadai_paneer": 320,
    "karela_bharta": 160,
    "kofta": 300,
    "kuzhi_paniyaram": 180,
    "lassi": 180,
    "litti_chokha": 350,
    "maach_jhol": 280,
    "makki_di_roti_sarson_da_saag": 380,
    "mishti_doi": 220,
    "naan": 260,
    "navrattan_korma": 330,
    "palak_paneer": 280,
    "pithe": 200,
    "poha": 180,
    "sheer_korma": 260,
    "sheera": 240,
    "unni_appam": 190,
    "yangcha": 160,
    "apple_pie": 237,
    "baby_back_ribs": 296,
    "baklava": 334,
    "beef_carpaccio": 150,
    "beef_tartare": 180,
    "beet_salad": 120,
    "beignets": 262,
    "bibimbap": 550,
    "bread_pudding": 290,
    "breakfast_burrito": 305,
    "caesar_salad": 180,
    "cannoli": 216,
    "caprese_salad": 250,
    "carrot_cake": 326,
    "ceviche": 140,
    "cheese_plate": 400,
    "cheesecake": 321,
    "chicken_curry": 240,
    "chicken_quesadilla": 350,
    "chicken_wings": 430,
    "chocolate_cake": 371,
    "club_sandwich": 290,
    "crab_cakes": 280,
    "creme_brulee": 330,
    "croque_madame": 450,
    "cup_cakes": 305,
    "deviled_eggs": 155,
    "donuts": 260,
    "dumplings": 250,
    "edamame": 120,
    "eggs_benedict": 420,
    "escargots": 180,
    "falafel": 333,
    "filet_mignon": 278,
    "fish_and_chips": 585,
    "foie_gras": 462,
    "french_fries": 312,
    "french_onion_soup": 190,
    "fried_rice": 238,
    "frozen_yogurt": 159,
    "garlic_bread": 350,
    "gnocchi": 260,
    "greek_salad": 220,
    "grilled_cheese_sandwich": 392,
    "grilled_salmon": 367,
    "guacamole": 234,
    "gyoza": 200,
    "hamburger": 295,
    "hot_and_sour_soup": 91,
    "hot_dog": 290,
    "huevos_rancheros": 350,
    "hummus": 166,
    "ice_cream": 207,
    "lasagna": 336,
    "lobster_bisque": 290,
    "macaroni_and_cheese": 310,
    "miso_soup": 40,
    "mussels": 172,
    "nachos": 346,
    "omelette": 154,
    "onion_rings": 411,
    "oysters": 70,
    "pad_thai": 430,
    "paella": 395,
    "pancakes": 227,
    "panna_cotta": 240,
    "peking_duck": 337,
    "pho": 350,
    "pizza": 266,
    "pork_chop": 295,
    "prime_rib": 420,
    "pulled_pork_sandwich": 418,
    "ramen": 436,
    "ravioli": 245,
    "red_velvet_cake": 369,
    "risotto": 250,
    "samosa": 262,
    "sashimi": 130,
    "scallops": 137,
    "seaweed_salad": 70,
    "shrimp_and_grits": 420,
    "spaghetti_bolognese": 350,
    "spaghetti_carbonara": 410,
    "spring_rolls": 210,
    "steak": 271,
    "strawberry_shortcake": 346,
    "sushi": 200,
    "tacos": 226,
    "takoyaki": 300,
    "tiramisu": 450,
    "toast": 75,
    "tuna_tartare": 180,
    "waffles": 291
}

# ----------------------------------------
# Calorie estimation function
# ----------------------------------------

def estimate_calories(food_name):
    """
    Returns estimated calories for a given food item.
    
    Parameters:
    food_name (str): Predicted food class name
    
    Returns:
    int or str: Calories in kcal or message if unavailable
    """

    if not food_name:
        return "Invalid food name"

    food_name = food_name.lower().strip()

    return FOOD_CALORIES.get(
        food_name,
        "Calorie data not available"
    )
