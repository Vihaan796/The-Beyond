import streamlit as st
from Streamlit/YMWD_Calculator import YMWD_Calculator
st.title("YMWD Astronomical & Cosmological Time Engine")
julian_mode = st.sidebar.checkbox("Julian Date, Modified Julian Date, and J2000")
sidereal_mode = st.sidebar.checkbox("Sidereal Time (GMST / LST)")
cosmic_mode = st.sidebar.checkbox("Cosmology & Scale Factor")
tz_choice, int_weeks, string_days = None, False, False
year, month, day = None, None, None
lon_val = 78.4867
gyr_val, a_max_val, cycle_val = 0.0, 24.8553, 3992.2
month_dict = {
    "January":1,
    "February":2,
    "March":3,
    "April":4,
    "May":5,
    "June":6,
    "July":7,
    "August":8,
    "September":9,
    "October":10,
    "November":11,
    "December":12
}
if not cosmic_mode:
    tz_choice = st.selectbox("Timezone", ["IST", "Astro"])
    int_weeks = st.checkbox("Integer Weeks")
    string_days = st.checkbox("Show Weekday Name")
    use_live = st.checkbox("Use Current Live Date", value=True)
    if not use_live:
        year = st.number_input("Year", min_value=1, max_value=9999, value=2026, step=1)
        selected_month = st.selectbox("Month", month_dict.keys())
        month = month_dict[selected_month]
        day = st.number_input("Day", min_value=1, max_value=31, value=17, step=1)

if sidereal_mode:
    lon_val = st.number_input("Observer Longitude (East +, West -)", min_value=-180.0, max_value=180.0, value=78.4867)

if cosmic_mode:
    gyr_val = st.slider("Billions of Years (Gyr) Since 2026", min_value=0.0, max_value=8000.0, value=0.0, step=10.0)
    a_max_val = st.number_input("Max Scale Factor (a_max)", value=24.8553)
    cycle_val = st.number_input("Cosmic Cycle Length (Gyr)", value=3992.2)
output = YMWD_Calculator(
    Year=year,
    Month=month,
    Day=day,
    int_weeks=int_weeks,
    string_days=string_days,
    timezone=tz_choice,
    julian=julian_mode,
    cosmic=cosmic_mode,
    Gyr_since_2026=gyr_val,
    a_value=a_max_val,
    cycle_gyr=cycle_val,
    sidereal=sidereal_mode,
    longitude=lon_val
)

st.subheader("Live Output")
for key, value in output.items():
    if isinstance(value, float):
        formatted_val = f"{value:.6e}" if abs(value) >= 1e10 else f"{value:.6f}"
    else:
        formatted_val = value
    st.metric(label=key, value=formatted_val)



