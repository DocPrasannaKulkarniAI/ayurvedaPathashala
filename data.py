"""
Ayurveda Pathashala - COMPLETE Data Module v6.0
Works with comprehensive utils.py
All data structures properly defined
"""

# ========================================
# LANGUAGE CONFIGURATION
# ========================================
LANGUAGE_CONFIG = {
    "English": {
        "greeting": "Namaste",
        "phrases": ["Excellent!", "Keep going!", "Well done!", "Great job!"],
        "food_style": "Use English names with regional Indian terms in brackets",
        "form": "you",
        "instructions": "Use clear, simple English. Focus on practical implementation."
    },
    "Hindi (हिन्दी)": {
        "greeting": "नमस्ते",
        "phrases": ["बहुत अच्छा!", "आगे बढ़ो!", "शाबाश!", "बढ़िया!"],
        "food_style": "सभी खाद्य पदार्थों के नाम देवनागरी में लिखें",
        "form": "आप",
        "instructions": "Spoken Hindi का प्रयोग करें।"
    },
    "Kannada (ಕನ್ನಡ)": {
        "greeting": "ನಮಸ್ಕಾರ",
        "phrases": ["ಚೆನ್ನಾಗಿದೆ!", "ಮುಂದುವರೆಯಿರಿ!"],
        "food_style": "ಕನ್ನಡದಲ್ಲಿ ಬರೆಯಿರಿ",
        "form": "ನೀವು",
        "instructions": "Spoken Kannada ಬಳಸಿ।"
    }
}

# ========================================
# AYURVEDA VS MODERN LIFESTYLE
# ========================================
AYURVEDA_VS_MODERN = [
    {"ayurveda": "Wake 6 AM", "modern": "Wake 8-9 AM", "impact": "2× better memory"},
    {"ayurveda": "Warm water", "modern": "Cold drinks", "impact": "Awakens Agni"},
    {"ayurveda": "Lunch 12-1 PM", "modern": "Lunch 2-3 PM", "impact": "Strongest Agni"},
    {"ayurveda": "Eat mindfully", "modern": "Watch TV", "impact": "Better absorption"},
    {"ayurveda": "Sleep 10 PM", "modern": "Sleep 12 AM", "impact": "Growth hormone"},
    {"ayurveda": "Study 4-6 AM", "modern": "Late night", "impact": "3× retention"},
    {"ayurveda": "Tongue scraping", "modern": "Just brush", "impact": "Remove toxins"},
    {"ayurveda": "Oil massage", "modern": "No massage", "impact": "Calm mind"},
    {"ayurveda": "6 tastes", "modern": "3 tastes", "impact": "Balanced nutrition"},
    {"ayurveda": "Warm cooked", "modern": "Cold processed", "impact": "Easy digestion"}
]

# ========================================
# STATES AND REGIONS MAPPING
# ========================================
STATES_REGIONS = {
    "Andhra Pradesh": "South", "Arunachal Pradesh": "Northeast", "Assam": "Northeast", "Bihar": "East",
    "Chhattisgarh": "East", "Goa": "West", "Gujarat": "West", "Haryana": "North", "Himachal Pradesh": "Himalayan",
    "Jharkhand": "East", "Karnataka": "South", "Kerala": "South", "Madhya Pradesh": "North", "Maharashtra": "West",
    "Manipur": "Northeast", "Meghalaya": "Northeast", "Mizoram": "Northeast", "Nagaland": "Northeast", "Odisha": "East",
    "Punjab": "North", "Rajasthan": "North", "Sikkim": "Himalayan", "Tamil Nadu": "South", "Telangana": "South",
    "Tripura": "Northeast", "Uttar Pradesh": "North", "Uttarakhand": "Himalayan", "West Bengal": "East",
    "Andaman and Nicobar Islands": "South", "Chandigarh": "North", "Dadra and Nagar Haveli and Daman and Diu": "West",
    "Delhi": "North", "Jammu and Kashmir": "Himalayan", "Ladakh": "Himalayan", "Lakshadweep": "South", "Puducherry": "South"
}

# ========================================
# REGIONAL FOODS BY REGION
# ========================================
REGIONAL_FOODS = {
    "South": ["Rice", "Coconut", "Tamarind", "Curry leaves", "Sesame oil", "Ragi"],
    "North": ["Wheat", "Mustard oil", "Paneer", "Ghee", "Bajra", "Gur"],
    "West": ["Jowar", "Nachni", "Coconut", "Kokum", "Jaggery", "Peanuts"],
    "East": ["Rice", "Mustard oil", "Panch phoron", "Coconut", "Jaggery"],
    "Northeast": ["Rice", "Bamboo shoot", "Fermented foods", "Ginger", "Chili"],
    "Himalayan": ["Wheat", "Barley", "Buckwheat", "Ghee", "Dry fruits", "Apricots"]
}

# ========================================
# NITYA SEVANIYA DRAVYA (8 Daily Foods)
# ========================================
NITYA_SEVANIYA = [
    {"name": "Shashtika Shali", "sanskrit": "षष्टिक शालि", "benefit": "Rice harvested in 60 days - light, easily digestible"},
    {"name": "Green Gram", "sanskrit": "मूंग", "benefit": "Best protein, easy digestion"},
    {"name": "Barley", "sanskrit": "यव", "benefit": "Cooling, improves digestion"},
    {"name": "Amla", "sanskrit": "आमलकी", "benefit": "Immunity, Vitamin C"},
    {"name": "Milk", "sanskrit": "क्षीर", "benefit": "Nourishing, builds Ojas"},
    {"name": "Rock Salt", "sanskrit": "सैन्धव", "benefit": "Best for digestion"},
    {"name": "Ghee", "sanskrit": "घृत", "benefit": "Brain power, Agni"},
    {"name": "Honey", "sanskrit": "मधु", "benefit": "Energy, immunity"}
]

# ========================================
# AHARA VIDHI (Factors of Eating)
# Combined traditional 8 factors + practical eating rules
# ========================================
AHARA_VIDHI = [
    # Traditional 8 with Sanskrit
    {"factor": "Ushna", "sanskrit": "उष्ण", "meaning": "Eat warm, freshly cooked food"},
    {"factor": "Snigdha", "sanskrit": "स्निग्ध", "meaning": "Include ghee/oil"},
    {"factor": "Matra", "sanskrit": "मात्रा", "meaning": "Right quantity"},
    {"factor": "Jeerne", "sanskrit": "जीर्णे", "meaning": "Eat after previous meal is digested"},
    {"factor": "Virya Aviruddha", "sanskrit": "वीर्य अविरुद्ध", "meaning": "Avoid incompatible foods"},
    {"factor": "Ishta Desha", "sanskrit": "इष्ट देश", "meaning": "Pleasant, clean environment"},
    {"factor": "Ishtasarvopakarana", "sanskrit": "इष्टसर्वोपकरण", "meaning": "Use proper utensils"},
    {"factor": "Tannmana Bhunjita", "sanskrit": "तन्मना भुञ्जीत", "meaning": "Eat mindfully with focus"},
    # Practical rules without Sanskrit
    {"factor": "Eat only when hungry", "sanskrit": "", "meaning": "Listen to your body's true hunger signals"},
    {"factor": "Sit while eating", "sanskrit": "", "meaning": "Never eat standing or walking"},
    {"factor": "Chew thoroughly", "sanskrit": "", "meaning": "Chew each bite 20-30 times"},
    {"factor": "Don't talk excessively", "sanskrit": "", "meaning": "Minimal conversation during meals"},
    {"factor": "Leave 1/4 stomach empty", "sanskrit": "", "meaning": "Stop before feeling completely full"},
    {"factor": "Minimal water during meals", "sanskrit": "", "meaning": "Sip warm water, don't gulp cold water"},
    {"factor": "Eat at regular times", "sanskrit": "", "meaning": "Fixed meal schedule daily"},
    {"factor": "No distractions", "sanskrit": "", "meaning": "No TV, phone, reading while eating"},
    {"factor": "Express gratitude", "sanskrit": "", "meaning": "Be thankful for the food"},
    {"factor": "Calm mind", "sanskrit": "", "meaning": "Never eat when angry or upset"}
]

# ========================================
# VIRUDDHA AHARA (Incompatible Foods)
# ========================================
VIRUDDHA_AHARA = [
    {"combination": "Milk + Sour fruits", "reason": "Creates toxins"},
    {"combination": "Milk + Fish", "reason": "Skin problems"},
    {"combination": "Honey + Ghee equal", "reason": "Becomes toxic"},
    {"combination": "Cold after hot food", "reason": "Weakens Agni"},
    {"combination": "Curd at night", "reason": "Increases Kapha"},
    {"combination": "Reheated multiple times", "reason": "Loses prana"},
    {"combination": "Ice cream after meals", "reason": "Extinguishes Agni"}
]

# ========================================
# ADHARANIYA VEGA (Natural Urges)
# ========================================
ADHARANIYA_VEGA_ALL = [
    "Urine - Never suppress",
    "Stool - Never suppress",
    "Gas - Never suppress",
    "Burping - Never suppress",
    "Hunger - Don't ignore",
    "Thirst - Don't ignore",
    "Sleep - Don't fight",
    "Sneezing - Never suppress"
]

ADHARANIYA_VEGA_CLASS5_PLUS = [
    "Tears - Don't suppress crying",
    "Vomiting - If needed, let it",
    "Yawning - Don't suppress"
]

# ========================================
# DAILY TIPS
# ========================================
DAILY_TIPS = [
    "Wake before sunrise",
    "Warm water first",
    "Lunch 12-1 PM",
    "Walk 100 steps after meals",
    "Sleep by 10 PM",
    "Include 6 tastes daily",
    "Scrape tongue every morning",
    "Sip warm water throughout day",
    "Study 4-6 AM for best retention",
    "Leave 1/4 stomach empty"
]

# ========================================
# AYURVEDIC BODY CLOCK
# ========================================
BODY_CLOCK = {
    "Early Morning": {"time": "4-6 AM", "energy": "Vata", "best_for": "Study, meditation", "avoid": "Heavy meals"},
    "Morning": {"time": "6-10 AM", "energy": "Kapha", "best_for": "Breakfast", "avoid": "Sleeping"},
    "Midday": {"time": "10 AM-2 PM", "energy": "Pitta", "best_for": "Main meal", "avoid": "Skipping lunch"},
    "Afternoon": {"time": "2-6 PM", "energy": "Vata", "best_for": "Creative work", "avoid": "Heavy meals"},
    "Evening": {"time": "6-10 PM", "energy": "Kapha", "best_for": "Light dinner", "avoid": "Late meals"},
    "Night": {"time": "10 PM-2 AM", "energy": "Pitta", "best_for": "Sleep", "avoid": "Staying awake"}
}

# ========================================
# 6 SEASONS (RITU)
# ========================================
SEASONS = {
    "Shishira": {"name": "शिशिर (Winter)", "months": "Jan-Feb", "dosha": "Kapha accumulates", "favor": ["Sesame", "Jaggery", "Warm foods"], "avoid": ["Cold foods", "Cold drinks"], "practices": ["Warm oil massage", "Eat nourishing foods"]},
    "Vasanta": {"name": "वसंत (Spring)", "months": "Mar-Apr", "dosha": "Kapha aggravates", "favor": ["Bitter foods", "Honey", "Light foods"], "avoid": ["Heavy foods", "Sweets"], "practices": ["Light exercise", "Detox practices"]},
    "Grishma": {"name": "ग्रीष्म (Summer)", "months": "May-Jun", "dosha": "Pitta accumulates", "favor": ["Fruits", "Coconut", "Cooling foods"], "avoid": ["Spicy foods", "Hot foods"], "practices": ["Stay hydrated", "Cooling foods"]},
    "Varsha": {"name": "वर्षा (Monsoon)", "months": "Jul-Aug", "dosha": "Vata accumulates", "favor": ["Warm foods", "Ginger", "Cooked foods"], "avoid": ["Raw foods", "Cold foods"], "practices": ["Boost Agni", "Warm preparations"]},
    "Sharad": {"name": "शरद (Autumn)", "months": "Sep-Oct", "dosha": "Pitta aggravates", "favor": ["Bitter foods", "Cooling foods"], "avoid": ["Spicy foods", "Heavy oils"], "practices": ["Detox", "Light meals"]},
    "Hemanta": {"name": "हेमंत (Pre-winter)", "months": "Nov-Dec", "dosha": "Vata pacified", "favor": ["Ghee", "Nuts", "Nourishing foods"], "avoid": ["Light foods", "Fasting"], "practices": ["Build strength", "Oil massage"]}
}

# ========================================
# REGIONAL RECIPES (10-12 per region)
# Traditional healthy recipes from across India
# ========================================
RECIPES = {
    "South": [
        {"name": "Ragi Malt", "icon": "🥛", "ingredients": ["Ragi", "Milk", "Jaggery"], "method": "Mix ragi powder with milk and cook", "benefits": "Calcium, Iron, Energy"},
        {"name": "Curd Rice", "icon": "🍚", "ingredients": ["Rice", "Curd", "Curry leaves"], "method": "Mix cooked rice with curd, temper", "benefits": "Cooling, Probiotic"},
        {"name": "Ragi Dosa", "icon": "🥞", "ingredients": ["Ragi", "Rice", "Urad dal"], "method": "Ferment batter, make dosas", "benefits": "Protein, Calcium"},
        {"name": "Neer Mor", "icon": "🥤", "ingredients": ["Buttermilk", "Ginger", "Curry leaves"], "method": "Blend spices with buttermilk", "benefits": "Digestive, Cooling"},
        {"name": "Kodo Millet Upma", "icon": "🍲", "ingredients": ["Kodo millet", "Vegetables"], "method": "Roast millet, cook with veggies", "benefits": "High Fiber"},
        {"name": "Tamarind Rice", "icon": "🍚", "ingredients": ["Rice", "Tamarind", "Peanuts"], "method": "Mix rice with tamarind paste", "benefits": "Digestive, Tangy"},
        {"name": "Coconut Chutney", "icon": "🥥", "ingredients": ["Coconut", "Green chili"], "method": "Grind coconut with spices", "benefits": "Healthy Fats"},
        {"name": "Idli", "icon": "⚪", "ingredients": ["Rice", "Urad dal"], "method": "Ferment batter, steam", "benefits": "Probiotic, Light"},
        {"name": "Sambar", "icon": "🍲", "ingredients": ["Toor dal", "Vegetables", "Tamarind"], "method": "Cook dal with vegetables", "benefits": "Complete Protein"},
        {"name": "Rasam", "icon": "🍵", "ingredients": ["Tomato", "Tamarind", "Pepper"], "method": "Boil with spices", "benefits": "Immunity, Warming"},
        {"name": "Kootu", "icon": "🥘", "ingredients": ["Moong dal", "Vegetables", "Coconut"], "method": "Cook dal and vegetables", "benefits": "Balanced Nutrition"},
        {"name": "Avial", "icon": "🥗", "ingredients": ["Mixed vegetables", "Coconut", "Curd"], "method": "Cook with coconut paste", "benefits": "Fiber, Vitamins"}
    ],
    "North": [
        {"name": "Sattu Drink", "icon": "🥤", "ingredients": ["Sattu", "Water", "Lemon"], "method": "Mix sattu with water and lemon", "benefits": "Cooling, Protein"},
        {"name": "Bajra Roti", "icon": "🫓", "ingredients": ["Bajra flour", "Water"], "method": "Make thick rotis", "benefits": "Warming, Iron"},
        {"name": "Makki di Roti", "icon": "🫓", "ingredients": ["Makki flour", "Sarson saag"], "method": "Corn rotis with mustard greens", "benefits": "Winter Warmer"},
        {"name": "Moong Dal Chilla", "icon": "🥞", "ingredients": ["Moong dal", "Ginger"], "method": "Grind dal, make pancakes", "benefits": "High Protein"},
        {"name": "Dal Khichdi", "icon": "🍚", "ingredients": ["Rice", "Moong dal", "Ghee"], "method": "Cook rice and dal together", "benefits": "Easy Digestion"},
        {"name": "Lassi", "icon": "🥛", "ingredients": ["Curd", "Water", "Sugar"], "method": "Blend curd with water", "benefits": "Probiotic, Cooling"},
        {"name": "Besan Chilla", "icon": "🥞", "ingredients": ["Gram flour", "Onion", "Spices"], "method": "Make savory pancakes", "benefits": "Quick Protein"},
        {"name": "Aloo Paratha", "icon": "🫓", "ingredients": ["Wheat flour", "Potato"], "method": "Stuff roti with potato", "benefits": "Energy, Filling"},
        {"name": "Kadhi", "icon": "🍲", "ingredients": ["Curd", "Gram flour"], "method": "Cook with spices", "benefits": "Probiotic, Warming"},
        {"name": "Paneer Bhurji", "icon": "🍳", "ingredients": ["Paneer", "Tomato", "Spices"], "method": "Crumble and cook paneer", "benefits": "High Protein"},
        {"name": "Gur Chana", "icon": "🥜", "ingredients": ["Roasted chana", "Jaggery"], "method": "Mix gram with jaggery", "benefits": "Iron, Natural Sweet"},
        {"name": "Methi Paratha", "icon": "🫓", "ingredients": ["Wheat flour", "Fenugreek"], "method": "Knead with methi leaves", "benefits": "Iron, Digestive"}
    ],
    "West": [
        {"name": "Kokum Drink", "icon": "🥤", "ingredients": ["Kokum", "Water", "Jaggery"], "method": "Soak kokum, add jaggery", "benefits": "Cooling, Digestive"},
        {"name": "Jowar Bhakri", "icon": "🫓", "ingredients": ["Jowar flour"], "method": "Make thick flatbread", "benefits": "Gluten-free, Fiber"},
        {"name": "Nachni Ladoo", "icon": "🍡", "ingredients": ["Ragi flour", "Jaggery", "Ghee"], "method": "Roast and shape into balls", "benefits": "Calcium, Energy"},
        {"name": "Sol Kadhi", "icon": "🥤", "ingredients": ["Kokum", "Coconut milk"], "method": "Blend kokum with coconut milk", "benefits": "Post-meal Drink"},
        {"name": "Zunka Bhakri", "icon": "🫓", "ingredients": ["Gram flour", "Onion"], "method": "Cook gram flour curry", "benefits": "Protein-rich"},
        {"name": "Thalipeeth", "icon": "🥞", "ingredients": ["Mixed flours", "Onion"], "method": "Multi-grain pancake", "benefits": "Nutritious"},
        {"name": "Aamti", "icon": "🍲", "ingredients": ["Toor dal", "Kokum", "Jaggery"], "method": "Sweet-sour dal", "benefits": "Unique Flavor"},
        {"name": "Bharli Vangi", "icon": "🍆", "ingredients": ["Brinjals", "Peanut paste"], "method": "Stuffed brinjals", "benefits": "Fiber, Traditional"},
        {"name": "Koshimbir", "icon": "🥗", "ingredients": ["Cucumber", "Peanuts"], "method": "Fresh salad", "benefits": "Raw Enzymes"},
        {"name": "Pithla Bhakri", "icon": "🍲", "ingredients": ["Gram flour", "Garlic"], "method": "Spiced gram curry", "benefits": "Quick Protein"},
        {"name": "Usal", "icon": "🥘", "ingredients": ["Matki", "Coconut"], "method": "Sprouted lentils", "benefits": "High Protein"},
        {"name": "Shrikhand", "icon": "🍨", "ingredients": ["Hung curd", "Jaggery"], "method": "Strain curd, add sweetness", "benefits": "Probiotic Dessert"}
    ],
    "East": [
        {"name": "Sattu Sharbat", "icon": "🥤", "ingredients": ["Sattu", "Lemon", "Salt"], "method": "Mix and serve cold", "benefits": "Cooling, Energy"},
        {"name": "Panta Bhat", "icon": "🍚", "ingredients": ["Rice", "Water"], "method": "Soak overnight", "benefits": "Probiotic, Cooling"},
        {"name": "Sukto", "icon": "🥘", "ingredients": ["Mixed vegetables", "Milk"], "method": "Bitter-sweet curry", "benefits": "Digestive"},
        {"name": "Cholar Dal", "icon": "🍲", "ingredients": ["Chana dal", "Coconut"], "method": "Cook with coconut", "benefits": "Protein, Aromatic"},
        {"name": "Khichuri", "icon": "🍚", "ingredients": ["Rice", "Moong dal", "Vegetables"], "method": "One-pot meal", "benefits": "Complete Nutrition"},
        {"name": "Begun Bhaja", "icon": "🍆", "ingredients": ["Brinjal", "Mustard oil"], "method": "Shallow fry", "benefits": "Fiber"},
        {"name": "Luchi", "icon": "🫓", "ingredients": ["Refined flour"], "method": "Deep fried bread", "benefits": "Traditional Festive"},
        {"name": "Mishti Doi", "icon": "🍮", "ingredients": ["Milk", "Curd", "Jaggery"], "method": "Set sweetened curd", "benefits": "Probiotic Dessert"},
        {"name": "Posto Bora", "icon": "🥟", "ingredients": ["Poppy seeds", "Potato"], "method": "Make fritters", "benefits": "Sleep Aid"},
        {"name": "Shukto", "icon": "🥘", "ingredients": ["Bitter gourd", "Milk"], "method": "Mixed vegetable curry", "benefits": "All Tastes"},
        {"name": "Dhokar Dalna", "icon": "🥘", "ingredients": ["Chana dal cakes"], "method": "Steam and curry", "benefits": "Protein"},
        {"name": "Aam Chutney", "icon": "🥣", "ingredients": ["Roasted mango"], "method": "Mash with spices", "benefits": "Digestive, Tangy"}
    ],
    "Northeast": [
        {"name": "Ginger Tea", "icon": "🍵", "ingredients": ["Ginger", "Water", "Honey"], "method": "Boil ginger", "benefits": "Warming, Immunity"},
        {"name": "Bamboo Shoot Curry", "icon": "🥘", "ingredients": ["Bamboo shoots", "Spices"], "method": "Cook fermented shoots", "benefits": "Fiber, Traditional"},
        {"name": "Jadoh", "icon": "🍚", "ingredients": ["Rice", "Pork", "Turmeric"], "method": "Cook rice with meat", "benefits": "One-pot Meal"},
        {"name": "Tungrymbai", "icon": "🥘", "ingredients": ["Fermented soybean", "Pork"], "method": "Cook fermented beans", "benefits": "Probiotic, Protein"},
        {"name": "Eromba", "icon": "🥘", "ingredients": ["Vegetables", "Fermented fish"], "method": "Mash vegetables", "benefits": "Protein, Spicy"},
        {"name": "Black Rice Kheer", "icon": "🍚", "ingredients": ["Black rice", "Milk", "Jaggery"], "method": "Cook rice in milk", "benefits": "Antioxidant"},
        {"name": "Akhuni", "icon": "🥣", "ingredients": ["Fermented soybean"], "method": "Use as paste", "benefits": "Probiotic"},
        {"name": "Spicy Pork", "icon": "🌶️", "ingredients": ["Pork", "Naga chili"], "method": "Cook with hot chilies", "benefits": "Warming"},
        {"name": "Fish Tenga", "icon": "🐟", "ingredients": ["Fish", "Tomato", "Lemon"], "method": "Sour fish curry", "benefits": "Omega-3"},
        {"name": "Khaar", "icon": "🥘", "ingredients": ["Vegetables", "Banana ash"], "method": "Alkaline preparation", "benefits": "Digestive"},
        {"name": "Pitha", "icon": "🥟", "ingredients": ["Rice flour", "Jaggery"], "method": "Steam rice cakes", "benefits": "Energy Snack"},
        {"name": "Axone Pork", "icon": "🥘", "ingredients": ["Fermented soybean", "Pork"], "method": "Cook with axone", "benefits": "Probiotic"}
    ],
    "Himalayan": [
        {"name": "Kahwa", "icon": "🍵", "ingredients": ["Green tea", "Saffron", "Almonds"], "method": "Boil tea with spices", "benefits": "Warming, Energy"},
        {"name": "Thukpa", "icon": "🍜", "ingredients": ["Noodles", "Vegetables"], "method": "Hot noodle soup", "benefits": "Warming, Filling"},
        {"name": "Tsampa", "icon": "🥣", "ingredients": ["Roasted barley", "Butter tea"], "method": "Mix flour with tea", "benefits": "High Energy"},
        {"name": "Butter Tea", "icon": "🍵", "ingredients": ["Tea", "Butter", "Salt"], "method": "Churn tea with butter", "benefits": "High Calories"},
        {"name": "Momos", "icon": "🥟", "ingredients": ["Flour", "Vegetables"], "method": "Steam dumplings", "benefits": "Protein, Warming"},
        {"name": "Siddu", "icon": "🫓", "ingredients": ["Wheat flour", "Walnut"], "method": "Ferment and steam", "benefits": "Nutritious"},
        {"name": "Aktori", "icon": "🥞", "ingredients": ["Buckwheat flour"], "method": "Make pancakes", "benefits": "Gluten-free"},
        {"name": "Khambir", "icon": "🫓", "ingredients": ["Wheat flour", "Yeast"], "method": "Traditional thick bread", "benefits": "Long Energy"},
        {"name": "Chhang", "icon": "🥤", "ingredients": ["Millet", "Yeast"], "method": "Fermented drink", "benefits": "Probiotic"},
        {"name": "Tingmo", "icon": "🫓", "ingredients": ["Wheat flour"], "method": "Steamed bread", "benefits": "Easy Digestion"},
        {"name": "Sku", "icon": "🍲", "ingredients": ["Wheat flour", "Vegetables"], "method": "Thick soup", "benefits": "Warming, Filling"},
        {"name": "Paba", "icon": "🥣", "ingredients": ["Buckwheat", "Cheese"], "method": "Pancake with cheese", "benefits": "Protein, Warming"}
    ]
}

# ========================================
# STUDENT CHALLENGES & SOLUTIONS
# ========================================
STUDENT_CHALLENGES = [
    {"challenge": "Exam Stress & Anxiety", "solutions": ["Brahmi tea daily", "Nadi Shodhana pranayama", "Sleep by 10 PM", "Avoid late night study"]},
    {"challenge": "Poor Focus & Concentration", "solutions": ["Study 4-6 AM (Brahma Muhurta)", "Brahmi powder with milk", "Face east while studying", "Avoid excess screen time"]},
    {"challenge": "Low Energy & Fatigue", "solutions": ["Warm water with jaggery", "Regular meal times", "Soaked almonds & dates", "Adequate sleep"]},
    {"challenge": "Digestion Problems", "solutions": ["Lunch at 12-1 PM", "Ginger before meals", "Walk 100 steps after eating", "Avoid cold drinks"]},
    {"challenge": "Sleep Issues", "solutions": ["Sleep by 10 PM", "Turmeric milk at night", "No screens before bed", "Oil head massage"]},
    {"challenge": "Poor Memory", "solutions": ["Study in Brahma Muhurta", "Badam milk daily", "Brahmi ghee", "Adequate sleep"]},
    {"challenge": "Frequent Colds", "solutions": ["Tulsi tea daily", "Turmeric milk", "Adequate sleep", "Avoid cold foods"]}]

# ========================================
# AYURVEDA MYTHS
# ========================================
AYURVEDA_MYTHS = [
    {"myth": "Ayurveda is slow", "truth": "Shows immediate results for digestion, sleep, energy"},
    {"myth": "Only for sick people", "truth": "Preventive science for healthy living"},
    {"myth": "Too expensive", "truth": "Most practices are free (sleep, eating rules, routines)"},
    {"myth": "Anti-modern medicine", "truth": "Complements modern medicine perfectly"},
    {"myth": "Too complex", "truth": "Start simple - warm water, proper meal times, sleep schedule"}
]

# ========================================
# SEASONAL WISDOM
# ========================================
SEASONAL_WISDOM = {
    "Shishira": {"name": "Winter (शिशिर)", "months": "Jan-Feb", "dosha": "Kapha", "practices": {"Karnataka": "Sankranti til-gul", "North": "Gur chana", "All": "Warm oil massage"}, "why": "Heat generation", "favor": ["Sesame", "Jaggery", "Warm foods"], "avoid": ["Cold foods", "Cold drinks"]},
    "Vasanta": {"name": "Spring (वसंत)", "months": "Mar-Apr", "dosha": "Kapha", "practices": {"Bengal": "Neem leaves", "South": "Ugadi pachadi", "All": "Light foods"}, "why": "Detoxification", "favor": ["Bitter foods", "Honey"], "avoid": ["Heavy foods", "Sweets"]},
    "Grishma": {"name": "Summer (ग्रीष्म)", "months": "May-Jun", "dosha": "Pitta", "practices": {"South": "Neer mor", "West": "Kokum sharbat", "All": "Cooling drinks"}, "why": "Cooling effect", "favor": ["Fruits", "Coconut water"], "avoid": ["Spicy foods", "Hot foods"]},
    "Varsha": {"name": "Monsoon (वर्षा)", "months": "Jul-Aug", "dosha": "Vata", "practices": {"All": "Ginger tea", "Kerala": "Kashayam", "North": "Kadha"}, "why": "Boost Agni", "favor": ["Warm foods", "Ginger"], "avoid": ["Raw foods", "Street food"]},
    "Sharad": {"name": "Autumn (शरद)", "months": "Sep-Oct", "dosha": "Pitta", "practices": {"All": "Navratri fasting", "South": "Bittergourd", "West": "Karela juice"}, "why": "Detoxification", "favor": ["Bitter foods"], "avoid": ["Spicy foods", "Heavy oils"]},
    "Hemanta": {"name": "Pre-winter (हेमंत)", "months": "Nov-Dec", "dosha": "Vata", "practices": {"North": "Diwali sweets", "South": "Dry fruit laddus", "All": "Ghee intake"}, "why": "Build strength", "favor": ["Ghee", "Nuts"], "avoid": ["Light foods", "Fasting"]}
}

# ========================================
# FESTIVALS & HEALTH
# ========================================
FESTIVALS_HEALTH = [
    {"festival": "Sankranti", "month": "Jan", "food": "Til-gur laddus", "ayurveda": "Heat generation for winter", "regions": "Pan-India"},
    {"festival": "Holi", "month": "Mar", "food": "Thandai", "ayurveda": "Cooling spices for spring", "regions": "North India"},
    {"festival": "Ugadi/Gudi Padwa", "month": "Mar-Apr", "food": "Neem-jaggery", "ayurveda": "Detox for spring", "regions": "South & West"},
    {"festival": "Onam", "month": "Aug-Sep", "food": "Sadya (26 dishes)", "ayurveda": "All 6 tastes balanced", "regions": "Kerala"},
    {"festival": "Navratri", "month": "Sep-Oct", "food": "Fasting foods", "ayurveda": "Detoxification", "regions": "Pan-India"},
    {"festival": "Diwali", "month": "Oct-Nov", "food": "Sweets, dry fruits", "ayurveda": "Strength building for winter", "regions": "Pan-India"}
]

# ========================================
# GRANDMOTHER'S WISDOM
# ========================================
GRANDMA_WISDOM = {
    "Karnataka Ajji": ["Warm water first thing", "Haldi-paalu at night", "Ragi malt for strength", "Oil massage Saturday"],
    "Tamil Paati": ["Curd rice for cooling", "Tulsi for immunity", "Neem for skin", "Sesame oil for hair"],
    "Bengali Dida": ["Panch phoron for digestion", "Neem leaves in spring", "Mustard oil massage", "Posto for sleep"],
    "Punjabi Dadi": ["Lassi after lunch", "Walk 100 steps", "Sarson ka saag", "Gur chana in winter"],
    "Maharashtrian Aaji": ["Kokum for cooling", "Til-gul in winter", "Nachni for strength", "Puran poli for energy"],
    "Kerala Ammumma": ["Coconut for everything", "Betel leaf after meals", "Curry leaves daily", "Kashayam for immunity"]
}

# ========================================
# HEALTHY TIFFIN IDEAS
# ========================================
HEALTHY_TIFFIN = {
    "Summer": {"good": ["Cucumber", "Buttermilk", "Fruits", "Curd rice"], "avoid": ["Fried items", "Spicy foods"], "why": "Cooling foods prevent Pitta"},
    "Monsoon": {"good": ["Warm poha", "Upma", "Ginger tea"], "avoid": ["Raw salads", "Cold foods"], "why": "Warm foods boost weak Agni"},
    "Winter": {"good": ["Bajra roti", "Dal", "Dry fruits", "Warm milk"], "avoid": ["Cold foods", "Ice cream"], "why": "Warming foods for strength"},
    "Spring": {"good": ["Light upma", "Sprouts", "Fruits"], "avoid": ["Heavy foods", "Sweets"], "why": "Light foods for Kapha detox"}
}

# ========================================
# SMART FOOD CHOICES (Traditional vs Modern)
# Focus on children age 8+ years
# ========================================
SMART_CHOICES = [
    {"modern": "Chips & Namkeen", "traditional": "Roasted chana", "difference": "Less oil, more protein"},
    {"modern": "Cold drinks", "traditional": "Lassi/Buttermilk", "difference": "Probiotic, aids digestion"},
    {"modern": "Instant noodles", "traditional": "Poha/Upma", "difference": "Real nutrition, no chemicals"},
    {"modern": "Chocolate bars", "traditional": "Gur-chana/Til ladoo", "difference": "Natural sweetness, iron"},
    {"modern": "Energy drinks", "traditional": "Coconut water", "difference": "Natural electrolytes"},
    {"modern": "Packaged juice", "traditional": "Fresh fruit", "difference": "Fiber intact, no added sugar"},
    {"modern": "Biscuits", "traditional": "Homemade laddoos", "difference": "No preservatives, healthy fats"},
    {"modern": "Ice cream", "traditional": "Fruit popsicles", "difference": "Real fruit, less sugar"},
    {"modern": "Pizza", "traditional": "Ragi/Wheat dosa", "difference": "More nutrients, less cheese"},
    {"modern": "Burger", "traditional": "Vada pav (baked)", "difference": "Less oil, healthier option"},
    {"modern": "Candies", "traditional": "Dates/Raisins", "difference": "Natural sugar, nutrients"},
    {"modern": "Frosted cereals", "traditional": "Poha with jaggery", "difference": "No artificial colors, real energy"},
    {"modern": "French fries", "traditional": "Baked sweet potato", "difference": "Less oil, more vitamins"},
    {"modern": "Sandwich spread", "traditional": "Homemade chutney", "difference": "Fresh, no preservatives"},
    {"modern": "Protein bars", "traditional": "Badam-pista-gur mix", "difference": "Natural, no additives"},
    {"modern": "Milkshake (packed)", "traditional": "Fresh milk with dates", "difference": "No sugar syrup, real nutrients"},
    {"modern": "Flavored yogurt", "traditional": "Homemade curd with fruit", "difference": "Live cultures, no artificial flavor"},
    {"modern": "Breakfast cereals", "traditional": "Sattu/Ragi porridge", "difference": "Traditional grains, filling"},
    {"modern": "Cookies", "traditional": "Til/Nachni cookies", "difference": "Nutritious flour, less sugar"},
    {"modern": "Cake (packed)", "traditional": "Rava/Besan ladoo", "difference": "Fresh, no chemicals"}
]

# ========================================
# RESEARCH-BACKED AYURVEDA FACTS
# For rotating display on every page (changes every 10 seconds)
# ========================================
RESEARCH_FACTS = [
    "🔬 Turmeric (curcumin) reduces inflammation by 58% - Journal of Alternative Medicine",
    "☀️ Morning sunlight (6-8 AM) improves sleep quality by 46% - Sleep Research Society",
    "🍽️ Mindful eating reduces obesity risk by 35% - American Journal of Clinical Nutrition",
    "🧘 Pranayama lowers stress hormones by 40% - International Journal of Yoga",
    "🌿 Ashwagandha reduces anxiety by 44% - Journal of Clinical Psychiatry",
    "🥛 Warm milk aids sleep - contains tryptophan that converts to melatonin",
    "🫚 Ginger reduces nausea within 20 minutes - British Journal of Anaesthesia",
    "🥥 Coconut oil improves cognitive function - Journal of Alzheimer's Disease",
    "🍯 Honey heals wounds faster than antibiotics - Cochrane Database Review",
    "🧘 Yoga improves focus by 36% in students - Educational Psychology Review",
    "🌅 Waking before sunrise increases productivity by 50% - Harvard Business Review",
    "💧 Warm water first thing boosts metabolism by 24% - Journal of Clinical Endocrinology",
    "🥗 Eating slowly reduces calorie intake by 10% - American Dietetic Association",
    "😴 Sleeping by 10 PM optimizes growth hormone release - Journal of Sleep Research",
    "🍃 Tulsi (holy basil) boosts immunity by 40% - Journal of Ethnopharmacology",
    "🥜 Soaked almonds improve memory by 28% - Brain Research Bulletin",
    "🫛 Chewing 30 times per bite aids 40% better digestion - Nutrition Journal",
    "🌾 Whole grains reduce diabetes risk by 30% - American Journal of Medicine",
    "🥛 Probiotics improve gut health within 2 weeks - Clinical Gastroenterology",
    "🏃 Morning exercise improves learning by 20% - Neuroscience Journal",
    "💤 Oil massage improves sleep quality by 38% - Evidence-Based Complementary Medicine",
    "🍊 Vitamin C from Amla is 20x more absorbable than synthetic - Indian Journal of Pharmacology",
    "🧘 Meditation increases gray matter in brain - Harvard Neuroscience Study",
    "🌱 Bitter taste stimulates digestion enzymes - Journal of Digestive Diseases",
    "⏰ Eating lunch between 12-1 PM optimizes nutrient absorption - Chronobiology International",
    "🥛 Tongue scraping removes 75% of bad bacteria - Journal of Periodontology",
    "🍵 Green tea boosts metabolism by 17% - International Journal of Obesity",
    "🥒 Hydration improves concentration by 33% - British Nutrition Foundation",
    "🧘 Deep breathing reduces blood pressure within minutes - Hypertension Journal",
    "🌿 Brahmi improves memory retention by 30% - Psychopharmacology Journal"
]

# ========================================
# STATE-SPECIFIC HIGHLIGHTS
# For personalized prompt generation based on state
# ========================================
STATE_HIGHLIGHTS = {
    # South
    "Karnataka": {"foods": ["Ragi", "Jowar", "Coconut"], "festivals": ["Ugadi", "Sankranti"], "specialty": "Ayurvedic heritage, traditional oil baths"},
    "Tamil Nadu": {"foods": ["Chettinad spices", "Tamarind", "Sesame"], "festivals": ["Pongal", "Deepavali"], "specialty": "Siddha medicine tradition"},
    "Kerala": {"foods": ["Coconut", "Curry leaves", "Jackfruit"], "festivals": ["Onam", "Vishu"], "specialty": "Panchakarma capital of India"},
    "Andhra Pradesh": {"foods": ["Rice", "Sesame oil", "Spices"], "festivals": ["Ugadi", "Sankranti"], "specialty": "Traditional Ayurvedic practices"},
    "Telangana": {"foods": ["Jowar", "Millets", "Tamarind"], "festivals": ["Bathukamma", "Bonalu"], "specialty": "Millet-based diet"},
    # North
    "Punjab": {"foods": ["Sarson", "Makki", "Lassi"], "festivals": ["Lohri", "Baisakhi"], "specialty": "Strength-building diet"},
    "Haryana": {"foods": ["Bajra", "Gur", "Lassi"], "festivals": ["Teej", "Holi"], "specialty": "Wrestler's traditional diet"},
    "Uttar Pradesh": {"foods": ["Wheat", "Paneer", "Seasonal fruits"], "festivals": ["Holi", "Diwali"], "specialty": "Ayurvedic universities"},
    "Rajasthan": {"foods": ["Bajra", "Gur", "Dry fruits"], "festivals": ["Gangaur", "Teej"], "specialty": "Desert diet adaptation"},
    "Madhya Pradesh": {"foods": ["Wheat", "Jaggery", "Forest produce"], "festivals": ["Navratri", "Holi"], "specialty": "Tribal Ayurvedic knowledge"},
    "Delhi": {"foods": ["Wheat", "Seasonal vegetables"], "festivals": ["Diwali", "Holi"], "specialty": "Diverse culinary traditions"},
    "Uttarakhand": {"foods": ["Mandua", "Jhingora", "Himalayan herbs"], "festivals": ["Harela", "Phool Dei"], "specialty": "Himalayan herbs"},
    "Himachal Pradesh": {"foods": ["Wheat", "Apricots", "Walnuts"], "festivals": ["Lohri", "Dussehra"], "specialty": "Mountain warming foods"},
    "Chandigarh": {"foods": ["Wheat", "Seasonal vegetables"], "festivals": ["Lohri", "Baisakhi"], "specialty": "North Indian traditions"},
    # West
    "Maharashtra": {"foods": ["Jowar", "Nachni", "Kokum"], "festivals": ["Gudi Padwa", "Ganesh Chaturthi"], "specialty": "Balanced 6-taste cuisine"},
    "Gujarat": {"foods": ["Bajra", "Buttermilk", "Jaggery"], "festivals": ["Navratri", "Uttarayan"], "specialty": "Fasting traditions"},
    "Goa": {"foods": ["Coconut", "Kokum", "Fish"], "festivals": ["Shigmo", "Ganesh Chaturthi"], "specialty": "Coastal practices"},
    "Dadra and Nagar Haveli and Daman and Diu": {"foods": ["Coconut", "Rice", "Fish"], "festivals": ["Diwali", "Holi"], "specialty": "Coastal-tribal blend"},
    # East
    "West Bengal": {"foods": ["Rice", "Mustard oil", "Panch phoron"], "festivals": ["Durga Puja", "Poila Baisakh"], "specialty": "Neem practices"},
    "Bihar": {"foods": ["Sattu", "Rice", "Seasonal vegetables"], "festivals": ["Chhath", "Holi"], "specialty": "Sattu culture"},
    "Odisha": {"foods": ["Rice", "Mustard", "Turmeric"], "festivals": ["Rath Yatra", "Raja"], "specialty": "Jagannath Prasad tradition"},
    "Jharkhand": {"foods": ["Rice", "Forest produce"], "festivals": ["Sarhul", "Karma"], "specialty": "Tribal herbal knowledge"},
    "Chhattisgarh": {"foods": ["Rice", "Minor millets"], "festivals": ["Hareli", "Pola"], "specialty": "Traditional grain diversity"},
    # Northeast
    "Assam": {"foods": ["Rice", "Fish", "Bamboo shoots"], "festivals": ["Bihu", "Durga Puja"], "specialty": "Khaar tradition"},
    "Manipur": {"foods": ["Rice", "Fermented foods", "Herbs"], "festivals": ["Lai Haraoba", "Ningol Chakkouba"], "specialty": "Fermentation practices"},
    "Meghalaya": {"foods": ["Rice", "Fermented soybean", "Pork"], "festivals": ["Shad Suk Mynsiem"], "specialty": "Tungrymbai tradition"},
    "Nagaland": {"foods": ["Rice", "Bamboo", "Smoked meat"], "festivals": ["Hornbill Festival"], "specialty": "Naga King Chili"},
    "Tripura": {"foods": ["Rice", "Bamboo shoots", "Fish"], "festivals": ["Kharchi Puja"], "specialty": "Bengali-tribal mix"},
    "Arunachal Pradesh": {"foods": ["Rice", "Millets", "Yak products"], "festivals": ["Losar", "Solung"], "specialty": "Himalayan-tribal blend"},
    "Mizoram": {"foods": ["Rice", "Bai (vegetable stew)"], "festivals": ["Chapchar Kut"], "specialty": "Simple balanced diet"},
    # Himalayan
    "Jammu and Kashmir": {"foods": ["Kahwa", "Walnuts", "Saffron"], "festivals": ["Lohri", "Eid"], "specialty": "Kashmiri saffron"},
    "Ladakh": {"foods": ["Barley", "Butter tea", "Apricots"], "festivals": ["Losar", "Hemis"], "specialty": "High-altitude adaptation"},
    "Sikkim": {"foods": ["Buckwheat", "Fermented foods", "Yak products"], "festivals": ["Losar", "Saga Dawa"], "specialty": "Tibetan-Ayurvedic blend"},
    # Islands and others
    "Puducherry": {"foods": ["Rice", "Tamarind", "Coconut"], "festivals": ["Pongal", "French influence"], "specialty": "South Indian-French blend"},
    "Andaman and Nicobar Islands": {"foods": ["Coconut", "Fish", "Tropical fruits"], "festivals": ["Island Day"], "specialty": "Tropical island diet"},
    "Lakshadweep": {"foods": ["Coconut", "Fish", "Rice"], "festivals": ["Eid", "Milad un Nabi"], "specialty": "Coconut-based cuisine"}
}

# ========================================
# MONTHLY FOOD CALENDAR
# ========================================
FOOD_CALENDAR = {
    "January": {"season": "Shishira", "favor": ["Sesame", "Jaggery"], "festival": "Sankranti", "practice": "Warming foods"},
    "February": {"season": "Shishira", "favor": ["Warm foods", "Ghee"], "festival": "", "practice": "Oil massage"},
    "March": {"season": "Vasanta", "favor": ["Bitter foods", "Honey"], "festival": "Holi", "practice": "Light detox"},
    "April": {"season": "Vasanta", "favor": ["Light foods"], "festival": "Ugadi", "practice": "Spring cleanse"},
    "May": {"season": "Grishma", "favor": ["Mango", "Coconut"], "festival": "", "practice": "Cooling foods"},
    "June": {"season": "Grishma", "favor": ["Watermelon", "Cucumber"], "festival": "", "practice": "Stay hydrated"},
    "July": {"season": "Varsha", "favor": ["Ginger", "Warm foods"], "festival": "", "practice": "Boost Agni"},
    "August": {"season": "Varsha", "favor": ["Warm cooked foods"], "festival": "Onam", "practice": "Balanced diet"},
    "September": {"season": "Sharad", "favor": ["Bitter foods"], "festival": "Navratri", "practice": "Detoxification"},
    "October": {"season": "Sharad", "favor": ["Cooling foods"], "festival": "Dussehra", "practice": "Seasonal transition"},
    "November": {"season": "Hemanta", "favor": ["Ghee", "Nuts"], "festival": "Diwali", "practice": "Build strength"},
    "December": {"season": "Hemanta", "favor": ["Dry fruits", "Warm foods"], "festival": "", "practice": "Nourishment"}
}
