"""Static configuration: cities, stations, series, strategy settings.

Station choices come from the Kalshi contract rules where known. Every run also
saves each series' rules text to data/meta/series.json, and the report lists
any Kalshi temperature series that is not mapped here, so the map can be fixed.
"""

KALSHI_API = "https://api.elections.kalshi.com/trade-api/v2"
USER_AGENT = "kalshi-weather-paper-tracker (research script)"

# std_offset = hours from UTC in local STANDARD time (settlement day is
# midnight-to-midnight local standard time, even during DST).
CITIES = {
    "NYC": dict(name="New York (Central Park)", station="KNYC", lat=40.7789, lon=-73.9692, std_offset=-5, cli="NYC"),
    "CHI": dict(name="Chicago (Midway)", station="KMDW", lat=41.7860, lon=-87.7524, std_offset=-6, cli="MDW"),
    "MIA": dict(name="Miami", station="KMIA", lat=25.7881, lon=-80.3169, std_offset=-5, cli="MIA"),
    "AUS": dict(name="Austin (Bergstrom)", station="KAUS", lat=30.1831, lon=-97.6799, std_offset=-6, cli="AUS"),
    "DEN": dict(name="Denver", station="KDEN", lat=39.8466, lon=-104.6562, std_offset=-7, cli="DEN"),
    "LAX": dict(name="Los Angeles (LAX)", station="KLAX", lat=33.9382, lon=-118.3866, std_offset=-8, cli="LAX"),
    "PHL": dict(name="Philadelphia", station="KPHL", lat=39.8733, lon=-75.2268, std_offset=-5, cli="PHL"),
    "HOU": dict(name="Houston (Hobby)", station="KHOU", lat=29.6375, lon=-95.2825, std_offset=-6, cli="HOU"),
    "DAL": dict(name="Dallas (DFW)", station="KDFW", lat=32.8968, lon=-97.0380, std_offset=-6, cli="DFW"),
    "PHX": dict(name="Phoenix", station="KPHX", lat=33.4277, lon=-112.0038, std_offset=-7, cli="PHX"),
    "SAN": dict(name="San Diego", station="KSAN", lat=32.7336, lon=-117.1831, std_offset=-8, cli="SAN"),
    "SEA": dict(name="Seattle", station="KSEA", lat=47.4447, lon=-122.3144, std_offset=-8, cli="SEA"),
    "SFO": dict(name="San Francisco (SFO)", station="KSFO", lat=37.6197, lon=-122.3647, std_offset=-8, cli="SFO"),
    "ATL": dict(name="Atlanta", station="KATL", lat=33.6301, lon=-84.4418, std_offset=-5, cli="ATL"),
    "BOS": dict(name="Boston", station="KBOS", lat=42.3606, lon=-71.0097, std_offset=-5, cli="BOS"),
    "DCA": dict(name="Washington (DCA)", station="KDCA", lat=38.8483, lon=-77.0342, std_offset=-5, cli="DCA"),
    "LAS": dict(name="Las Vegas", station="KLAS", lat=36.0719, lon=-115.1634, std_offset=-8, cli="LAS"),
    "MSP": dict(name="Minneapolis", station="KMSP", lat=44.8831, lon=-93.2289, std_offset=-6, cli="MSP"),
    "MSY": dict(name="New Orleans", station="KMSY", lat=29.9934, lon=-90.2580, std_offset=-6, cli="MSY"),
    "OKC": dict(name="Oklahoma City", station="KOKC", lat=35.3889, lon=-97.6006, std_offset=-6, cli="OKC"),
    "SAT": dict(name="San Antonio", station="KSAT", lat=29.5443, lon=-98.4839, std_offset=-6, cli="SAT"),
    "EWR": dict(name="Newark", station="KEWR", lat=40.6825, lon=-74.1694, std_offset=-5, cli="EWR"),
    "SDF": dict(name="Louisville", station="KSDF", lat=38.1744, lon=-85.7361, std_offset=-5, cli="SDF"),
    "TTN": dict(name="Trenton", station="KTTN", lat=40.2767, lon=-74.8135, std_offset=-5, cli="TTN"),
}

# Kalshi series ticker -> (city key, "high" | "low"). Unknown KXHIGH*/KXLOW*
# series are still recorded (prices only) and flagged in the report.
SERIES = {
    "KXHIGHNY": ("NYC", "high"), "KXLOWNY": ("NYC", "low"), "KXLOWTNYC": ("NYC", "low"),
    "KXHIGHCHI": ("CHI", "high"), "KXLOWCHI": ("CHI", "low"), "KXLOWTCHI": ("CHI", "low"),
    "KXHIGHMIA": ("MIA", "high"), "KXLOWMIA": ("MIA", "low"), "KXLOWTMIA": ("MIA", "low"),
    "KXHIGHAUS": ("AUS", "high"), "KXLOWAUS": ("AUS", "low"), "KXLOWTAUS": ("AUS", "low"),
    "KXHIGHDEN": ("DEN", "high"), "KXHIGHTEMPDEN": ("DEN", "high"), "KXLOWDEN": ("DEN", "low"), "KXLOWTDEN": ("DEN", "low"),
    "KXHIGHLAX": ("LAX", "high"), "KXLOWLAX": ("LAX", "low"), "KXLOWTLAX": ("LAX", "low"),
    "KXHIGHPHIL": ("PHL", "high"), "KXLOWPHIL": ("PHL", "low"), "KXLOWTPHIL": ("PHL", "low"),
    "KXHIGHTHOU": ("HOU", "high"), "KXLOWTHOU": ("HOU", "low"),
    "KXHIGHTDAL": ("DAL", "high"), "KXLOWTDAL": ("DAL", "low"),
    "KXHIGHTPHX": ("PHX", "high"), "KXLOWTPHX": ("PHX", "low"),
    "KXHIGHTSAN": ("SAN", "high"), "KXHIGHTKSAN": ("SAN", "high"), "KXLOWTSAN": ("SAN", "low"),
    "KXHIGHTSEA": ("SEA", "high"), "KXLOWTSEA": ("SEA", "low"),
    "KXHIGHTSFO": ("SFO", "high"), "KXLOWTSFO": ("SFO", "low"),
    "KXHIGHTATL": ("ATL", "high"), "KXLOWTATL": ("ATL", "low"),
    "KXHIGHTBOS": ("BOS", "high"), "KXLOWTBOS": ("BOS", "low"),
    "KXHIGHTDC": ("DCA", "high"), "KXLOWTDC": ("DCA", "low"),
    "KXHIGHTLV": ("LAS", "high"), "KXLOWTLV": ("LAS", "low"),
    "KXHIGHTMIN": ("MSP", "high"), "KXLOWTMIN": ("MSP", "low"),
    "KXHIGHTNOLA": ("MSY", "high"), "KXLOWTNOLA": ("MSY", "low"),
    "KXHIGHTOKC": ("OKC", "high"), "KXLOWTOKC": ("OKC", "low"),
    "KXHIGHTSATX": ("SAT", "high"), "KXLOWTSATX": ("SAT", "low"),
    "KXHIGHTEWR": ("EWR", "high"), "KXLOWTEWR": ("EWR", "low"),
    "KXHIGHTTTN": ("TTN", "high"), "KXLOWTTTN": ("TTN", "low"),
    "KXHIGHTSDF": ("SDF", "high"), "KXLOWTSDF": ("SDF", "low"),
    "KXHIGHHOU": ("HOU", "high"), "KXHIGHOU": ("HOU", "high"),
    "KXLOWNYC": ("NYC", "low"), "KXLOWTKSAN": ("SAN", "low"),
}

# Open-Meteo model ids. Each is requested separately so a bad id can't break the rest.
OPEN_METEO_MODELS = {
    "om_best": "best_match",
    "om_gfs": "gfs_seamless",
    "om_hrrr": "gfs_hrrr",
    "om_nbm": "ncep_nbm_conus",
    "om_ecmwf": "ecmwf_ifs025",
    "om_icon": "icon_seamless",
    "om_gem": "gem_seamless",
    # gfs_seamless blends HRRR into its first hours over the US, so it tracks om_hrrr closely;
    # pure GFS is added separately
    "om_gfs_global": "gfs_global",
}

# Paper trading
CONTRACTS_PER_BET = 10
TAKER_FEE_RATE = 0.07  # Kalshi fee = ceil_to_cent(0.07 * C * P * (1 - P))
MAKER_FEE_RATE = 0.0175  # worst case; many series charge makers 0

# Decision windows, in local standard time of the city. A strategy decides once
# per (event, window): on the first hourly run that falls inside the window.
WINDOWS = {
    "D-1_evening": dict(day_offset=-1, start_hour=16, end_hour=21, prior_sigma=3.0),
    "D0_morning": dict(day_offset=0, start_hour=7, end_hour=11, prior_sigma=2.2),
}
