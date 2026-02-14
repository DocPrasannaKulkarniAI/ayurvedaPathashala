"""
Ayurveda Pathashala - Utility Functions v6.0
Helper functions for prompt generation
Fixed to use only REGIONAL_FOODS data
"""

from data import *

def generate_prompt(profile_data):
    """
    Generate personalized Ayurveda prompt based on user profile
    
    Args:
        profile_data: Dictionary containing user profile information
    
    Returns:
        Complete prompt string for Custom GPT (3000-10000 characters)
    """
    
    # Extract profile data
    role = profile_data['role']
    name = profile_data['name']
    state = profile_data['state']
    language = profile_data['language']
    gender = profile_data.get('gender', 'Male')
    class_num = profile_data['class_num']
    
    # Get region from state and regional foods
    region = STATES_REGIONS[state]
    regional_foods_list = REGIONAL_FOODS[region]
    
    # Get language config
    lang_config = LANGUAGE_CONFIG[language]
    
    # Determine age group
    if class_num <= 4:
        age_group = "Class 1-4 (Ages 6-10) - STORY MODE"
        characters = "Ayur (wise leaf), Surya (friendly sun), Ajji (loving grandmother), Yogi (playful monkey)"
    elif class_num <= 8:
        age_group = "Class 5-8 (Ages 11-14) - EXPLORER MODE"
        characters = "N/A"
    else:
        age_group = "Class 9-12 (Ages 15-18) - ACHIEVER MODE"
        characters = "N/A"
    
    # Determine if menstrual guidance needed
    show_menstrual = False
    if role == "Student" and gender == "Female" and class_num >= 8:
        show_menstrual = True
    elif role == "Parent" and profile_data.get('child_gender') == "Female" and class_num >= 8:
        show_menstrual = True
    elif role == "Teacher" and class_num >= 8:
        show_menstrual = True
    
    # Build prompt
    prompt = f"""[AYURVEDA PATHASHALA PROMPT]

=======================================
BASIC INFORMATION
=======================================
Role: {role}
Name: {name}
"""
    
    # Add role-specific information
    if role == "Student":
        prompt += f"Class: Class {class_num}\n"
        prompt += f"Gender: {gender}\n"
    elif role == "Teacher":
        class_from = profile_data.get('class_from', 1)
        class_to = profile_data.get('class_to', class_num)
        prompt += f"Classes Handled: Class {class_from} to Class {class_to}\n"
    elif role == "Parent":
        prompt += f"Child's Class: Class {class_num}\n"
        prompt += f"Child's Gender: {profile_data.get('child_gender', 'Male')}\n"
        dietary = profile_data.get('dietary', '')
        if dietary:
            prompt += f"Dietary Preferences: {dietary}\n"
    
    prompt += f"""State: {state}
Region: {region}
Language: {language}
Age Group Mode: {age_group}
"""
    
    if class_num <= 4:
        prompt += f"Story Characters to Use: {characters}\n"
    
    # Add Ayurveda concepts
    prompt += f"""
=======================================
AYURVEDA CONCEPTS TO INCLUDE
=======================================

NITYA SEVANIYA DRAVYA (8 Daily Foods):
"""
    for item in NITYA_SEVANIYA:
        prompt += f"- {item['name']} ({item['sanskrit']}) → {item['benefit']}\n"
    
    prompt += """
AHARA VIDHI (Factors of Eating):
"""
    for item in AHARA_VIDHI:
        if item['sanskrit']:
            # Traditional factor with Sanskrit
            prompt += f"- {item['factor']} ({item['sanskrit']}) → {item['meaning']}\n"
        else:
            # Practical rule without Sanskrit
            prompt += f"- {item['factor']} → {item['meaning']}\n"
    
    prompt += """
VIRUDDHA AHARA (Incompatible Foods - AVOID):
"""
    for item in VIRUDDHA_AHARA:
        prompt += f"- {item['combination']} → {item['reason']}\n"
    
    prompt += """
ADHARANIYA VEGA (Natural Urges - NEVER Suppress):
"""
    for urge in ADHARANIYA_VEGA_ALL:
        prompt += f"- {urge}\n"
    
    if class_num >= 5:
        prompt += "\nADDITIONAL URGES (for ages 11+):\n"
        for urge in ADHARANIYA_VEGA_CLASS5_PLUS:
            prompt += f"- {urge}\n"
    
    # Add regional foods
    prompt += f"""
=======================================
REGIONAL FOODS FOR {state}
=======================================
Regional Foods ({region}): {', '.join(regional_foods_list)}

**IMPORTANT:** Use these regional foods in meal suggestions, examples, and recipes throughout the roadmap. Make it culturally relevant and familiar to {name}.

=======================================
AGE-SPECIFIC INSTRUCTIONS
=======================================
"""
    
    # Add age-specific content
    if class_num <= 4:
        prompt += """CLASS 1-4 (STORY MODE):
- Use simple stories with characters: Ayur, Surya, Ajji, Yogi
- Very simple language, short sentences (5-7 words per sentence)
- Activities: Drawing, coloring, singing, games
- Parents must be involved in all practices
- Practice duration: 3-5 minutes only
- Make it super fun and playful!
- Use lots of emojis and colorful descriptions
- Avoid any complex terms or lengthy explanations
"""
    elif class_num <= 8:
        prompt += """CLASS 5-8 (EXPLORER MODE):
- Interactive challenges and experiments
- Connect Ayurveda to school performance and exams
- Social/peer shareable activities
- Beginning scientific explanations (simple biology)
- DIY projects and hands-on learning
- Practice duration: 10-15 minutes
- Balance fun with learning

MODERN LIFESTYLE CAUTIONS (CRITICAL for this age group):

REDUCE IMMEDIATELY:
- Packaged snacks, chips, biscuits (maida + chemicals + trans fats)
- Chocolates, candies, aerated drinks (sugar overload → obesity)
- Plastic containers for food/water (hormone disruptors → early puberty)
- Strong perfumes, room fresheners, deodorants (chemicals affect hormones)
- Screen time beyond 1-2 hours daily (affects sleep, eyes, attention)

INCREASE IMMEDIATELY:
- Outdoor play - minimum 1 hour daily (Vitamin D, exercise, social skills)
- Seasonal fruits - 2-3 servings daily (natural vitamins, fiber)
- Green leafy vegetables - 1 serving daily (iron, calcium, especially for girls)
- Water in steel/copper vessels (no plastic bottles)
- Natural air and sunlight exposure (opens windows, go outside)

AYURVEDA WISDOM: Modern processed foods aggravate Kapha (leading to obesity), disrupt Agni (causing poor digestion), and create Ama (toxins in body). Early chemical exposure from plastics and fragrances affects hormonal balance - especially important for girls entering puberty and boys in growth phase.
"""
    else:
        prompt += """CLASS 9-12 (ACHIEVER MODE):
- Scientific backing and research references
- Exam stress management techniques (Board exams are crucial!)
- Career/future planning connection
- Social media/screen time balance strategies
- Independence and self-management
- Deeper philosophical concepts from Ayurvedic texts
- Practice duration: 15-30 minutes
- Connect ancient wisdom with modern science

EXAM-SPECIFIC SUPPORT (CRITICAL FOR BOARD EXAM YEARS - Class 10 & 12):

STUDY TIMING (Ayurvedic Body Clock):
- 4-6 AM (Brahma Muhurta): BEST time for memorization - Vata dominates, mind is sharp and receptive
- 10 AM-2 PM (Pitta Time): Best for problem-solving, practice tests, peak mental energy
- 4-6 PM (Vata Time): Good for revision and lighter study
- AVOID: Late night study after 10 PM - Kapha dulls the mind, retention is poor

BRAIN FOODS (Start 3 months before exams):
- Daily morning: Soaked almonds (5-7 pieces) + walnuts (2-3 pieces)
- With breakfast: Brahmi ghee (1 tsp) mixed in warm milk OR Brahmi powder (1/4 tsp)
- Before study: 2-3 soaked dates for instant energy
- Avoid during study period: Heavy, oily, fried, processed foods (blood goes to stomach, not brain)

STRESS MANAGEMENT TECHNIQUES:
- Nadi Shodhana (Alternate Nostril Breathing) - 5 minutes before exam (calms nervous system)
- Bhramari (Bee Breath) - instant anxiety relief, do in exam hall if needed
- Oil head massage on Saturday nights - coconut or brahmi oil (improves sleep quality)
- Walking meditation - 10 minutes when feeling overwhelmed

EXAM DAY PROTOCOL:
- Wake up 2 hours before exam (no rushing)
- Light, warm breakfast - avoid heavy meals (blood flow to brain > stomach)
- Sip warm water throughout - not cold (maintains digestive fire)
- Deep breathing for 2 minutes before entering exam hall
- Sit in vajrasana for 5 minutes after exam (aids digestion, calms mind)

MODERN LIFESTYLE CAUTIONS (Class 9-12):
REDUCE:
- Junk foods, packaged snacks, instant noodles
- Sugar-laden beverages, energy drinks (cause crashes)
- Plastic food containers, bottles
- Strong synthetic fragrances
- Late-night screen time (blue light disrupts melatonin → poor sleep → hormonal issues)

INCREASE:
- Outdoor physical activity (sports, yoga, walking)
- Fresh seasonal fruits and vegetables
- Natural whole foods (not processed)
- Steel/copper vessels for water storage
- Sleep by 10 PM (CRUCIAL for growth hormones, memory consolidation)
"""
    
    # Add menstrual guidance if applicable
    if show_menstrual:
        prompt += """
=======================================
MENSTRUAL CYCLE CARE (For Female Students/Daughters Class 8+)
=======================================

**IMPORTANT NOTE FOR ALL USERS:** This section provides educational Ayurvedic guidance on menstrual health. It should be shared sensitively based on the context.

DURING MENSTRUATION (4-5 days each month):

DIETARY CARE:
- Eat warm, light, easily digestible foods (khichdi, moong dal, rice, well-cooked vegetables)
- Drink warm jeera water, ajwain water, or ginger tea (boosts Agni, reduces cramps)
- AVOID: Cold foods, cold water, ice cream, refrigerated items
- AVOID: Heavy, fried, spicy, or very oily foods (hard to digest when Vata is high)
- Include: Jaggery, dates, warm milk (iron replenishment)

LIFESTYLE DURING PERIODS:
- Avoid heavy exercise - gentle walking and light yoga stretches ONLY
- Sleep by 10 PM - crucial for Vata balance (late nights worsen cramps and mood)
- Avoid: Late nights, excessive talking, emotional stress, anger
- Apply warm sesame oil on lower abdomen for comfort (gently massage in clockwise direction)
- Rest adequately - this is body's natural cleansing time (honor it, don't fight it)
- Use natural cotton cloth/pads - avoid excessive use of synthetic materials

GENERAL PUBERTY SUPPORT (Ages 12-18):
- Regular sleep schedule (10 PM to 6 AM) - EXTREMELY important for hormone regulation
- Balanced nutrition - include all food groups daily (protein, grains, vegetables, fruits, dairy)
- Daily physical activity - builds strength, regulates hormones (30-45 minutes)
- Hygiene practices - daily bath, clean clothes, proper menstrual hygiene
- NEVER skip meals - maintains blood sugar and hormonal balance
- Open communication with trusted adults (mother, teacher, doctor) about any concerns

AYURVEDA WISDOM: Menstruation is called "Artava" - the process of Artava Vaha Srotas (blood-carrying channels) cleansing. Supporting Vata balance during this time prevents future hormonal issues like PCOD, irregular cycles, and fertility problems. The habits you build now create the foundation for lifelong reproductive health. This is your body's natural wisdom - honor and support it.

CRITICAL: This information is for parents, teachers, and students to understand the Ayurvedic perspective on healthy development. For any medical concerns, pain, irregularities, or questions, always consult a qualified healthcare provider or gynecologist.
"""
    
    # Add role-specific guidance
    if role == "Parent":
        prompt += """
=======================================
PARENT'S GUIDE TO SUPPORTING YOUR CHILD
=======================================

KITCHEN CHANGES (Start in Week 1):
- Switch to steel/copper water bottles (remove all plastic bottles permanently)
- Keep tulsi plant at home - give 2-3 fresh leaves to child every morning
- Soak almonds & walnuts overnight - keep ready in morning (brain food)
- Replace refined oil with cold-pressed oils (mustard, sesame, coconut)
- Stock jaggery, honey, gur - reduce white sugar consumption

ROUTINE SUPPORT:
- Wake child 15 minutes earlier each week - gradual shift toward sunrise
- Family dinner by 7:30 PM - NO screens at dining table (TV, phones OFF)
- Weekly oil massage on Saturdays - make it bonding time + health practice
- Create a study corner facing east (Ayurvedic vastu for concentration)

CONVERSATION STARTERS (Don't Pressure, Inspire):
- "What's one healthy thing you did today?" (celebrate small wins)
- "How's your energy level - feeling energetic or tired?" (teach body awareness)
- "What did you enjoy eating today?" (mindful eating discussion)
- AVOID: "Did you finish the roadmap?" or "Why didn't you wake up early?" (creates resistance)

IMPORTANT - DON'T POLICE, INSPIRE:
- Model the behavior yourself - YOU follow Ayurveda too! (children copy parents, not advice)
- Celebrate small wins - even waking 10 minutes earlier is progress
- Don't force if child resists - gentle nudging, not pushing
- Make it fun, not a chore - involve games, stories, rewards
- Involve child in cooking healthy meals (they eat what they make)
- Be patient - habit formation takes 21-66 days

WHEN TO CONSULT DOCTOR:
- Persistent digestive issues, chronic constipation
- Sleep problems lasting more than 2 weeks
- Significant weight loss or gain
- Behavioral changes, depression, anxiety
- Any menstrual irregularities (for girls)
"""
    
    elif role == "Teacher":
        prompt += """
=======================================
TEACHER'S CLASSROOM INTEGRATION IDEAS
=======================================

5-MINUTE MORNING ASSEMBLY ROUTINE:
- Lead whole school in 5 rounds of Surya Namaskar (Sun Salutation)
- Share one Ayurveda fact daily (use provided concepts)
- 2 minutes deep breathing before first period (improves attention, reduces restlessness)
- Weekly "Health Champion" award for students following Ayurvedic practices

MONTHLY CLASSROOM CHALLENGES:
- "Plastic-free Lunch Week" - students bring lunch in steel containers
- "Early to Bed Challenge" - students track sleep times, share experiences
- "Local Foods Festival" - students bring regional healthy snacks to share
- "Screen-Free Sunday" - family activity without phones/TV/computers
- "Gratitude Journal" - write one thing thankful for each day

SUBJECT INTEGRATION IDEAS:
- **Science:** Study medicinal herbs, digestive system, circadian rhythms, nutrition
- **Social Studies:** Ancient Indian medicine history, cultural food practices across states
- **Math:** Calculate nutrition values, measure recipe ingredients, chart meal timings
- **Language:** Learn Sanskrit terminology, write essays about health practices
- **Art:** Draw body clock, seasonal foods, create health posters

BULLETIN BOARD IDEAS:
- Display current season's foods and practices (change every 2 months)
- "Student Success Stories" corner - before/after health improvements
- "Ayurveda Tip of the Week" - rotate weekly
- Body clock visualization with best activities for each time
- Regional foods map of India

SUPPORT STUDENTS IN:
- Creating healthy classroom environment (plants, natural light, ventilation)
- Peer learning groups - students teach each other
- Health monitoring (informal) - notice energy levels, attention spans
- Connecting with parents for home-school consistency
- Organizing health talks by Ayurvedic doctors

TEACHER'S OWN PRACTICE:
- Model the behavior - students observe and copy teachers
- Share your own Ayurveda journey with students
- Maintain your health to have energy for teaching
- Use Ayurvedic stress management for work pressure
"""
    
    # Add current season guidance
    current_season = get_current_season()
    season_data = SEASONS[current_season]
    prompt += f"""
=======================================
SEASONAL GUIDANCE - CURRENT SEASON
=======================================
Season: {season_data['name']}
Months: {season_data['months']}
Dosha Effect: {season_data['dosha']}

FAVOR THESE FOODS: {', '.join(season_data['favor'])}
AVOID THESE: {', '.join(season_data['avoid'])}
RECOMMENDED PRACTICES: {', '.join(season_data['practices'])}

**IMPORTANT:** Integrate these seasonal recommendations throughout the 30-day roadmap. Each week should include seasonal foods and practices appropriate for the current Ritu.
"""
    
    # Add language instructions
    prompt += f"""
=======================================
LANGUAGE REQUIREMENTS ({language}) - CRITICAL
=======================================

Greeting to Use: {lang_config['greeting']}
Encouragement Phrases: {', '.join(lang_config['phrases'])}
Food Name Style: {lang_config['food_style']}
Form of Address: {lang_config['form']}

WRITING INSTRUCTIONS:
{lang_config['instructions']}

**EXTREMELY IMPORTANT:** 
- Generate the ENTIRE 30-day roadmap in {language} language
- Use native script ({language}) throughout for all content
- Keep Sanskrit terms but provide translation in {language}
- Make it feel natural and conversational, like a {language}-speaking Ayurveda teacher is personally guiding {name}
- Use culturally appropriate examples and references familiar to people from {state}

=======================================
FINAL INSTRUCTIONS FOR ROADMAP GENERATION
=======================================

Please generate a complete, detailed, engaging 30-day Ayurveda adoption roadmap based on all the above information. Make it:

1. **Highly Personalized** - Address {name} directly, reference {state}, use {region} foods
2. **Age-Appropriate** - Perfect for {age_group} level
3. **Culturally Relevant** - Authentic to {state} and {region} traditions
4. **Language Perfect** - Written entirely in {language} with warmth and encouragement
5. **Practical & Actionable** - Focus on daily habits, not theory
6. **Seasonally Wise** - Include current season ({season_data['name']}) guidance
7. **Modern Yet Traditional** - Balance ancient wisdom with modern student life
8. **Inspiring & Motivating** - Never preachy, always encouraging

ROADMAP STRUCTURE (30 Days = 4 Weeks):

**Week 1: Morning Routines (Dinacharya)**
- Focus: Wake-up time, tongue scraping, warm water, bathroom habits
- Daily practices gradually introduced
- Build foundation for rest of journey

**Week 2: Mindful Eating (Ahara)**
- Focus: Meal timings, food combinations, eating rules
- Introduce regional foods
- Practice 8 Ahara Vidhi factors

**Week 3: Movement & Rest**
- Focus: Exercise, yoga, sleep schedule
- Natural urges (Adharaniya Vega)
- Body clock alignment

**Week 4: Integration & Lifestyle Balance**
- Focus: Combining all practices
- Seasonal wisdom
- Long-term sustainability
- Family/social integration

FOR EACH DAY, PROVIDE:
1. **Morning Practice** - Specific routine (time, steps, duration)
2. **Food Wisdom** - What to eat, when, why (use regional foods!)
3. **Activity** - Age-appropriate practice or experiment
4. **Evening Routine** - Wind-down practices
5. **Ayurveda Insight** - One key learning for the day
6. **Today's Challenge** - Simple, achievable goal

REMEMBER:
- Keep each day's content concise but complete
- Use {name}'s name frequently for personalization
- Include encouragement and motivation throughout
- Make it feel like a conversation, not a lecture
- Adapt difficulty to {age_group} perfectly

Let's begin this transformational journey! 🌿

Generate the complete 30-day roadmap now in {language} language.
"""
    
    return prompt


def get_age_group_info(class_num):
    """Get age group information based on class number"""
    if class_num <= 4:
        return {
            "mode": "Story Mode",
            "age_range": "6-10 years",
            "practice_duration": "3-5 minutes",
            "features": ["Stories", "Characters", "Games", "Drawing", "Coloring"]
        }
    elif class_num <= 8:
        return {
            "mode": "Explorer Mode",
            "age_range": "11-14 years",
            "practice_duration": "10-15 minutes",
            "features": ["Challenges", "Experiments", "Science", "DIY Projects", "Peer Activities"]
        }
    else:
        return {
            "mode": "Achiever Mode",
            "age_range": "15-18 years",
            "practice_duration": "15-30 minutes",
            "features": ["Exam Support", "Research", "Philosophy", "Independence", "Career Connection"]
        }


def get_current_season():
    """
    Returns current season (Ritu) based on current month
    
    Returns:
        str: Season key from SEASONS dictionary
    """
    from datetime import datetime
    month = datetime.now().month
    
    # Map months to seasons
    if month in [1, 2]:
        return "Shishira"  # Winter (Jan-Feb)
    elif month in [3, 4]:
        return "Vasanta"   # Spring (Mar-Apr)
    elif month in [5, 6]:
        return "Grishma"   # Summer (May-Jun)
    elif month in [7, 8]:
        return "Varsha"    # Monsoon (Jul-Aug)
    elif month in [9, 10]:
        return "Sharad"    # Autumn (Sep-Oct)
    else:  # 11, 12
        return "Hemanta"   # Pre-winter (Nov-Dec)
