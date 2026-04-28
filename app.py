# # 
# import streamlit as st
# import pandas as pd
# import plotly.express as px
# import folium
# import base64
# import os
# from streamlit_folium import st_folium
# from sklearn.linear_model import LinearRegression
# from alert import send_email

# # ---------------- PAGE CONFIG ----------------
# st.set_page_config(
#     page_title="Smart Air Quality Monitoring System",
#     layout="wide"
# )

# # ---------------- SESSION ----------------
# if "page" not in st.session_state:
#     st.session_state.page = "main"

# if "logged_in" not in st.session_state:
#     st.session_state.logged_in = False

# # ---------------- CONSTANTS ----------------
# ALERT_LIMIT = 100
# ALERT_LOG_FILE = "alert_log.csv"

# city_emails = {
#     "Delhi": ["akshayaamaniakshayaamani@gmail.com"],
#     "Bangalore": ["gayathrirao.be@gmail.com"],
#     "Chennai": ["arthithandavarayan@gmail.com"],
#     "Coimbatore": ["jeevarao1978@gmail.com"],
#     "Madurai": ["jeevarao1971@gmail.com"],
#     "Trivandrum": ["s.kanchana001@gmail.com"]
# }

# source_colors = {
#     "Vehicle": "#00BFFF",
#     "Industry": "#FF1744",
#     "Construction": "#8E44AD",
#     "Natural": "#00C853"
# }

# # ---------------- CSS ----------------
# def apply_main_style():
#     st.markdown("""
#     <style>
#     .stApp {
#         background-color: #0E1117;
#     }

#     .main-title {
#         text-align: center;
#         font-size: 38px;
#         font-weight: 800;
#         color: #00C9A7;
#         margin-bottom: 5px;
#     }

#     .sub-title {
#         text-align: center;
#         color: #B8B8B8;
#         font-size: 16px;
#         margin-bottom: 25px;
#     }

#     .card {
#         background: linear-gradient(135deg, #1E222A, #2C303A);
#         padding: 22px;
#         border-radius: 16px;
#         text-align: center;
#         border: 1px solid #333842;
#         box-shadow: 0px 4px 14px rgba(0,0,0,0.4);
#     }

#     .card-title {
#         color: #BBBBBB;
#         font-size: 15px;
#     }

#     .card-value {
#         color: #00C9A7;
#         font-size: 30px;
#         font-weight: 800;
#     }

#     .good { color: #00C853; font-weight: 800; font-size: 30px; }
#     .moderate { color: #FFD600; font-weight: 800; font-size: 30px; }
#     .poor { color: #FF6D00; font-weight: 800; font-size: 30px; }
#     .severe { color: #FF1744; font-weight: 800; font-size: 30px; }
#     </style>
#     """, unsafe_allow_html=True)

# # ---------------- DATA ----------------
# @st.cache_data
# def load_data():
#     df = pd.read_csv("air_quality_dynamic.csv")
#     df.columns = df.columns.str.strip().str.lower()
#     df["datetime"] = pd.to_datetime(df["datetime"], dayfirst=True)
#     return df

# # ---------------- HELPER FUNCTIONS ----------------
# def get_base64(file_path):
#     try:
#         with open(file_path, "rb") as f:
#             return base64.b64encode(f.read()).decode()
#     except FileNotFoundError:
#         return None

# def get_status(pm):
#     if pm <= 50:
#         return "Good"
#     elif pm <= 100:
#         return "Moderate"
#     elif pm <= 150:
#         return "Poor"
#     else:
#         return "Severe"

# def metric_card(title, value):
#     st.markdown(f"""
#     <div class="card">
#         <div class="card-title">{title}</div>
#         <div class="card-value">{value}</div>
#     </div>
#     """, unsafe_allow_html=True)

# def status_card(title, status):
#     css_class = status.lower()
#     st.markdown(f"""
#     <div class="card">
#         <div class="card-title">{title}</div>
#         <div class="{css_class}">{status}</div>
#     </div>
#     """, unsafe_allow_html=True)

# def already_sent_auto_alert(city, alert_date):
#     if not os.path.exists(ALERT_LOG_FILE):
#         return False

#     log_df = pd.read_csv(ALERT_LOG_FILE)

#     if log_df.empty:
#         return False

#     match = log_df[
#         (log_df["city"] == city) &
#         (log_df["date"] == str(alert_date))
#     ]

#     return not match.empty

# def save_auto_alert(city, alert_date, pm_value):
#     new_log = pd.DataFrame([{
#         "city": city,
#         "date": str(alert_date),
#         "pm2.5": pm_value
#     }])

#     if os.path.exists(ALERT_LOG_FILE):
#         old_log = pd.read_csv(ALERT_LOG_FILE)
#         final_log = pd.concat([old_log, new_log], ignore_index=True)
#     else:
#         final_log = new_log

#     final_log.to_csv(ALERT_LOG_FILE, index=False)

# # ---------------- ADMIN PAGE ----------------
# def admin_page():
#     bg_image = get_base64("bg.jpg")

#     if bg_image:
#         st.markdown(f"""
#         <style>
#         .stApp {{
#             background-image: url("data:image/jpg;base64,{bg_image}");
#             background-size: cover;
#             background-position: center;
#             background-repeat: no-repeat;
#             background-attachment: fixed;
#         }}

#         .admin-title {{
#             text-align: center;
#             font-size: 38px;
#             color: #00C9A7;
#             font-weight: 900;
#             margin-top: 25px;
#         }}

#         .admin-subtitle {{
#             text-align: center;
#             color: #FFFFFF;
#             font-size: 16px;
#             margin-bottom: 25px;
#         }}

#         .glass-login {{
#             background: rgba(15, 18, 30, 0.72);
#             border: 1px solid rgba(0, 201, 167, 0.35);
#             box-shadow: 0 12px 40px rgba(0,0,0,0.55);
#             border-radius: 22px;
#             padding: 34px 36px;
#             backdrop-filter: blur(14px);
#             margin-top: 25px;
#         }}

#         .login-heading {{
#             font-size: 28px;
#             font-weight: 800;
#             color: #FFFFFF;
#             text-align: center;
#             margin-bottom: 5px;
#         }}

#         .login-caption {{
#             color: #B8B8B8;
#             text-align: center;
#             margin-bottom: 20px;
#         }}
#         </style>
#         """, unsafe_allow_html=True)

#     col_back, col_space = st.columns([1, 6])
#     with col_back:
#         if st.button("⬅ Back"):
#             st.session_state.page = "main"
#             st.rerun()

#     st.markdown('<div class="admin-title">🔐 Admin Portal</div>', unsafe_allow_html=True)
#     st.markdown('<div class="admin-subtitle">Secure control panel for data management and manual alerts</div>', unsafe_allow_html=True)

#     if not st.session_state.logged_in:
#         col1, col2, col3 = st.columns([1.3, 1.2, 1.3])

#         with col2:
#             st.markdown('<div class="glass-login">', unsafe_allow_html=True)
#             st.markdown('<div class="login-heading">Admin Login</div>', unsafe_allow_html=True)
#             st.markdown('<div class="login-caption">Authorized access only</div>', unsafe_allow_html=True)

#             username = st.text_input("Username", placeholder="Enter username")
#             password = st.text_input("Password", type="password", placeholder="Enter password")

#             if st.button("Login", use_container_width=True):
#                 if username == st.secrets["ADMIN_USERNAME"] and password == st.secrets["ADMIN_PASSWORD"]:
#                     st.session_state.logged_in = True
#                     st.success("Login successful.")
#                     st.rerun()
#                 else:
#                     st.error("Invalid username or password.")

#             st.markdown('</div>', unsafe_allow_html=True)

#     else:
#         st.success("👤 Admin Logged In")

#         col1, col2 = st.columns([1, 1])

#         with col1:
#             st.subheader("📂 Upload New Dataset")
#             uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

#             if uploaded_file:
#                 new_df = pd.read_csv(uploaded_file)
#                 old_df = pd.read_csv("air_quality_dynamic.csv")

#                 combined = pd.concat([old_df, new_df], ignore_index=True)
#                 combined.to_csv("air_quality_dynamic.csv", index=False)

#                 st.cache_data.clear()
#                 st.success("Data uploaded successfully.")

#         with col2:
#             st.subheader("📊 Current Dataset Preview")
#             df_preview = pd.read_csv("air_quality_dynamic.csv")
#             st.dataframe(df_preview.tail(10), use_container_width=True)

#         st.markdown("---")

#         if st.button("Logout"):
#             st.session_state.logged_in = False
#             st.rerun()

# # ---------------- MAIN DASHBOARD ----------------
# def main_dashboard():
#     apply_main_style()
#     df = load_data()

#     col1, col2, col3 = st.columns([1, 6, 1])

#     with col2:
#         st.markdown('<div class="main-title">🌍 Smart Air Quality Monitoring System</div>', unsafe_allow_html=True)
#         st.markdown(
#             '<div class="sub-title">Dynamic air pollution dashboard with prediction, source attribution and alert system</div>',
#             unsafe_allow_html=True
#         )

#     with col3:
#         if st.button("🔐 Admin"):
#             st.session_state.page = "admin"
#             st.rerun()

#     st.sidebar.title("🔍 Filters")

#     city = st.sidebar.selectbox("Select City", sorted(df["city"].dropna().unique()))

#     date_range = st.sidebar.date_input(
#         "Select Date Range",
#         [df["datetime"].min().date(), df["datetime"].max().date()]
#     )

#     if len(date_range) == 2:
#         start_date = pd.to_datetime(date_range[0])
#         end_date = pd.to_datetime(date_range[1])
#     else:
#         start_date = df["datetime"].min()
#         end_date = df["datetime"].max()

#     filtered = df[
#         (df["city"] == city) &
#         (df["datetime"] >= start_date) &
#         (df["datetime"] <= end_date)
#     ].copy()

#     if filtered.empty:
#         st.warning("No data available for selected city and date range.")
#         st.stop()

#     filtered = filtered.sort_values("datetime")

#     latest_row = filtered.iloc[-1]
#     latest_pm = latest_row["pm2.5"]
#     latest_status = get_status(latest_pm)
#     latest_date = latest_row["datetime"].date()

#     receivers = city_emails.get(city, [])

#     # Automatic alert: once per city per day
#     if latest_pm > ALERT_LIMIT:
#         if not already_sent_auto_alert(city, latest_date):
#             auto_success = send_email(round(latest_pm, 2), receivers)

#             if auto_success:
#                 save_auto_alert(city, latest_date, round(latest_pm, 2))

#     tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
#         "🏠 Dashboard",
#         "📊 City Analysis",
#         "🏭 Source Attribution",
#         "🗺 Pollution Map",
#         "🔮 Prediction",
#         "🚨 Alerts"
#     ])

#     with tab1:
#         col1, col2, col3, col4 = st.columns(4)

#         with col1:
#             metric_card("Average PM2.5", round(filtered["pm2.5"].mean(), 2))

#         with col2:
#             metric_card("Maximum PM2.5", round(filtered["pm2.5"].max(), 2))

#         with col3:
#             metric_card("Latest PM2.5", round(latest_pm, 2))

#         with col4:
#             status_card("Latest AQI Status", latest_status)

#         st.caption(f"Latest value is calculated within selected range: {start_date.date()} to {end_date.date()}")

#         st.markdown("---")

#         col1, col2 = st.columns(2)

#         with col1:
#             trend_fig = px.line(
#                 filtered,
#                 x="datetime",
#                 y="pm2.5",
#                 markers=True,
#                 title=f"PM2.5 Trend Over Time - {city}"
#             )
#             trend_fig.update_layout(template="plotly_dark", paper_bgcolor="#0E1117", plot_bgcolor="#0E1117")
#             st.plotly_chart(trend_fig, use_container_width=True)

#         with col2:
#             city_avg = df.groupby("city")["pm2.5"].mean().reset_index()
#             city_fig = px.bar(
#                 city_avg,
#                 x="city",
#                 y="pm2.5",
#                 title="Average PM2.5 by City",
#                 color="pm2.5",
#                 color_continuous_scale="Reds"
#             )
#             city_fig.update_layout(template="plotly_dark", paper_bgcolor="#0E1117", plot_bgcolor="#0E1117")
#             st.plotly_chart(city_fig, use_container_width=True)

#         st.markdown("---")

#         col1, col2 = st.columns(2)

#         with col1:
#             high_city = df.groupby("city")["pm2.5"].mean().idxmax()
#             metric_card("Highest Polluted City", high_city)

#         with col2:
#             low_city = df.groupby("city")["pm2.5"].mean().idxmin()
#             metric_card("Lowest Polluted City", low_city)

#     with tab2:
#         st.subheader(f"📊 City Analysis - {city}")

#         col1, col2 = st.columns(2)

#         with col1:
#             pm_fig = px.line(
#                 filtered,
#                 x="datetime",
#                 y=["pm2.5", "pm10"],
#                 markers=True,
#                 title="PM2.5 and PM10 Trend"
#             )
#             pm_fig.update_layout(template="plotly_dark", paper_bgcolor="#0E1117", plot_bgcolor="#0E1117")
#             st.plotly_chart(pm_fig, use_container_width=True)

#         with col2:
#             weather_fig = px.line(
#                 filtered,
#                 x="datetime",
#                 y=["temperature", "humidity", "wind_speed"],
#                 markers=True,
#                 title="Weather Factors Over Time"
#             )
#             weather_fig.update_layout(template="plotly_dark", paper_bgcolor="#0E1117", plot_bgcolor="#0E1117")
#             st.plotly_chart(weather_fig, use_container_width=True)

#         st.markdown("---")
#         st.subheader("Filtered Data")
#         st.dataframe(filtered, use_container_width=True)

#     with tab3:
#         st.subheader("🏭 Pollution Source Attribution")

#         source_count = filtered["pollution_source"].value_counts().reset_index()
#         source_count.columns = ["pollution_source", "count"]

#         col1, col2 = st.columns(2)

#         with col1:
#             pie_fig = px.pie(
#                 source_count,
#                 values="count",
#                 names="pollution_source",
#                 title="Source Distribution",
#                 color="pollution_source",
#                 color_discrete_map=source_colors
#             )
#             pie_fig.update_layout(template="plotly_dark", paper_bgcolor="#0E1117", plot_bgcolor="#0E1117")
#             st.plotly_chart(pie_fig, use_container_width=True)

#         with col2:
#             bar_fig = px.bar(
#                 source_count,
#                 x="pollution_source",
#                 y="count",
#                 title="Source Count",
#                 color="pollution_source",
#                 color_discrete_map=source_colors
#             )
#             bar_fig.update_layout(template="plotly_dark", paper_bgcolor="#0E1117", plot_bgcolor="#0E1117")
#             st.plotly_chart(bar_fig, use_container_width=True)

#         st.info(
#             "Source attribution is designed using realistic urban pollution contribution. "
#             "Vehicle emissions are given the highest contribution, followed by industry, construction and natural sources."
#         )

#     with tab4:
#         st.subheader("🗺 Live Pollution Map")

#         map_data = df[df["datetime"] == df["datetime"].max()].copy()

#         m = folium.Map(
#             location=[map_data["latitude"].mean(), map_data["longitude"].mean()],
#             zoom_start=5
#         )

#         for _, row in map_data.iterrows():
#             pm = row["pm2.5"]
#             status = get_status(pm)

#             if status == "Good":
#                 color = "green"
#             elif status == "Moderate":
#                 color = "orange"
#             else:
#                 color = "red"

#             folium.CircleMarker(
#                 location=[row["latitude"], row["longitude"]],
#                 radius=11,
#                 color=color,
#                 fill=True,
#                 fill_opacity=0.75,
#                 popup=f"""
#                 <b>City:</b> {row['city']}<br>
#                 <b>PM2.5:</b> {row['pm2.5']}<br>
#                 <b>Status:</b> {status}<br>
#                 <b>Source:</b> {row['pollution_source']}
#                 """
#             ).add_to(m)

#         st_folium(m, width=1200, height=550)

#     with tab5:
#         st.subheader(f"🔮 Tomorrow PM2.5 Prediction - {city}")

#         model_data = filtered.copy()
#         model_data["time_index"] = model_data["datetime"].map(pd.Timestamp.timestamp)

#         X = model_data[["time_index", "temperature", "humidity", "wind_speed"]]
#         y = model_data["pm2.5"]

#         model = LinearRegression()
#         model.fit(X, y)

#         future_time = model_data["time_index"].iloc[-1] + 86400

#         future_data = pd.DataFrame([{
#             "time_index": future_time,
#             "temperature": model_data["temperature"].mean(),
#             "humidity": model_data["humidity"].mean(),
#             "wind_speed": model_data["wind_speed"].mean()
#         }])

#         prediction = model.predict(future_data)[0]
#         prediction_status = get_status(prediction)

#         col1, col2 = st.columns(2)

#         with col1:
#             metric_card("Predicted PM2.5", round(prediction, 2))

#         with col2:
#             status_card("Expected Status", prediction_status)

#         st.warning(
#             "Prediction is calculated using Linear Regression based on time, temperature, humidity and wind speed."
#         )

#     with tab6:
#         st.subheader("🚨 Air Quality Alert System")

#         col1, col2, col3 = st.columns(3)

#         with col1:
#             metric_card("Selected City", city)

#         with col2:
#             metric_card("Latest PM2.5", round(latest_pm, 2))

#         with col3:
#             status_card("AQI Status", latest_status)

#         st.markdown("---")

#         if st.button("📧 Send Alert Email"):
#             if not st.session_state.logged_in:
#                 st.warning("Only admin can send manual alert email.")
#             else:
#                 if latest_pm > ALERT_LIMIT:
#                     manual_success = send_email(round(latest_pm, 2), receivers)

#                     if manual_success:
#                         st.success("Manual alert email sent successfully.")
#                     else:
#                         st.error("Manual alert email failed.")
#                 else:
#                     st.warning("PM2.5 is not above alert limit. Manual alert is not required.")

# # ---------------- RUN APP ----------------
# if st.session_state.page == "admin":
#     admin_page()
# else:
#     main_dashboard()
import streamlit as st
import pandas as pd
import plotly.express as px
import folium
import base64
import os
from streamlit_folium import st_folium
from sklearn.linear_model import LinearRegression
from alert import send_email

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Smart Air Quality Monitoring System",
    layout="wide"
)

# ---------------- SESSION ----------------
if "page" not in st.session_state:
    st.session_state.page = "main"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------------- CONSTANTS ----------------
ALERT_LIMIT = 100
ALERT_LOG_FILE = "alert_log.csv"

city_emails = {
    "Delhi": ["akshayaamaniakshayaamani@gmail.com"],
    "Bangalore": ["gayathrirao.be@gmail.com"],
    "Chennai": ["arthithandavarayan@gmail.com"],
    "Coimbatore": ["jeevarao1978@gmail.com"],
    "Madurai": ["jeevarao1971@gmail.com"],
    "Trivandrum": ["s.kanchana001@gmail.com"]
}

source_colors = {
    "Vehicle": "#00BFFF",
    "Industry": "#FF1744",
    "Construction": "#8E44AD",
    "Natural": "#00C853"
}

# ---------------- CSS ----------------
def apply_main_style():
    st.markdown("""
    <style>
    .stApp {
        background-color: #0E1117;
    }

    .main-title {
        text-align: center;
        font-size: 38px;
        font-weight: 800;
        color: #00C9A7;
        margin-bottom: 5px;
    }

    .sub-title {
        text-align: center;
        color: #B8B8B8;
        font-size: 16px;
        margin-bottom: 25px;
    }

    .card {
        background: linear-gradient(135deg, #1E222A, #2C303A);
        padding: 22px;
        border-radius: 16px;
        text-align: center;
        border: 1px solid #333842;
        box-shadow: 0px 4px 14px rgba(0,0,0,0.4);
    }

    .card-title {
        color: #BBBBBB;
        font-size: 15px;
    }

    .card-value {
        color: #00C9A7;
        font-size: 30px;
        font-weight: 800;
    }

    .good { color: #00C853; font-weight: 800; font-size: 30px; }
    .moderate { color: #FFD600; font-weight: 800; font-size: 30px; }
    .poor { color: #FF6D00; font-weight: 800; font-size: 30px; }
    .severe { color: #FF1744; font-weight: 800; font-size: 30px; }
    </style>
    """, unsafe_allow_html=True)

# ---------------- DATA ----------------
@st.cache_data
def load_data():
    df = pd.read_csv("air_quality_dynamic.csv")
    df.columns = df.columns.str.strip().str.lower()
    df["datetime"] = pd.to_datetime(df["datetime"], dayfirst=True)
    return df

# ---------------- HELPER FUNCTIONS ----------------
def get_base64(file_path):
    try:
        with open(file_path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        return None

def get_status(pm):
    if pm <= 50:
        return "Good"
    elif pm <= 100:
        return "Moderate"
    elif pm <= 150:
        return "Poor"
    else:
        return "Severe"

def metric_card(title, value):
    st.markdown(f"""
    <div class="card">
        <div class="card-title">{title}</div>
        <div class="card-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)

def status_card(title, status):
    css_class = status.lower()
    st.markdown(f"""
    <div class="card">
        <div class="card-title">{title}</div>
        <div class="{css_class}">{status}</div>
    </div>
    """, unsafe_allow_html=True)

def already_sent_auto_alert(city, alert_date):
    if not os.path.exists(ALERT_LOG_FILE):
        return False

    log_df = pd.read_csv(ALERT_LOG_FILE)

    if log_df.empty:
        return False

    match = log_df[
        (log_df["city"] == city) &
        (log_df["date"] == str(alert_date))
    ]

    return not match.empty

def save_auto_alert(city, alert_date, pm_value):
    new_log = pd.DataFrame([{
        "city": city,
        "date": str(alert_date),
        "pm2.5": pm_value
    }])

    if os.path.exists(ALERT_LOG_FILE):
        old_log = pd.read_csv(ALERT_LOG_FILE)
        final_log = pd.concat([old_log, new_log], ignore_index=True)
    else:
        final_log = new_log

    final_log.to_csv(ALERT_LOG_FILE, index=False)

# ---------------- ADMIN PAGE ----------------
def admin_page():
    bg_image = get_base64("bg.jpg")

    if bg_image:
        st.markdown(f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpg;base64,{bg_image}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}

        .admin-title {{
            text-align: center;
            font-size: 38px;
            color: #00C9A7;
            font-weight: 900;
            margin-top: 25px;
        }}

        .admin-subtitle {{
            text-align: center;
            color: #FFFFFF;
            font-size: 16px;
            margin-bottom: 25px;
        }}

        .glass-login {{
            background: rgba(15, 18, 30, 0.72);
            border: 1px solid rgba(0, 201, 167, 0.35);
            box-shadow: 0 12px 40px rgba(0,0,0,0.55);
            border-radius: 22px;
            padding: 34px 36px;
            backdrop-filter: blur(14px);
            margin-top: 25px;
        }}

        .login-heading {{
            font-size: 28px;
            font-weight: 800;
            color: #FFFFFF;
            text-align: center;
            margin-bottom: 5px;
        }}

        .login-caption {{
            color: #B8B8B8;
            text-align: center;
            margin-bottom: 20px;
        }}
        </style>
        """, unsafe_allow_html=True)

    col_back, col_space = st.columns([1, 6])
    with col_back:
        if st.button("⬅ Back"):
            st.session_state.page = "main"
            st.rerun()

    st.markdown('<div class="admin-title">🔐 Admin Portal</div>', unsafe_allow_html=True)
    # st.markdown('<div class="admin-subtitle">Secure control panel for data management and manual alerts</div>', unsafe_allow_html=True)

    if not st.session_state.logged_in:
        col1, col2, col3 = st.columns([1.3, 1.2, 1.3])

        with col2:
            # st.markdown('<div class="glass-login">', unsafe_allow_html=True)
            # st.markdown('<div class="login-heading">Admin Login</div>', unsafe_allow_html=True)
            # st.markdown('<div class="login-caption">Authorized access only</div>', unsafe_allow_html=True)

            username = st.text_input("Username", placeholder="Enter username")
            password = st.text_input("Password", type="password", placeholder="Enter password")

            if st.button("Login", use_container_width=True):
                if username == st.secrets["ADMIN_USERNAME"] and password == st.secrets["ADMIN_PASSWORD"]:
                    st.session_state.logged_in = True
                    st.success("Login successful.")
                    st.rerun()
                else:
                    st.error("Invalid username or password.")

            st.markdown('</div>', unsafe_allow_html=True)

    else:
        st.success("👤 Admin Logged In")

        col1, col2 = st.columns([1, 1])

        with col1:
            st.subheader("📂 Upload New Dataset")
            uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

            if uploaded_file:
                new_df = pd.read_csv(uploaded_file)
                old_df = pd.read_csv("air_quality_dynamic.csv")

                combined = pd.concat([old_df, new_df], ignore_index=True)
                combined.to_csv("air_quality_dynamic.csv", index=False)

                st.cache_data.clear()
                st.success("Data uploaded successfully.")

        with col2:
            st.subheader("📊 Current Dataset Preview")
            df_preview = pd.read_csv("air_quality_dynamic.csv")
            st.dataframe(df_preview.tail(10), use_container_width=True)

        st.markdown("---")

        if st.button("Logout"):
            st.session_state.logged_in = False
            st.rerun()

# ---------------- MAIN DASHBOARD ----------------
def main_dashboard():
    apply_main_style()
    df = load_data()

    col1, col2, col3 = st.columns([1, 6, 1])

    with col2:
        st.markdown('<div class="main-title">🌍 Smart Air Quality Monitoring System</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="sub-title">Dynamic air pollution dashboard with prediction, source attribution and alert system</div>',
            unsafe_allow_html=True
        )

    with col3:
        if st.button("🔐 Admin"):
            st.session_state.page = "admin"
            st.rerun()

    st.sidebar.title("🔍 Filters")

    city = st.sidebar.selectbox("Select City", sorted(df["city"].dropna().unique()))

    date_range = st.sidebar.date_input(
        "Select Date Range",
        [df["datetime"].min().date(), df["datetime"].max().date()]
    )

    if len(date_range) == 2:
        start_date = pd.to_datetime(date_range[0])
        end_date = pd.to_datetime(date_range[1])
    else:
        start_date = df["datetime"].min()
        end_date = df["datetime"].max()

    filtered = df[
        (df["city"] == city) &
        (df["datetime"] >= start_date) &
        (df["datetime"] <= end_date)
    ].copy()

    if filtered.empty:
        st.warning("No data available for selected city and date range.")
        st.stop()

    filtered = filtered.sort_values("datetime")

    latest_row = filtered.iloc[-1]
    latest_pm = latest_row["pm2.5"]
    latest_status = get_status(latest_pm)
    latest_date = latest_row["datetime"].date()

    receivers = city_emails.get(city, [])

    # Automatic alert: once per city per day
    if latest_pm > ALERT_LIMIT:
        if not already_sent_auto_alert(city, latest_date):
            auto_success = send_email(round(latest_pm, 2), receivers)

            if auto_success:
                save_auto_alert(city, latest_date, round(latest_pm, 2))

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "🏠 Dashboard",
        "📊 City Analysis",
        "🏭 Source Attribution",
        "🗺 Pollution Map",
        "🔮 Prediction",
        "🚨 Alerts"
    ])

    with tab1:
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            metric_card("Average PM2.5", round(filtered["pm2.5"].mean(), 2))

        with col2:
            metric_card("Maximum PM2.5", round(filtered["pm2.5"].max(), 2))

        with col3:
            metric_card("Latest PM2.5", round(latest_pm, 2))

        with col4:
            status_card("Latest AQI Status", latest_status)

        st.caption(f"Latest value is calculated within selected range: {start_date.date()} to {end_date.date()}")

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:
            trend_fig = px.line(
                filtered,
                x="datetime",
                y="pm2.5",
                markers=True,
                title=f"PM2.5 Trend Over Time - {city}"
            )
            trend_fig.update_layout(template="plotly_dark", paper_bgcolor="#0E1117", plot_bgcolor="#0E1117")
            st.plotly_chart(trend_fig, use_container_width=True)

        with col2:
            city_avg = df.groupby("city")["pm2.5"].mean().reset_index()
            city_fig = px.bar(
                city_avg,
                x="city",
                y="pm2.5",
                title="Average PM2.5 by City",
                color="pm2.5",
                color_continuous_scale="Reds"
            )
            city_fig.update_layout(template="plotly_dark", paper_bgcolor="#0E1117", plot_bgcolor="#0E1117")
            st.plotly_chart(city_fig, use_container_width=True)

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:
            high_city = df.groupby("city")["pm2.5"].mean().idxmax()
            metric_card("Highest Polluted City", high_city)

        with col2:
            low_city = df.groupby("city")["pm2.5"].mean().idxmin()
            metric_card("Lowest Polluted City", low_city)

    with tab2:
        st.subheader(f"📊 City Analysis - {city}")

        col1, col2 = st.columns(2)

        with col1:
            pm_fig = px.line(
                filtered,
                x="datetime",
                y=["pm2.5", "pm10"],
                markers=True,
                title="PM2.5 and PM10 Trend"
            )
            pm_fig.update_layout(template="plotly_dark", paper_bgcolor="#0E1117", plot_bgcolor="#0E1117")
            st.plotly_chart(pm_fig, use_container_width=True)

        with col2:
            weather_fig = px.line(
                filtered,
                x="datetime",
                y=["temperature", "humidity", "wind_speed"],
                markers=True,
                title="Weather Factors Over Time"
            )
            weather_fig.update_layout(template="plotly_dark", paper_bgcolor="#0E1117", plot_bgcolor="#0E1117")
            st.plotly_chart(weather_fig, use_container_width=True)

        st.markdown("---")
        st.subheader("Filtered Data")
        st.dataframe(filtered, use_container_width=True)

    with tab3:
        st.subheader("🏭 Pollution Source Attribution")

        source_count = filtered["pollution_source"].value_counts().reset_index()
        source_count.columns = ["pollution_source", "count"]

        col1, col2 = st.columns(2)

        with col1:
            pie_fig = px.pie(
                source_count,
                values="count",
                names="pollution_source",
                title="Source Distribution",
                color="pollution_source",
                color_discrete_map=source_colors
            )
            pie_fig.update_layout(template="plotly_dark", paper_bgcolor="#0E1117", plot_bgcolor="#0E1117")
            st.plotly_chart(pie_fig, use_container_width=True)

        with col2:
            bar_fig = px.bar(
                source_count,
                x="pollution_source",
                y="count",
                title="Source Count",
                color="pollution_source",
                color_discrete_map=source_colors
            )
            bar_fig.update_layout(template="plotly_dark", paper_bgcolor="#0E1117", plot_bgcolor="#0E1117")
            st.plotly_chart(bar_fig, use_container_width=True)

        st.info(
            "Source attribution is designed using realistic urban pollution contribution. "
            "Vehicle emissions are given the highest contribution, followed by industry, construction and natural sources."
        )

    with tab4:
        st.subheader("🗺 Live Pollution Map")

        map_data = df[df["datetime"] == df["datetime"].max()].copy()

        m = folium.Map(
            location=[map_data["latitude"].mean(), map_data["longitude"].mean()],
            zoom_start=5
        )

        for _, row in map_data.iterrows():
            pm = row["pm2.5"]
            status = get_status(pm)

            if status == "Good":
                color = "green"
            elif status == "Moderate":
                color = "orange"
            else:
                color = "red"

            folium.CircleMarker(
                location=[row["latitude"], row["longitude"]],
                radius=11,
                color=color,
                fill=True,
                fill_opacity=0.75,
                popup=f"""
                <b>City:</b> {row['city']}<br>
                <b>PM2.5:</b> {row['pm2.5']}<br>
                <b>Status:</b> {status}<br>
                <b>Source:</b> {row['pollution_source']}
                """
            ).add_to(m)

        st_folium(m, width=1200, height=550)

    with tab5:
        st.subheader(f"🔮 Tomorrow PM2.5 Prediction - {city}")

        model_data = filtered.copy()
        model_data["time_index"] = model_data["datetime"].map(pd.Timestamp.timestamp)

        X = model_data[["time_index", "temperature", "humidity", "wind_speed"]]
        y = model_data["pm2.5"]

        model = LinearRegression()
        model.fit(X, y)

        future_time = model_data["time_index"].iloc[-1] + 86400

        future_data = pd.DataFrame([{
            "time_index": future_time,
            "temperature": model_data["temperature"].mean(),
            "humidity": model_data["humidity"].mean(),
            "wind_speed": model_data["wind_speed"].mean()
        }])

        prediction = model.predict(future_data)[0]
        prediction_status = get_status(prediction)

        col1, col2 = st.columns(2)

        with col1:
            metric_card("Predicted PM2.5", round(prediction, 2))

        with col2:
            status_card("Expected Status", prediction_status)

        st.warning(
            "Prediction is calculated using Linear Regression based on time, temperature, humidity and wind speed."
        )

    with tab6:
        st.subheader("🚨 Air Quality Alert System")

        col1, col2, col3 = st.columns(3)

        with col1:
            metric_card("Selected City", city)

        with col2:
            metric_card("Latest PM2.5", round(latest_pm, 2))

        with col3:
            status_card("AQI Status", latest_status)

        st.markdown("---")

        if st.button("📧 Send Alert Email"):
            if not st.session_state.logged_in:
                st.warning("Only admin can send manual alert email.")
            else:
                if latest_pm > ALERT_LIMIT:
                    manual_success = send_email(round(latest_pm, 2), receivers)

                    if manual_success:
                        st.success("Manual alert email sent successfully.")
                    else:
                        st.error("Manual alert email failed.")
                else:
                    st.warning("PM2.5 is not above alert limit. Manual alert is not required.")

# ---------------- RUN APP ----------------
if st.session_state.page == "admin":
    admin_page()
else:
    main_dashboard()