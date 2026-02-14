# 🌿 Ayurveda Pathashala v7.0

**An AI Initiative by Prof.(Dr.) Prasanna Kulkarni**  
*Sri Kalabyraveshwara Swamy Ayurvedic Medical College, Bangalore*

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://ayurveda-pathashala.streamlit.app)

---

## 🎯 About

Ayurveda Pathashala is an AI-powered educational platform that generates personalized prompts for creating 30-day Ayurvedic lifestyle adoption roadmaps. The app works with a Custom GPT to deliver age-appropriate, region-specific, and culturally authentic Ayurvedic guidance.

**Target Audience:**
- 🎓 **Students** (Class 1-12)
- 👨‍🏫 **Teachers** (Classroom integration)
- 👨‍👩‍👧‍👦 **Parents** (Family wellness)

---

## ✨ Key Features

### 🎨 **Beautiful User Experience**
- 🟠 Warm Ayurvedic color theme (Saffron & Green)
- 📊 **Rotating Research Facts** - 30 science-backed facts (changes every 10 seconds)
- 📋 Beautiful comparison tables with color-coded columns
- 📱 Fully responsive design
- 💾 One-click prompt download

### 🌍 **Comprehensive Coverage**
- **3 Languages:** English, Hindi (हिन्दी), Kannada (ಕನ್ನಡ)
- **36 States & UTs:** Complete India coverage
- **State-specific personalization:** Local foods, festivals, and cultural practices
- **6 Regions:** South, North, West, East, Northeast, Himalayan

### 📚 **Rich Educational Content**
- **72 Traditional Recipes** (12 per region)
- **20 Smart Food Choices** (kid-focused, age 8+)
- **30 Research-Backed Facts** (rotating display)
- **18 Ahara Vidhi Guidelines** (eating factors)
- **7 Viruddha Ahara** (incompatible foods)
- **6 Seasonal Ritus** (complete guidance)
- **Ayurveda Body Clock** (circadian rhythm)

### 🎯 **Role-Specific Features**

**For Students:**
- 📖 Age-appropriate content (Story/Explorer/Achiever modes)
- 📝 Exam stress management (Class 10 & 12 focus)
- 🧠 Brain-boosting study schedule (4-6 AM optimal)
- 🌱 Modern lifestyle cautions (processed foods, plastic, chemicals)
- 🩸 Menstrual guidance (Female, Age 12+, sensitive & educational)

**For Parents:**
- 🍳 Kitchen change recommendations (plastic → steel/copper)
- 👪 Family routine support (sleep, meals, oil massage)
- 💬 Conversation starters ("Don't police, inspire!")
- 📋 Weekly implementation tips

**For Teachers:**
- 🏫 Classroom integration ideas (5-min assembly routines)
- 🎯 Monthly challenges (Plastic-free lunch, Early to bed)
- 📊 Subject integration (Science, Social, Math, Language)
- 📌 Bulletin board suggestions

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/ayurveda-pathashala.git
cd ayurveda-pathashala
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the app**
```bash
streamlit run app.py
```

4. **Open in browser**
- Automatically opens at `http://localhost:8501`

---

## 📁 Project Structure

```
ayurveda-pathashala/
├── app.py              # Main Streamlit application (990 lines)
├── data.py             # All data structures (40KB, 450+ lines)
├── utils.py            # Prompt generation logic (500+ lines)
├── requirements.txt    # Python dependencies (just Streamlit!)
└── README.md          # This file
```

---

## 🔗 Custom GPT Integration

The app generates prompts for use with our Custom GPT:

**🤖 Ayurveda Pathashala by PraKul**  
🔗 [Open Custom GPT](https://chatgpt.com/g/g-695a368565808191995d4e0e3eabe90e-ayurveda-pathashala-by-prakul)

### User Flow:
```
1. Fill profile (2 minutes)
   ↓
2. Generate personalized prompt
   ↓
3. Copy prompt (one click)
   ↓
4. Open Custom GPT (one click)
   ↓
5. Paste & get 30-day roadmap! 🎉
```

---

## 📊 Data & Statistics

### Content Volume:
- **72 Regional Recipes** - Traditional healthy recipes
  - South: 12 (Ragi Malt, Idli, Sambar, Rasam, etc.)
  - North: 12 (Sattu, Bajra Roti, Lassi, etc.)
  - West: 12 (Kokum, Jowar Bhakri, etc.)
  - East: 12 (Panta Bhat, Sukto, etc.)
  - Northeast: 12 (Ginger Tea, Bamboo Shoot, etc.)
  - Himalayan: 12 (Kahwa, Thukpa, Momos, etc.)

- **20 Smart Food Choices**
  - Modern vs Traditional comparisons
  - Focused on children (age 8+)
  - Examples: Chips → Roasted chana, Cold drinks → Lassi

- **30 Research-Backed Facts**
  - Rotating ticker (changes every 10 seconds)
  - Science-backed benefits
  - Examples: "Turmeric reduces inflammation by 58%", "Morning sunlight improves sleep by 46%"

- **36 State-Specific Highlights**
  - Unique foods, festivals, and specialties for each state
  - Examples: Karnataka → Ragi + Ugadi, Kerala → Coconut + Onam

### Core Ayurveda Content:
- **8 Nitya Sevaniya** (Daily foods)
- **18 Ahara Vidhi** (Eating guidelines - merged traditional + practical)
- **7 Viruddha Ahara** (Incompatible combinations)
- **11 Adharaniya Vega** (Natural urges)
- **6 Seasonal Ritus** (Complete seasonal guidance)
- **10 Ayurveda vs Modern** (Lifestyle comparisons)

---

## 🎓 Age-Based Learning Modes

| Class | Age | Mode | Practice Duration | Key Features |
|-------|-----|------|-------------------|--------------|
| **1-4** | 6-10 | 📖 Story Mode | 3-5 min | Characters (Ayur, Surya, Ajji, Yogi), Games, Drawing |
| **5-8** | 11-14 | 🔍 Explorer Mode | 10-15 min | Challenges, Experiments, Science explanations |
| **9-12** | 15-18 | 🎯 Achiever Mode | 15-30 min | Exam prep, Brain foods, Study schedule, Career focus |

---

## 🌡️ Seasonal Wisdom (6 Ritus)

| Season | Months | Dosha | Favor | Avoid |
|--------|--------|-------|-------|-------|
| **Shishira** (Winter) | Jan-Feb | Kapha | Sesame, Jaggery, Warm foods | Cold foods |
| **Vasanta** (Spring) | Mar-Apr | Kapha | Bitter foods, Honey | Heavy foods |
| **Grishma** (Summer) | May-Jun | Pitta | Fruits, Coconut, Cooling | Spicy, Hot |
| **Varsha** (Monsoon) | Jul-Aug | Vata | Warm, Ginger | Raw, Cold |
| **Sharad** (Autumn) | Sep-Oct | Pitta | Bitter, Cooling | Spicy, Oils |
| **Hemanta** (Pre-winter) | Nov-Dec | Vata | Ghee, Nuts, Nourishing | Light, Fasting |

---

## 🕐 Ayurvedic Body Clock

| Time | Energy | Best For | Avoid |
|------|--------|----------|-------|
| **4-6 AM** | Vata | Study, Meditation | Heavy meals |
| **6-10 AM** | Kapha | Breakfast, Exercise | Sleeping |
| **10 AM-2 PM** | Pitta | **Main Meal**, Work | Skipping lunch |
| **2-6 PM** | Vata | Creative work | Heavy meals |
| **6-10 PM** | Kapha | Light dinner | Late eating |
| **10 PM-2 AM** | Pitta | **Sleep** (repair) | Staying awake |

---

## 🔬 Research-Backed Benefits

Our rotating facts ticker displays science-backed Ayurveda benefits:

- 🔬 Turmeric reduces inflammation by 58%
- ☀️ Morning sunlight improves sleep quality by 46%
- 🍽️ Mindful eating reduces obesity risk by 35%
- 🧘 Pranayama lowers stress hormones by 40%
- 🌿 Ashwagandha reduces anxiety by 44%
- 🥛 Warm milk aids sleep (tryptophan → melatonin)
- 🫚 Ginger reduces nausea within 20 minutes
- ...and 23 more facts!

---

## 🎨 App Tabs

1. **📝 Create Profile** - Generate personalized prompt
2. **📚 Learn Ayurveda** - Core concepts & body clock
3. **🍽️ Recipes & Tips** - 72 regional recipes
4. **🎯 Common Challenges** - Student-specific solutions
5. **🔍 Myth-Busting** - Ayurveda misconceptions cleared
6. **🎊 Cultural Wisdom** - Festivals, traditions, grandma's wisdom
7. **ℹ️ About** - Platform info & research facts

---

## 🔐 Privacy & Safety

- ✅ **No data storage** - All processing client-side
- ✅ **No login required** - Instant access
- ✅ **Child-safe content** - Age-appropriate filtering
- ✅ **Educational only** - Not medical advice
- ✅ **Open source** - Transparent code

---

## ⚠️ Disclaimer

**Educational Purpose Only**

This platform provides general Ayurvedic lifestyle guidance for healthy individuals. It is NOT a substitute for professional medical advice, diagnosis, or treatment. Always consult qualified Ayurvedic practitioners or healthcare professionals for:
- Specific health concerns
- Medical conditions
- Personalized treatment plans
- Pregnancy/lactation guidance
- Children with health issues

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit 1.28+
- **Language:** Python 3.8+
- **Deployment:** Streamlit Cloud
- **AI Integration:** OpenAI Custom GPT

---

## 🌟 What's New in v7.0

### ✨ Major Enhancements:
1. **72 Traditional Recipes** (12 per region) - 10x increase!
2. **30 Rotating Research Facts** - Science-backed education
3. **20 Smart Food Choices** - Kid-focused comparisons
4. **18 Ahara Vidhi Guidelines** - Merged eating wisdom
5. **State-Specific Personalization** - 36 states covered
6. **Beautiful Comparison Table** - Ayurveda vs Modern
7. **Enhanced Copy Functionality** - One-click, bigger button
8. **Warm Ayurvedic Theme** - Professional saffron & green design

### 🔧 Technical Improvements:
- Fixed EATING_RULES merger with AHARA_VIDHI
- Removed "Charaka Samhita" citation as requested
- Optimized prompt generation (3000-10000 chars)
- Better HTML table rendering
- Improved mobile responsiveness

---

## 📈 Future Roadmap

- [ ] Add more languages (Tamil, Telugu, Malayalam)
- [ ] Video tutorials for practices
- [ ] Downloadable PDF roadmaps
- [ ] Progress tracking feature
- [ ] Community sharing platform
- [ ] Integration with health tracking apps

---

## 🙏 Acknowledgments

- **Traditional Ayurvedic Texts:** Charaka Samhita, Sushruta Samhita, Ashtanga Hridaya
- **Institution:** Sri Kalabyraveshwara Swamy Ayurvedic Medical College, Bangalore
- **Framework:** Streamlit team for the amazing platform
- **AI Partner:** OpenAI for Custom GPT capabilities
- **Inspiration:** Thousands of years of Ayurvedic wisdom

---

## 📞 Contact & Support

- **Creator:** Prof.(Dr.) Prasanna Kulkarni
- **Credentials:** M.D.(Ay), M.S (Data Science), PGDDS (IIIT-Bangalore)
- **LinkedIn:** [Dr. Prasanna Kulkarni](https://www.linkedin.com/in/drprasannakulkarni/)
- **Website:** [Atharva Ayurtech](https://atharvaayurtech.com/)
- **Email:** prasanna4ai@gmail.com

---

## 📜 License

This project is created for educational purposes. Feel free to use and share with proper attribution.

---

## 🌟 Star This Repo!

If you find this project helpful, please ⭐ star this repository to show your support!

---

*"स्वस्थस्य स्वास्थ्य रक्षणं आतुरस्य विकार प्रशमनं च"*  
*"Protecting the health of the healthy and alleviating disorders of the diseased"*

---

<div align="center">

### 🌿 **Ayurveda Pathashala** 🌿
**Bringing Ancient Wisdom to Young Minds**

Made with ❤️ and 🌿 by Dr. Prasanna Kulkarni

[🚀 Live Demo](https://ayurveda-pathashala.streamlit.app) | [📖 Documentation](https://github.com/YOUR_USERNAME/ayurveda-pathashala) | [💬 Contact](mailto:prasanna4ai@gmail.com)

</div>
