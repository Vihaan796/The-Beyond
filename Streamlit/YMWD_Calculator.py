import math as m
import datetime
import calendar
from zoneinfo import ZoneInfo
def YMWD_Calculator(Year: int | None = None, Month: int | None = None, Week: int | float | None = None, Day: int | None = None, int_weeks: bool = False, string_days: bool=False, timezone: str | None = None, julian: bool=False, cosmic: bool=False, Gyr_since_2026: int | float = 0.0, a_value: float = 24.8553, cycle_gyr: float = 3992.2, sidereal: bool=False, longitude: float = 0.0):
    """
Calculate civil calendar metrics, Julian Dates, Sidereal Time, and cosmological deep-time scales.

Args:
    Year (int | None): Target year. Defaults to the current year if None.
    Month (int | None): Target month (1-12). Defaults to the current month if None.
    Week (int | float | None): Reserved week parameter (currently unused). Defaults to None.
    Day (int | None): Target day of the month. Defaults to the current day if None.
    int_weeks (bool): If True, returns whole integer weeks in the month; otherwise returns rounded decimal weeks.
    string_days (bool): If True, returns the weekday name (e.g., 'Monday') instead of total days in the month.
    timezone (str | None): Pass 'astro' (case-insensitive) for UTC; defaults to IST (Asia/Kolkata).
    julian (bool): If True, includes Julian Date (JD), Modified Julian Date (MJD), and J2000 years.
    cosmic (bool): If True, includes cosmic calendar year, SI seconds, Planck time units, and scale factor a(t).
    Gyr_since_2026 (int | float): Billions of years elapsed since the 2026 baseline for cosmic mode. Defaults to 0.0.
    a_value (float): Maximum cosmic scale factor (a_max) for the closed-universe cycloid model. Defaults to 24.8553.
    cycle_gyr (float): Full cosmic cycle duration in billions of years (Gyr). Defaults to 3992.2.
    sidereal (bool): If True, includes Greenwich Mean Sidereal Time (GMST) and Local Sidereal Time (LST) in hours.
    longitude (float): Observer's geographic longitude in degrees (East positive, West negative). Defaults to 0.0.

Returns:
    dict: A combined dictionary of outputs for all active modes (julian, cosmic, sidereal), or a civil
    calendar breakdown ('Year', 'Month', 'Week', 'Day') if all astronomical mode flags are False.
"""

    normal_timezone = ZoneInfo("Asia/Kolkata")
    if timezone is not None and timezone.lower() == "astro":
       timezone = ZoneInfo("UTC")
    else:
       timezone = normal_timezone
    current_time = datetime.datetime.now(timezone)
    utc_now = current_time.astimezone(ZoneInfo("UTC"))
    if julian or sidereal:
       basetime = utc_now
    else:
       basetime = current_time
    target_year = Year if Year is not None else basetime.year
    target_day = Day if Day is not None else basetime.day
    target_month = Month if Month is not None else basetime.month
    days_in_month = calendar.monthrange(target_year, target_month)[1]
    weeks_in_month = days_in_month // 7 if int_weeks else round(days_in_month / 7, 2)
    if string_days:
       day_output = datetime.date(target_year, target_month, target_day).strftime("%A")
    else:
       day_output = days_in_month
    target_dt = datetime.datetime(target_year, target_month, target_day, utc_now.hour, utc_now.minute, utc_now.second, utc_now.microsecond, tzinfo=ZoneInfo("UTC"))
    j2000_anchor = datetime.datetime(2000, 1, 1, 12, 0, 0, 0, tzinfo=ZoneInfo("UTC"))
    JD_pre = target_dt - j2000_anchor
    JD_prep = JD_pre.total_seconds() / 86400
    JD = JD_prep + 2451545.0
    MJD = JD - 2400000.5
    JD_sum = JD - 2451545.0
    J2000_years =  JD_sum / 365.25
    Calendar_Cosmic_Year = 2026 + (Gyr_since_2026 * 1e9)
    Sec_per_year = 365.25 * 86400
    SI_Seconds = Sec_per_year * (Gyr_since_2026 * 1e9)
    Planck_Time_Unit = SI_Seconds / 5.391247e-44
    theta = m.pi * (Gyr_since_2026 / cycle_gyr)
    a = a_value * abs(m.sin(theta))
    GMST_raw = 18.697374558 + (24.06570982441908 * JD_sum)
    GMST_hours = GMST_raw % 24
    longitude_hours = longitude / 15.0
    LST = (GMST_hours + (longitude_hours)) % 24

    result = {}
    if julian:
          result.update({
           "Julian_Date": JD,
           "Modified_Julian_Date": MJD,
           "J2000_years": J2000_years
       })

    if cosmic:
          result.update({
           "Calendar(Cosmic) Year": Calendar_Cosmic_Year,
           "SI Seconds": SI_Seconds,
           "Planck Time": Planck_Time_Unit,
           "Scale Factor": a
           })
    if sidereal:
          result.update({
              "GMST hours": GMST_hours,
              "LST hours": LST
          })
    if not result:
          result.update({
        "Year": target_year,
        "Month": target_month,
        "Week": weeks_in_month,
        "Day": day_output
       })
    return result
print(YMWD_Calculator(timezone="astro", julian=True, cosmic=True))
