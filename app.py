"""
Ayurveda Pathashala - Complete Educational Platform v6.0 ENHANCED
Created by Prof.(Dr.) Prasanna Kulkarni
WARM AYURVEDIC THEME | PREVIEW + COPY + GPT LINK | OPTIMIZED UX
"""

import streamlit as st
import random
import time
from data import *
from utils import generate_prompt, get_age_group_info, get_current_season

st.set_page_config(
    page_title="Ayurveda Pathashala",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ENHANCED CSS - WARM AYURVEDIC THEME
def load_css():
    st.markdown("""
    <style>
    /* Warm Ayurvedic Color Palette */
    :root {
        --saffron: #FF9933;
        --green: #138808;
        --cream: #FFF8E7;
        --dark-green: #166534;
        --gold: #F59E0B;
    }
    
    .main-header {
        text-align: center;
        padding: 2.5rem 0 1.5rem 0;
        background: linear-gradient(135deg, #FF9933 0%, #F59E0B 50%, #FF9933 100%);
        border-radius: 20px;
        margin-bottom: 2rem;
        color: white;
        box-shadow: 0 10px 30px rgba(255, 153, 51, 0.3);
    }
    
    .main-title {
        font-size: 3.8rem;
        font-weight: 800;
        margin: 0;
        text-shadow: 3px 3px 6px rgba(0,0,0,0.4);
        letter-spacing: 2px;
    }
    
    /* Rotating Facts Banner */
    .facts-ticker {
        background: linear-gradient(135deg, #D1FAE5 0%, #A7F3D0 100%);
        border: 2px solid #138808;
        border-radius: 10px;
        padding: 1rem 2rem;
        margin: 1rem 0;
        text-align: center;
        font-size: 1rem;
        font-weight: 600;
        color: #166534;
        box-shadow: 0 4px 15px rgba(19, 136, 8, 0.2);
    }
    
        .sub-header {
        font-size: 1.1rem;
        opacity: 0.95;
        margin-top: 0.5rem;
        font-weight: 500;
    }
    
    /* Prompt Preview Box */
    .prompt-preview-box {
        background: linear-gradient(to bottom, #FFF8E7 0%, #FFF8E7 70%, transparent 100%);
        border: 3px solid #138808;
        border-radius: 15px;
        padding: 1.5rem;
        position: relative;
        overflow: hidden;
        max-height: 200px;
        margin: 1rem 0;
        font-family: 'Courier New', monospace;
        font-size: 0.9rem;
        line-height: 1.6;
        color: #333;
        box-shadow: 0 4px 15px rgba(19, 136, 8, 0.2);
    }
    
    .prompt-preview-box::after {
        content: "";
        position: absolute;
        bottom: 0;
        left: 0;
        right: 0;
        height: 80px;
        background: linear-gradient(to bottom, transparent, #FFF8E7);
        pointer-events: none;
    }
    
    .prompt-preview-text {
        white-space: pre-wrap;
        margin: 0;
    }
    
    /* Action Buttons Container */
    .action-buttons {
        display: flex;
        gap: 1rem;
        margin: 1.5rem 0;
        flex-wrap: wrap;
    }
    
    .copy-button, .gpt-button, .view-button {
        flex: 1;
        min-width: 200px;
        padding: 1rem 2rem;
        border-radius: 10px;
        font-weight: 600;
        font-size: 1rem;
        text-align: center;
        cursor: pointer;
        transition: all 0.3s ease;
        border: none;
        text-decoration: none;
        display: inline-block;
    }
    
    .copy-button {
        background: linear-gradient(135deg, #138808 0%, #15803d 100%);
        color: white;
    }
    
    .copy-button:hover {
        background: linear-gradient(135deg, #15803d 0%, #166534 100%);
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(19, 136, 8, 0.4);
    }
    
    .gpt-button {
        background: linear-gradient(135deg, #FF9933 0%, #F59E0B 100%);
        color: white;
    }
    
    .gpt-button:hover {
        background: linear-gradient(135deg, #F59E0B 0%, #D97706 100%);
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(255, 153, 51, 0.4);
    }
    
    .view-button {
        background: linear-gradient(135deg, #6B7280 0%, #4B5563 100%);
        color: white;
    }
    
    .view-button:hover {
        background: linear-gradient(135deg, #4B5563 0%, #374151 100%);
        transform: translateY(-2px);
    }
    
    /* Full Prompt Expander */
    .full-prompt-container {
        background: #F9FAFB;
        border: 2px solid #D1D5DB;
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        max-height: 500px;
        overflow-y: auto;
        font-family: 'Courier New', monospace;
        font-size: 0.85rem;
        line-height: 1.5;
    }
    
    .char-count {
        text-align: right;
        color: #6B7280;
        font-size: 0.85rem;
        margin-top: 0.5rem;
        font-style: italic;
    }
    
    .compact-card {
        background: linear-gradient(135deg, #FFFFFF 0%, #FFF8E7 100%);
        border: 2px solid #F59E0B;
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(245, 158, 11, 0.1);
    }
    
    @media (prefers-color-scheme: dark) {
        .compact-card {
            background: linear-gradient(135deg, #1f2937 0%, #374151 100%);
            border-color: #F59E0B;
        }
    }
    
    .progress-badge {
        display: inline-block;
        background: linear-gradient(135deg, #138808 0%, #15803d 100%);
        color: white;
        padding: 0.75rem 2rem;
        border-radius: 25px;
        font-weight: 700;
        margin: 1rem 0;
        font-size: 1.1rem;
        box-shadow: 0 4px 15px rgba(19, 136, 8, 0.3);
    }
    
    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #FF9933 0%, #F59E0B 100%);
        color: white;
        font-weight: 700;
        border: none;
        padding: 1rem 2rem;
        border-radius: 12px;
        font-size: 1.2rem;
        transition: all 0.3s ease;
        box-shadow: 0 6px 20px rgba(255, 153, 51, 0.3);
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #F59E0B 0%, #D97706 100%);
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(255, 153, 51, 0.4);
    }
    
    .seasonal-card {
        background: linear-gradient(135deg, rgba(255, 153, 51, 0.1) 0%, rgba(245, 158, 11, 0.1) 100%);
        border: 3px solid #FF9933;
        padding: 2rem;
        margin: 1.5rem 0;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(255, 153, 51, 0.2);
    }
    
    .info-box {
        background: linear-gradient(135deg, #FEF3C7 0%, #FDE68A 100%);
        border-left: 5px solid #F59E0B;
        padding: 1rem 1.5rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
    
    /* Success message styling */
    .success-message {
        background: linear-gradient(135deg, #D1FAE5 0%, #A7F3D0 100%);
        border: 2px solid #138808;
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
        text-align: center;
        font-weight: 600;
        color: #166534;
    }

    /* Comparison Table Styling */
    .comparison-table {
        width: 100%;
        border-collapse: collapse;
        margin: 1.5rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        border-radius: 10px;
        overflow: hidden;
    }
    
    .comparison-table th {
        background: linear-gradient(135deg, #FF9933 0%, #F59E0B 100%);
        color: white;
        padding: 1rem;
        text-align: left;
        font-weight: 700;
        font-size: 1.05rem;
    }
    
    .comparison-table td {
        padding: 0.9rem 1rem;
        border-bottom: 1px solid #E5E7EB;
        font-size: 0.95rem;
    }
    
    .comparison-table tr:nth-child(even) {
        background-color: #FFF8E7;
    }
    
    .comparison-table tr:hover {
        background-color: #FEF3C7;
        transition: background-color 0.2s;
    }
    
    .ayurveda-col {
        color: #138808;
        font-weight: 600;
    }
    
    .modern-col {
        color: #DC2626;
        font-weight: 600;
    }
    
    .impact-col {
        color: #2563EB;
        font-weight: 600;
    }
    
    </style>
    """, unsafe_allow_html=True)

# SESSION STATE
if 'prompt_count' not in st.session_state:
    st.session_state.prompt_count = 0
if 'generated_prompt' not in st.session_state:
    st.session_state.generated_prompt = ""
if 'profile_data' not in st.session_state:
    st.session_state.profile_data = {}
if 'show_full_prompt' not in st.session_state:
    st.session_state.show_full_prompt = False
if 'fact_index' not in st.session_state:
    st.session_state.fact_index = 0
if 'last_fact_time' not in st.session_state:
    st.session_state.last_fact_time = 0

load_css()

# HEADER
st.markdown("""
<div class="main-header">
    <h1 class="main-title">🌿 Ayurveda Pathashala 🌿</h1>
    <p class="sub-header">🙏 Propagating Ayurveda to Smart Minds 🙏</p>
    <p class="sub-header">An AI Initiative by Prof.(Dr.) Prasanna Kulkarni</p>
</div>
""", unsafe_allow_html=True)


# ROTATING FACTS TICKER (Changes every 10 seconds)
current_fact = RESEARCH_FACTS[st.session_state.fact_index % len(RESEARCH_FACTS)]
st.markdown(f"""
<div class="facts-ticker">
    💡 <strong>Research-Backed Fact:</strong> {current_fact}
</div>
""", unsafe_allow_html=True)

# Auto-rotate facts every 10 seconds
current_time = time.time()
if current_time - st.session_state.last_fact_time >= 10:
    st.session_state.fact_index += 1
    st.session_state.last_fact_time = current_time
    st.rerun()

# Daily Tip
daily_tip = random.choice(DAILY_TIPS)
st.markdown(f"""
<div class="info-box">
    💡 <strong>Today's Ayurveda Wisdom:</strong> {daily_tip}
</div>
""", unsafe_allow_html=True)

# Compact info boxes
col_left, col_right = st.columns(2)

with col_left:
    st.markdown("""
    <div style="background: linear-gradient(135deg, #FEF3C7 0%, #FDE68A 100%); 
                border: 3px solid #F59E0B; border-radius: 12px; padding: 1rem; 
                text-align: center; font-size: 0.95rem; box-shadow: 0 4px 15px rgba(245, 158, 11, 0.2);">
        <span style="font-size: 1.5rem;">🌍</span>
        <strong> 3 Languages:</strong> 🇮🇳 EN | 🇮🇳 HI | 🇮🇳 KN
    </div>
    """, unsafe_allow_html=True)

with col_right:
    st.markdown("""
    <div style="background: linear-gradient(135deg, #D1FAE5 0%, #A7F3D0 100%); 
                border: 3px solid #138808; border-radius: 12px; padding: 1rem; 
                text-align: center; font-size: 0.95rem; box-shadow: 0 4px 15px rgba(19, 136, 8, 0.2);">
        <span style="font-size: 1.5rem;">⏱️</span>
        <strong> 2 Minutes:</strong> Generate → Copy → Get Roadmap
    </div>
    """, unsafe_allow_html=True)

# DISCLAIMER
st.warning("""
⚠️ **Educational Purpose Only:** General Ayurvedic lifestyle guidance. NOT medical advice. Consult qualified practitioners for health concerns.
""")

# 7 TABS
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "📝 Create Profile", 
    "📚 Learn Ayurveda", 
    "🍽️ Recipes & Tips",
    "🎯 Common Challenges",
    "🔍 Myth-Busting",
    "🎊 Cultural Wisdom",
    "ℹ️ About"
])

# ========================================
# TAB 1: CREATE PROFILE - ENHANCED UX
# ========================================
with tab1:
    st.header("🌿 Create Your Personalized Ayurveda Profile")
    
    st.markdown('<div class="compact-card">', unsafe_allow_html=True)
    st.subheader("Step 1: Who are you?")
    role = st.radio("Select your role:", ["Student", "Teacher", "Parent"], horizontal=True, key="role")
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="compact-card">', unsafe_allow_html=True)
    st.subheader("Step 2: Tell us about yourself")
    
    col1, col2 = st.columns(2)
    
    with col1:
        name = st.text_input("Your Name", placeholder="Enter your name")
        state_list = sorted(STATES_REGIONS.keys())
        default_state_index = state_list.index("Karnataka")
        state = st.selectbox("Your State/UT", state_list, index=default_state_index)
        
    with col2:
        languages = ["English", "Hindi (हिन्दी)", "Kannada (ಕನ್ನಡ)"]
        language = st.selectbox("Preferred Language", languages, index=0)
        gender = st.radio("Gender", ["Male", "Female"], horizontal=True, key="gender")
    
    class_num = 1
    if role == "Student":
        class_options = [f"Class {i}" for i in range(1, 13)]
        student_class = st.selectbox("Your Class", class_options)
        class_num = int(student_class.split()[1])
        
    elif role == "Teacher":
        col1, col2 = st.columns(2)
        with col1:
            class_from = st.selectbox("Classes Handled - From", [f"Class {i}" for i in range(1, 13)])
            class_from_num = int(class_from.split()[1])
        with col2:
            class_to = st.selectbox("Classes Handled - To", [f"Class {i}" for i in range(1, 13)])
            class_num = int(class_to.split()[1])
        
    elif role == "Parent":
        child_class = st.selectbox("Your Child's Class", [f"Class {i}" for i in range(1, 13)])
        class_num = int(child_class.split()[1])
        child_gender = st.radio("Child's Gender", ["Male", "Female"], horizontal=True, key="child_gender")
        dietary = st.text_input("Any dietary preferences/restrictions?", placeholder="e.g., Vegetarian")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="compact-card">', unsafe_allow_html=True)
    st.subheader("Step 3: Generate Your Personalized Prompt")
    
    if st.button("🌿 GENERATE AYURVEDA PROMPT", type="primary", use_container_width=True):
        if not name:
            st.error("❌ Please enter your name!")
        else:
            profile_data = {
                'role': role,
                'name': name,
                'state': state,
                'language': language,
                'gender': gender,
                'class_num': class_num
            }
            
            if role == "Teacher":
                profile_data['class_from'] = class_from_num
                profile_data['class_to'] = class_num
            elif role == "Parent":
                profile_data['child_gender'] = child_gender
                profile_data['dietary'] = dietary if dietary else ""
            
            st.session_state.profile_data = profile_data
            prompt = generate_prompt(profile_data)
            st.session_state.generated_prompt = prompt
            st.session_state.prompt_count += 1
            st.session_state.show_full_prompt = False  # Reset view
            
            st.markdown("""
            <div class="success-message">
                ✅ Your personalized Ayurveda prompt is ready! Scroll down to copy.
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # ========================================
    # ENHANCED PROMPT DISPLAY - CRITICAL SECTION
    # ========================================
    if st.session_state.generated_prompt:
        st.markdown("---")
        
        # Progress Badge
        st.markdown(f"""
        <div class="progress-badge">
            🎯 Prompt #{st.session_state.prompt_count} Generated Successfully!
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 📋 Your Personalized Ayurveda Prompt")
        
        # PREVIEW BOX - Shows only first 6 lines
        prompt_lines = st.session_state.generated_prompt.split('\n')
        preview_lines = prompt_lines[:6]  # First 6 lines only
        preview_text = '\n'.join(preview_lines)
        
        st.markdown(f"""
        <div class="prompt-preview-box">
            <pre class="prompt-preview-text">{preview_text}</pre>
        </div>
        """, unsafe_allow_html=True)
        
        # Character count
        char_count = len(st.session_state.generated_prompt)
        st.markdown(f"""
        <div class="char-count">
            📊 Prompt Length: {char_count:,} characters
        </div>
        """, unsafe_allow_html=True)
        
        # ACTION BUTTONS ROW
        col1, col2, col3 = st.columns(3)
        
        with col1:
            # Copy button using Streamlit's native functionality
            if st.button("📋 Copy Prompt", use_container_width=True, key="copy_btn"):
                st.code(st.session_state.generated_prompt, language=None)
                st.success("✅ Prompt displayed above - scroll up and copy!")
        
        with col2:
            # Open GPT button
            st.link_button(
                "🚀 Open Ayurveda Pathashala GPT",
                "https://chatgpt.com/g/g-695a368565808191995d4e0e3eabe90e-ayurveda-pathashala-by-prakul",
                use_container_width=True
            )
        
        with col3:
            # Toggle view full prompt
            if st.button("📖 View Full Prompt" if not st.session_state.show_full_prompt else "📕 Hide Full Prompt", 
                        use_container_width=True, 
                        key="toggle_btn"):
                st.session_state.show_full_prompt = not st.session_state.show_full_prompt
        
        # FULL PROMPT SECTION (Collapsible)
        if st.session_state.show_full_prompt:
            st.markdown("---")
            st.markdown("### 📜 Complete Prompt (Advanced View)")
            
            st.markdown(f"""
            <div class="full-prompt-container">
                <pre style="margin: 0; white-space: pre-wrap;">{st.session_state.generated_prompt}</pre>
            </div>
            """, unsafe_allow_html=True)
            
            # Download option
            st.download_button(
                label="💾 Download Prompt as Text File",
                data=st.session_state.generated_prompt,
                file_name=f"ayurveda_prompt_{st.session_state.profile_data.get('name', 'user')}.txt",
                mime="text/plain",
                use_container_width=True
            )
        
        # Instructions
        st.markdown("---")
        st.info("""
        **📌 Next Steps:**
        1. Click **"📋 Copy Prompt"** to see the full prompt and copy it
        2. Click **"🚀 Open Ayurveda Pathashala GPT"** to open the custom GPT
        3. Paste the copied prompt into the GPT chat
        4. Get your personalized 30-day Ayurveda roadmap! 🎯
        
        💡 **Tip:** Click "📖 View Full Prompt" if you want to review or edit the prompt before copying.
        """)

# ========================================
# TAB 2: LEARN AYURVEDA
# ========================================
with tab2:
    st.header("📚 Learn Ayurveda Fundamentals")
    
    st.markdown("""
    <div class="info-box">
        Explore the core principles of Ayurveda that will be part of your personalized roadmap!
    </div>
    """, unsafe_allow_html=True)
    
    # Nitya Sevaniya
    st.markdown('<div class="compact-card">', unsafe_allow_html=True)
    st.subheader("🥘 Nitya Sevaniya Dravya (8 Daily Foods)")
    st.markdown("**These foods can be consumed daily for optimal health:**")
    
    for i, item in enumerate(NITYA_SEVANIYA, 1):
        with st.expander(f"{i}. {item['name']} ({item['sanskrit']})"):
            st.success(f"**Benefit:** {item['benefit']}")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Ahara Vidhi - EXPANDED
    st.markdown('<div class="compact-card">', unsafe_allow_html=True)
    st.subheader("🍽️ Ahara Vidhi (Factors of Eating)")
    st.markdown("**Complete guide to healthy eating - Ancient wisdom + Practical rules:**")
    
    # Separate Sanskrit and non-Sanskrit guidelines
    sanskrit_items = [item for item in AHARA_VIDHI if item['sanskrit']]
    practical_items = [item for item in AHARA_VIDHI if not item['sanskrit']]
    
    st.markdown("**📜 Traditional 8 Ayurvedic Factors:**")
    for i, item in enumerate(sanskrit_items, 1):
        with st.expander(f"{i}. {item['factor']} ({item['sanskrit']})"):
            st.info(f"**Meaning:** {item['meaning']}")
    
    st.markdown("---")
    st.markdown("**✨ Additional Practical Guidelines:**")
    for item in practical_items:
        st.markdown(f"✅ **{item['factor']}:** {item['meaning']}")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Viruddha Ahara
    st.markdown('<div class="compact-card">', unsafe_allow_html=True)
    st.subheader("⚠️ Viruddha Ahara (Incompatible Food Combinations)")
    st.markdown("**Avoid these combinations to prevent toxin formation:**")
    
    for i, item in enumerate(VIRUDDHA_AHARA, 1):
        with st.expander(f"❌ {item['combination']}"):
            st.error(f"**Why avoid:** {item['reason']}")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Natural Urges
    st.markdown('<div class="compact-card">', unsafe_allow_html=True)
    st.subheader("🚫 Adharaniya Vega (Never Suppress These!)")
    st.warning("**Suppressing natural urges leads to serious health issues:**")
    
    for urge in ADHARANIYA_VEGA_ALL:
        st.markdown(f"- {urge}")
    
    st.markdown("**Additional urges (Ages 11+):**")
    for urge in ADHARANIYA_VEGA_CLASS5_PLUS:
        st.markdown(f"- {urge}")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Ayurveda vs Modern - BEAUTIFUL TABLE
    st.markdown('<div class="compact-card">', unsafe_allow_html=True)
    st.subheader("🆚 Ayurveda vs Modern Lifestyle")
    st.markdown("**See the powerful difference between ancient wisdom and modern habits:**")
    
    # Build table HTML properly (without f-string in triple quotes)
    table_rows = ""
    for comparison in AYURVEDA_VS_MODERN:
        ayurveda_val = comparison['ayurveda']
        modern_val = comparison['modern']
        impact_val = comparison['impact']
        table_rows += f'<tr><td class="ayurveda-col">✅ {ayurveda_val}</td><td class="modern-col">❌ {modern_val}</td><td class="impact-col">💡 {impact_val}</td></tr>'
    
    table_html = f'''
    <table class="comparison-table">
        <thead>
            <tr>
                <th>🌿 Ayurvedic Practice</th>
                <th>📱 Modern Habit</th>
                <th>💡 Impact/Benefit</th>
            </tr>
        </thead>
        <tbody>
            {table_rows}
        </tbody>
    </table>
    '''
    
    st.markdown(table_html, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Body Clock
    st.markdown('<div class="compact-card">', unsafe_allow_html=True)
    st.subheader("⏰ Ayurvedic Body Clock")
    st.markdown("**Align your activities with nature's rhythm:**")
    
    for period, details in BODY_CLOCK.items():
        with st.expander(f"{details['time']} - {period}"):
            st.markdown(f"**Dominant Energy:** {details['energy']}")
            st.success(f"**Best for:** {details['best_for']}")
            st.error(f"**Avoid:** {details['avoid']}")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Current Season
    current_season = get_current_season()
    season_info = SEASONS[current_season]
    
    st.markdown('<div class="seasonal-card">', unsafe_allow_html=True)
    st.subheader(f"🌤️ Current Season: {season_info['name']}")
    st.markdown(f"**Months:** {season_info['months']}")
    st.markdown(f"**Dosha Effect:** {season_info['dosha']}")
    st.markdown("")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### ✅ Favor:")
        st.markdown(f"{', '.join(season_info['favor'])}")
    with col2:
        st.markdown("#### ❌ Avoid:")
        st.markdown(f"{', '.join(season_info['avoid'])}")
    
    st.markdown("")
    st.markdown("#### 🧘 Practices:")
    st.markdown(f"{', '.join(season_info['practices'])}")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # All 6 Seasons
    st.markdown("---")
    st.subheader("📅 All 6 Seasons (Ritus)")
    for season_name, season_data in SEASONS.items():
        with st.expander(f"{season_data['name']} - {season_data['months']}"):
            st.markdown(f"""
            **Dosha:** {season_data['dosha']}  
            **Favor:** {', '.join(season_data['favor'])}  
            **Avoid:** {', '.join(season_data['avoid'])}  
            **Practices:** {', '.join(season_data['practices'])}
            """)

# ========================================
# TAB 3: RECIPES
# ========================================
with tab3:
    st.header("🍽️ Regional Recipes & Food Tips")
    
    st.markdown("""
    <div class="info-box">
        Traditional recipes from across India - simple, healthy, and delicious!
    </div>
    """, unsafe_allow_html=True)
    
    # Regional Recipes
    st.subheader("🗺️ Regional Recipes")
    
    for region, recipe_list in RECIPES.items():
        st.markdown(f"### {region} Region")
        for recipe in recipe_list:
            with st.expander(f"{recipe['icon']} {recipe['name']}"):
                st.markdown(f"**Ingredients:** {', '.join(recipe['ingredients'])}")
                st.markdown(f"**Method:** {recipe['method']}")
                st.success(f"**Benefits:** {recipe['benefits']}")
        st.markdown("---")

# ========================================
# TAB 4: CHALLENGES
# ========================================
with tab4:
    st.header("🎯 Common Student Challenges - Ayurveda Solutions")
    
    st.markdown("""
    <div class="info-box">
        Natural, healthy solutions from Ayurveda. No pills, no side effects!
    </div>
    """, unsafe_allow_html=True)
    
    for challenge in STUDENT_CHALLENGES:
        with st.expander(f"⚡ {challenge['challenge']}"):
            st.markdown("**Ayurvedic Solutions:**")
            for solution in challenge['solutions']:
                st.markdown(f"✅ {solution}")

# ========================================
# TAB 5: MYTHS
# ========================================
with tab5:
    st.header("🔍 Ayurveda Myths - BUSTED!")
    
    st.markdown("""
    <div class="info-box">
        Let's clear up common misconceptions about Ayurveda!
    </div>
    """, unsafe_allow_html=True)
    
    for i, myth_item in enumerate(AYURVEDA_MYTHS, 1):
        with st.expander(f"Myth #{i}: {myth_item['myth']}", expanded=(i==1)):
            st.error(f"❌ **MYTH:** {myth_item['myth']}")
            st.success(f"✅ **TRUTH:** {myth_item['truth']}")

# ========================================
# TAB 6: CULTURAL WISDOM
# ========================================
with tab6:
    st.header("🎊 Cultural Wisdom - Indian Traditions & Ayurveda")
    
    st.markdown("""
    <div class="info-box">
        Explore India's rich cultural practices rooted in Ayurvedic wisdom!
    </div>
    """, unsafe_allow_html=True)
    
    # Seasonal Wisdom
    st.markdown("## 🗺️ Seasonal Wisdom Across India")
    
    for ritu_key, ritu_data in SEASONAL_WISDOM.items():
        with st.expander(f"{ritu_data['name']} - {ritu_data['months']}"):
            st.markdown(f"**Dosha Effect:** {ritu_data['dosha']}")
            st.markdown("")
            
            st.markdown("### 🌏 Regional Practices:")
            for region, practice in ritu_data['practices'].items():
                st.markdown(f"**{region}:** {practice}")
            
            st.markdown("")
            st.success(f"**Why:** {ritu_data['why']}")
            
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**✅ Favor:**")
                for item in ritu_data['favor']:
                    st.markdown(f"- {item}")
            with col2:
                st.markdown("**❌ Avoid:**")
                for item in ritu_data['avoid']:
                    st.markdown(f"- {item}")
    
    st.markdown("---")
    
    # Festivals
    st.markdown("## 🎉 Festivals & Health")
    
    for festival in FESTIVALS_HEALTH:
        with st.expander(f"🎊 {festival['festival']} - {festival['month']}"):
            st.markdown(f"**Traditional Food:** {festival['food']}")
            st.success(f"**Ayurvedic Wisdom:** {festival['ayurveda']}")
            st.caption(f"📍 Regions: {festival['regions']}")
    
    st.markdown("---")
    
    # Grandma Wisdom
    st.markdown("## 👵 Grandmother's Kitchen Wisdom")
    
    for region, wisdom_list in GRANDMA_WISDOM.items():
        with st.expander(f"🏠 {region}"):
            for wisdom in wisdom_list:
                st.markdown(f"✅ {wisdom}")
    
    st.markdown("---")
    
    # Smart Choices
    st.markdown("## 🆚 Smart Food Choices")
    
    for choice in SMART_CHOICES:
        col1, col2, col3 = st.columns([1, 1, 1.2])
        with col1:
            st.markdown(f"❌ **{choice['modern']}**")
        with col2:
            st.markdown(f"✅ **{choice['traditional']}**")
        with col3:
            st.success(f"💡 {choice['difference']}")
        st.markdown("---")
    
    st.markdown("---")
    
    # Tiffin Ideas
    st.markdown("## 🎒 Seasonal Tiffin Ideas")
    
    for season, tiffin_data in HEALTHY_TIFFIN.items():
        with st.expander(f"📅 {season} Tiffin"):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**✅ Good Choices:**")
                for item in tiffin_data['good']:
                    st.markdown(f"- {item}")
            with col2:
                st.markdown("**❌ Avoid:**")
                for item in tiffin_data['avoid']:
                    st.markdown(f"- {item}")
            st.success(f"**Why:** {tiffin_data['why']}")
    
    st.markdown("---")
    
    # Food Calendar
    st.markdown("## 📅 Monthly Food Calendar")
    
    for month, data in FOOD_CALENDAR.items():
        with st.expander(f"{month} - {data['season']}"):
            st.markdown(f"**Favor:** {', '.join(data['favor'])}")
            if data['festival']:
                st.markdown(f"**Festival:** {data['festival']}")
            st.markdown(f"**Practice:** {data['practice']}")

# ========================================
# TAB 7: ABOUT
# ========================================
with tab7:
    st.header("ℹ️ About Ayurveda Pathashala")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        ### 🌿 Our Mission
        
        Bringing ancient Ayurvedic wisdom to young minds in their mother tongue,
        making healthy living accessible, practical, and culturally relevant.
        
        ### 👨‍⚕️ Created By
        
        **Prof.(Dr.) Prasanna Kulkarni**  
        M.D.(Ay), M.S (Data Science), PGDDS (IIIT-Bangalore)  
        Sri Kalabyraveshwara Swamy Ayurvedic Medical College, Bangalore
        
        ### 🎯 What We Offer
        
        - 📋 Personalized 30-day Ayurveda roadmaps
        - 🎓 Age-appropriate content (Class 1-12)
        - 🗺️ Region-specific foods and practices
        - 🌍 3 major Indian languages
        - 🎊 Cultural wisdom integration
        - 🧘 Practical, science-backed guidance
        
        ### 🔗 Connect With Us
        
        - **LinkedIn:** [Dr. Prasanna Kulkarni](https://www.linkedin.com/in/drprasannakulkarni/)
        - **Website:** [Atharva Ayurtech](https://atharvaayurtech.com/)
        - **Email:** prasanna4ai@gmail.com
        
        ### ⚠️ Important Disclaimer
        
        This platform provides educational information only. It is NOT a substitute
        for professional medical advice, diagnosis, or treatment. Always consult
        qualified Ayurvedic practitioners for personalized health guidance.
        
        ---
        
        **"स्वस्थस्य स्वास्थ्य रक्षणं आतुरस्य विकार प्रशमनं च"**  
        *"Protecting the health of the healthy and alleviating disorders of the diseased"*
        """)
    
    with col2:
        st.markdown(f"""
        ### 📊 Platform Features
        
        ✅ 3 Languages (EN/HI/KN)  
        ✅ 36 States & UTs  
        ✅ Class 1-12 Coverage  
        ✅ Gender-specific Guidance  
        ✅ Regional Recipes  
        ✅ 6 Seasonal Ritus  
        ✅ Cultural Festivals  
        ✅ Myth-Busting  
        ✅ Body Clock Wisdom  
        ✅ Student Challenges  
        
        ### 📈 Impact
        
        🎯 **{st.session_state.prompt_count} Personalized Prompts Generated**
        
        ### 💡 Research-Backed
        
        Modern science supports:
        - 🔬 Turmeric reduces inflammation
        - ☀️ Morning sunlight improves sleep
        - 🍽️ Mindful eating reduces obesity
        - 🧘 Pranayama lowers stress hormones
        - 🌿 Ashwagandha reduces anxiety
        - 🥛 Warm milk aids sleep quality
        
        ### 🙏 Acknowledgments
        
        Built with ancient wisdom,
        modern technology, and
        dedication to serve the
        Ayurvedic community.
        """)

# FOOTER
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 2.5rem 0; 
            background: linear-gradient(135deg, #FFF8E7 0%, #FDE68A 100%);
            border-radius: 15px; border: 2px solid #F59E0B;">
    <p style="font-size: 1.1rem; font-weight: 600; color: #333; margin: 0.5rem 0;">
        Made with 🌿 by Prof.(Dr.) Prasanna Kulkarni
    </p>
    <p style="color: #666; margin: 0.5rem 0;">
        Sri Kalabyraveshwara Swamy Ayurvedic Medical College, Bangalore
    </p>
    <p style="color: #666; margin: 0.5rem 0;">
        <strong>Version 6.0 ENHANCED</strong> | 
        <a href="https://atharvaayurtech.com/" style="color: #138808; text-decoration: none; font-weight: 600;">
            atharvaayurtech.com
        </a>
    </p>
</div>
""", unsafe_allow_html=True)
