import streamlit as st
import random

# Page configuration
st.set_page_config(
    page_title="WaterBuddy - Your Daily Hydration Companion",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for dark theme
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background: linear-gradient(180deg, #e0f2fe 0%, #bae6fd 50%, #7dd3fc 100%);
    }
    
    /* Dark cards */
    .dark-card {
        background-color: #1a1a1a;
        border: 2px solid #374151;
        border-radius: 20px;
        padding: 30px;
        color: white;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3);
    }
    
    /* Feature cards */
    .feature-card {
        padding: 15px;
        border-radius: 12px;
        margin-bottom: 10px;
        border: 2px solid;
    }
    
    /* Buttons */
    .stButton > button {
        width: 100%;
        border-radius: 12px;
        font-weight: bold;
        padding: 12px 24px;
        border: none;
        transition: all 0.3s;
        font-size: 18px;
    }
    
    /* Progress bar */
    .stProgress > div > div > div {
        background: linear-gradient(to right, #60a5fa, #22d3ee, #14b8a6);
    }
    
    /* Headers */
    h1 {
        color: #60a5fa !important;
        text-align: center;
    }
    
    h2 {
        color: #60a5fa !important;
    }
    
    h3 {
        color: #60a5fa !important;
    }
    
    /* Stat boxes */
    .stat-box {
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        border: 2px solid;
        margin: 10px 0;
    }
    
    .blue-box {
        background-color: rgba(59, 130, 246, 0.2);
        border-color: #3b82f6;
    }
    
    .green-box {
        background-color: rgba(16, 185, 129, 0.2);
        border-color: #10b981;
    }
    
    .orange-box {
        background-color: rgba(249, 115, 22, 0.2);
        border-color: #f97316;
    }
    
    .purple-box {
        background-color: rgba(168, 85, 247, 0.2);
        border-color: #a855f7;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'screen' not in st.session_state:
    st.session_state.screen = 'welcome'
if 'age_group' not in st.session_state:
    st.session_state.age_group = '19-50'
if 'daily_goal' not in st.session_state:
    st.session_state.daily_goal = 2500
if 'total_intake' not in st.session_state:
    st.session_state.total_intake = 0
if 'last_milestone' not in st.session_state:
    st.session_state.last_milestone = 0
if 'show_celebration' not in st.session_state:
    st.session_state.show_celebration = False

# Age-based goals
age_goals = {
    '6-12': 1600,
    '13-18': 2000,
    '19-50': 2500,
    '51-64': 2200,
    '65+': 2000
}

# Hydration tips
hydration_tips = [
    "💧 Drink water before meals for better digestion",
    "🌅 Start your day with a glass of water",
    "🏃 Drink water before, during, and after exercise",
    "⏰ Set reminders to drink water regularly",
    "🥤 Keep a water bottle with you at all times",
    "🍋 Add lemon or cucumber for flavor variety",
    "☕ Balance caffeine intake with extra water"
]

if 'current_tip' not in st.session_state:
    st.session_state.current_tip = random.choice(hydration_tips)

# Helper functions
def get_percentage():
    return min((st.session_state.total_intake / st.session_state.daily_goal) * 100, 100)

def get_remaining():
    return max(st.session_state.daily_goal - st.session_state.total_intake, 0)

def get_mascot_mood():
    percentage = get_percentage()
    if percentage >= 100:
        return "🎉"
    elif percentage >= 75:
        return "😊"
    elif percentage >= 50:
        return "🙂"
    elif percentage >= 25:
        return "😐"
    else:
        return "😴"

def get_mascot_message():
    percentage = get_percentage()
    if percentage >= 100:
        return "🏆 100% HYDRATION HERO! Amazing job!"
    elif percentage >= 75:
        return "🌟 Almost there! You're doing fantastic!"
    elif percentage >= 50:
        return "💪 Great job! Keep sipping!"
    elif percentage >= 25:
        return "👍 Good start! Keep going!"
    else:
        return "🎯 Let's start hydrating! You can do it!"

def add_water(amount):
    st.session_state.total_intake += amount
    new_percentage = get_percentage()
    
    if new_percentage >= 100 and st.session_state.last_milestone < 100:
        st.session_state.show_celebration = True
        st.session_state.last_milestone = 100
        st.balloons()
    elif new_percentage >= 75 and st.session_state.last_milestone < 75:
        st.session_state.last_milestone = 75
    elif new_percentage >= 50 and st.session_state.last_milestone < 50:
        st.session_state.last_milestone = 50
    elif new_percentage >= 25 and st.session_state.last_milestone < 25:
        st.session_state.last_milestone = 25

def increase_goal():
    st.session_state.daily_goal += 100

def reset_to_customize():
    st.session_state.total_intake = 0
    st.session_state.last_milestone = 0
    st.session_state.show_celebration = False
    st.session_state.screen = 'goalSet'

def change_screen(screen_name):
    st.session_state.screen = screen_name

# WELCOME SCREEN
if st.session_state.screen == 'welcome':
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("<div style='text-align: center; margin-top: 50px;'>", unsafe_allow_html=True)
        st.markdown("# 💧 WaterBuddy")
        st.markdown("### Your Daily Hydration Companion")
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("## ✨ Features")
        
        st.markdown("""
        <div style='background-color: rgba(59, 130, 246, 0.2); border: 2px solid #3b82f6; border-radius: 12px; padding: 15px; margin-bottom: 10px;'>
            <h4 style='color: #60a5fa; margin: 0;'>✅ Age-Based Goals</h4>
            <p style='color: #93c5fd; margin: 5px 0 0 0;'>Personalized daily hydration targets based on your age group</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background-color: rgba(6, 182, 212, 0.2); border: 2px solid #06b6d4; border-radius: 12px; padding: 15px; margin-bottom: 10px;'>
            <h4 style='color: #22d3ee; margin: 0;'>✅ Quick Logging</h4>
            <p style='color: #67e8f9; margin: 5px 0 0 0;'>Add water intake with one tap using quick-add buttons</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background-color: rgba(20, 184, 166, 0.2); border: 2px solid #14b8a6; border-radius: 12px; padding: 15px; margin-bottom: 10px;'>
            <h4 style='color: #2dd4bf; margin: 0;'>✅ Real-Time Progress</h4>
            <p style='color: #5eead4; margin: 5px 0 0 0;'>Visual progress bar and live feedback as you hydrate</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background-color: rgba(168, 85, 247, 0.2); border: 2px solid #a855f7; border-radius: 12px; padding: 15px; margin-bottom: 10px;'>
            <h4 style='color: #c084fc; margin: 0;'>✅ Friendly Mascot</h4>
            <p style='color: #d8b4fe; margin: 5px 0 0 0;'>Encouraging messages and reactions to keep you motivated</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background-color: rgba(236, 72, 153, 0.2); border: 2px solid #ec4899; border-radius: 12px; padding: 15px; margin-bottom: 10px;'>
            <h4 style='color: #f9a8d4; margin: 0;'>✅ Daily Tips</h4>
            <p style='color: #fbcfe8; margin: 5px 0 0 0;'>Expert hydration tips to improve your health habits</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        if st.button("Get Started ➡️", use_container_width=True, type="primary"):
            change_screen('ageSelect')
            st.rerun()

# AGE SELECTION SCREEN
elif st.session_state.screen == 'ageSelect':
    if st.button("⬅️ Back", key="back_age"):
        change_screen('welcome')
        st.rerun()
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("<div style='text-align: center;'>", unsafe_allow_html=True)
        st.markdown("# 💧 WaterBuddy")
        st.markdown("### Step 1 of 2: Select Your Age Group")
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("#### Choose your age group to get personalized recommendations")
        
        age_options = {
            '6-12': ('Children (6-12 years)', 1600),
            '13-18': ('Teens (13-18 years)', 2000),
            '19-50': ('Adults (19-50 years)', 2500),
            '51-64': ('Adults (51-64 years)', 2200),
            '65+': ('Seniors (65+ years)', 2000)
        }
        
        for key, (label, goal) in age_options.items():
            if st.session_state.age_group == key:
                st.markdown(f"""
                <div style='background-color: rgba(59, 130, 246, 0.3); border: 3px solid #3b82f6; 
                border-radius: 12px; padding: 15px; margin-bottom: 10px;'>
                    <div style='display: flex; justify-content: space-between; align-items: center;'>
                        <div>
                            <h4 style='color: white; margin: 0;'>{label}</h4>
                            <p style='color: #93c5fd; margin: 5px 0 0 0;'>Recommended: {goal}ml/day</p>
                        </div>
                        <span style='font-size: 24px;'>✅</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                if st.button(f"{label} - Recommended: {goal}ml/day", key=f"age_{key}", use_container_width=True):
                    st.session_state.age_group = key
                    st.session_state.daily_goal = age_goals[key]
                    st.rerun()
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        if st.button("Continue ➡️", use_container_width=True, type="primary"):
            change_screen('goalSet')
            st.rerun()

# GOAL SETTING SCREEN
elif st.session_state.screen == 'goalSet':
    if st.button("⬅️ Back", key="back_goal"):
        change_screen('ageSelect')
        st.rerun()
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("<div style='text-align: center;'>", unsafe_allow_html=True)
        st.markdown("# 💧 WaterBuddy")
        st.markdown("### Step 2 of 2: Set Your Daily Goal")
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("#### Customize Your Daily Hydration Goal")
        
        st.markdown(f"""
        <div style='background-color: rgba(59, 130, 246, 0.2); border: 2px solid #3b82f6; 
        border-radius: 12px; padding: 20px; text-align: center; margin-bottom: 20px;'>
            <p style='color: #93c5fd; margin: 0;'>💡 Based on your age group, we recommend:</p>
            <h2 style='color: #60a5fa; margin: 10px 0 0 0;'>{age_goals[st.session_state.age_group]}ml per day</h2>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background-color: #1f2937; border: 2px solid #4b5563; 
        border-radius: 12px; padding: 20px; margin-bottom: 20px;'>
            <p style='color: #9ca3af; margin-bottom: 15px;'>Adjust your goal (can only increase):</p>
        """, unsafe_allow_html=True)
        
        col_a, col_b = st.columns([3, 1])
        with col_a:
            st.markdown(f"""
            <div style='text-align: center;'>
                <h1 style='color: #22d3ee; font-size: 48px; margin: 0;'>{st.session_state.daily_goal}</h1>
                <p style='color: #67e8f9; font-size: 18px; margin: 5px 0 0 0;'>ml/day</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col_b:
            if st.button("➕", key="increase", use_container_width=True):
                increase_goal()
                st.rerun()
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background-color: rgba(168, 85, 247, 0.2); border: 2px solid #a855f7; 
        border-radius: 12px; padding: 15px; margin-bottom: 20px;'>
            <p style='color: #d8b4fe; margin: 0;'>ℹ️ Click the + button to increase your goal by 100ml. Stay hydrated and healthy!</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("Start Tracking ➡️", use_container_width=True, type="primary"):
            change_screen('main')
            st.rerun()

# MAIN APP SCREEN
elif st.session_state.screen == 'main':
    if st.button("⬅️ Back", key="back_main"):
        change_screen('goalSet')
        st.rerun()
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Header
    st.markdown("<div style='text-align: center;'>", unsafe_allow_html=True)
    st.markdown("# 💧 WaterBuddy")
    st.markdown("### Your Daily Hydration Companion")
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Main content
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🌞 Today's Progress")
        
        st.markdown(f"""
        <div class='stat-box blue-box'>
            <p style='color: #93c5fd; margin: 0; font-size: 14px;'>Daily Goal</p>
            <h2 style='color: #60a5fa; margin: 5px 0 0 0;'>{st.session_state.daily_goal}ml</h2>
        </div>
        """, unsafe_allow_html=True)
        
        subcol1, subcol2 = st.columns(2)
        with subcol1:
            st.markdown(f"""
            <div class='stat-box green-box'>
                <p style='color: #6ee7b7; margin: 0; font-size: 12px;'>Total Intake</p>
                <h3 style='color: #34d399; margin: 5px 0 0 0;'>{st.session_state.total_intake}ml</h3>
            </div>
            """, unsafe_allow_html=True)
        
        with subcol2:
            st.markdown(f"""
            <div class='stat-box orange-box'>
                <p style='color: #fdba74; margin: 0; font-size: 12px;'>Remaining</p>
                <h3 style='color: #fb923c; margin: 5px 0 0 0;'>{get_remaining()}ml</h3>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class='stat-box purple-box'>
            <p style='color: #d8b4fe; margin: 0; font-size: 14px;'>Achievement</p>
            <h1 style='color: #c084fc; margin: 5px 0 0 0;'>{get_percentage():.0f}%</h1>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("### 🎭 Your Buddy")
        
        st.markdown(f"""
        <div style='text-align: center; margin-bottom: 20px;'>
            <div style='background: linear-gradient(to bottom right, #60a5fa, #22d3ee); 
            border-radius: 50%; width: 150px; height: 150px; display: inline-flex; 
            align-items: center; justify-content: center; font-size: 80px; margin: 0 auto;'>
                {get_mascot_mood()}
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        if st.session_state.show_celebration:
            st.markdown("<div style='text-align: center; font-size: 60px;'>🎊</div>", unsafe_allow_html=True)
        
        st.markdown(f"""
        <div style='background: linear-gradient(to right, rgba(59, 130, 246, 0.3), rgba(6, 182, 212, 0.3)); 
        border: 2px solid #3b82f6; border-radius: 12px; padding: 15px; text-align: center; margin-bottom: 15px;'>
            <p style='color: #93c5fd; font-size: 18px; font-weight: bold; margin: 0;'>{get_mascot_message()}</p>
        </div>
        """, unsafe_allow_html=True)
        
        age_labels = {
            '6-12': 'Children (6-12 years)',
            '13-18': 'Teens (13-18 years)',
            '19-50': 'Adults (19-50 years)',
            '51-64': 'Adults (51-64 years)',
            '65+': 'Seniors (65+ years)'
        }
        
        st.markdown(f"""
        <div style='background-color: #1f2937; border: 2px solid #4b5563; 
        border-radius: 12px; padding: 15px; text-align: center;'>
            <p style='color: #9ca3af; margin: 0; font-size: 12px;'>Your Profile</p>
            <p style='color: white; font-weight: bold; margin: 5px 0 0 0;'>{age_labels[st.session_state.age_group]}</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Progress bar
    st.markdown("### 📊 Hydration Progress")
    progress_value = get_percentage() / 100
    st.progress(progress_value)
    
    milestone_cols = st.columns(5)
    milestones = ['0%', '25%', '50%', '75%', '100%']
    for i, milestone in enumerate(milestones):
        with milestone_cols[i]:
            if get_percentage() >= int(milestone.strip('%')):
                st.markdown(f"<p style='text-align: center; color: #60a5fa; font-weight: bold;'>{milestone}</p>", unsafe_allow_html=True)
            else:
                st.markdown(f"<p style='text-align: center; color: #6b7280;'>{milestone}</p>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Action buttons
    button_cols = st.columns(4)
    
    with button_cols[0]:
        if st.button("💧 +250ml", use_container_width=True):
            add_water(250)
            st.rerun()
    
    with button_cols[1]:
        if st.button("☕ +500ml", use_container_width=True):
            add_water(500)
            st.rerun()
    
    with button_cols[2]:
        if st.button("📈 +750ml", use_container_width=True):
            add_water(750)
            st.rerun()
    
    with button_cols[3]:
        if st.button("🔄 Reset Day", use_container_width=True):
            reset_to_customize()
            st.rerun()
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Tips section
    st.markdown(f"""
    <div style='background: linear-gradient(to right, rgba(168, 85, 247, 0.2), rgba(236, 72, 153, 0.2)); 
    border: 2px solid #a855f7; border-radius: 12px; padding: 20px;'>
        <h3 style='color: #d8b4fe; margin: 0 0 10px 0;'>🏆 Daily Hydration Tip</h3>
        <p style='color: #e9d5ff; font-size: 18px; margin: 0;'>{st.session_state.current_tip}</p>
    </div>
    """, unsafe_allow_html=True)
