# ruff: noqa: E501  (translation data: one sentence per line keeps each entry reviewable)
"""Bengali for API text: simple, everyday wording. Numbers, dates, units and terms of art (P − ET0, ET0, GRACE, SPI,
AQUASTAT, SDG, FAO-56, ERA5, Kc, TAW, RAW, AWD) are kept as they are. Templates use {placeholders}; captured place
names, class words and month labels are translated by app.i18n.term, numbers are copied unchanged."""
from __future__ import annotations

NAMES: dict[str, str] = {
    "Bangladesh": "বাংলাদেশ", "Barishal": "বরিশাল", "Chattogram": "চট্টগ্রাম", "Dhaka": "ঢাকা", "Khulna": "খুলনা",
    "Mymensingh": "ময়মনসিংহ", "Rajshahi": "রাজশাহী", "Rangpur": "রংপুর", "Sylhet": "সিলেট",
}

TERMS: dict[str, str] = {
    # SPI dryness classes
    "Extremely dry": "অত্যন্ত শুষ্ক", "Severely dry": "খুব শুষ্ক", "Moderately dry": "মাঝারি শুষ্ক",
    "Near normal or wet": "স্বাভাবিক বা ভেজা", "Moderately wet": "মাঝারি ভেজা", "Very wet": "খুব ভেজা",
    "Extremely wet": "অত্যন্ত ভেজা", "not classified": "শ্রেণিভুক্ত নয়", "class unavailable": "শ্রেণি পাওয়া যায়নি",
    "no class": "শ্রেণি নেই",
    # IMD rainfall categories
    "Large deficient": "অনেক কম", "Deficient": "কম", "Normal": "স্বাভাবিক", "Excess": "বেশি", "Large excess": "অনেক বেশি",
    "No rain": "বৃষ্টি নেই",
    # FAO SDG 6.4.2 classes and risk levels
    "No stress": "চাপ নেই", "Low": "নিম্ন", "Low-medium": "নিম্ন-মাঝারি", "Medium": "মাঝারি", "Medium-high": "মাঝারি-উচ্চ",
    "High": "উচ্চ", "Critical": "সংকটজনক", "Extremely high": "অত্যন্ত উচ্চ",
    # alert severities (lower case in counts)
    "critical": "সংকটজনক", "high": "উচ্চ", "medium": "মাঝারি", "low": "নিম্ন", "info": "তথ্য",
    # comparison words
    "higher": "বেশি", "lower": "কম", "warmer than": "বেশি গরম", "cooler than": "বেশি ঠান্ডা", "close to": "কাছাকাছি",
    "increased": "বেড়েছে", "decreased": "কমেছে",
    # months
    "Jan": "জানুয়ারি", "Feb": "ফেব্রুয়ারি", "Mar": "মার্চ", "Apr": "এপ্রিল", "May": "মে", "Jun": "জুন", "Jul": "জুলাই",
    "Aug": "আগস্ট", "Sep": "সেপ্টেম্বর", "Oct": "অক্টোবর", "Nov": "নভেম্বর", "Dec": "ডিসেম্বর",
    # crop stages
    "not planted": "রোপণ হয়নি", "initial": "প্রাথমিক", "development": "বৃদ্ধি", "mid": "মধ্য", "late": "শেষ", "harvested": "কাটা হয়েছে",
    # data levels
    "national": "জাতীয়", "division": "বিভাগ",
    # crops
    "Rice — Boro (dry season)": "ধান — বোরো (শুষ্ক মৌসুম)", "Rice — Aman (monsoon)": "ধান — আমন (বর্ষা)",
    "Rice — Aus": "ধান — আউশ", "Wheat": "গম", "Maize": "ভুট্টা", "Potato": "আলু",
    "Boro rice": "বোরো ধান", "Rice (Boro)": "ধান (বোরো)", "Rice (Aman)": "ধান (আমন)", "Rice (Aus)": "ধান (আউশ)", "Aman rice": "আমন ধান", "Aus rice": "আউশ ধান",
}

EXACT: dict[str, str] = {
    # alerts
    "Declining regional water storage (GRACE)": "আঞ্চলিক পানির মজুত কমছে (GRACE)",
    "High dry-season water stress": "শুষ্ক মৌসুমে পানির উচ্চ চাপ",
    "Recent rainfall below normal": "সাম্প্রতিক বৃষ্টি স্বাভাবিকের চেয়ে কম",
    "Dry conditions (last 3 months)": "শুষ্ক অবস্থা (গত ৩ মাস)",
    "Rainfall well below normal (last 30 days)": "বৃষ্টি স্বাভাবিকের চেয়ে অনেক কম (গত ৩০ দিন)",
    "Predicted dry conditions": "শুষ্ক অবস্থার পূর্বাভাস",
    "Unmet dry-season demand": "শুষ্ক মৌসুমের অপূর্ণ চাহিদা",
    "High distribution losses": "সরবরাহে বেশি অপচয়",
    "Monitor soil moisture and irrigation needs; check the Irrigation Advisor.":
        "মাটির আর্দ্রতা ও সেচের প্রয়োজন খেয়াল রাখুন; সেচ পরামর্শ (Smart Irrigation) দেখুন।",
    "Prioritise domestic supply, promote Alternate Wetting and Drying in Boro rice and review groundwater abstraction schedules (see Water Budget optimizer).":
        "ঘরের পানি সরবরাহকে আগে গুরুত্ব দিন, বোরো ধানে পর্যায়ক্রমে ভেজানো ও শুকানো (AWD) পদ্ধতি চালু করুন এবং ভূগর্ভস্থ পানি তোলার সময়সূচি পর্যালোচনা করুন (Water Budget অপ্টিমাইজার দেখুন)।",
    "Treat groundwater as a finite buffer: avoid expanding dry-season abstraction without monitoring.":
        "ভূগর্ভস্থ পানিকে সীমিত মজুত হিসেবে দেখুন: পর্যবেক্ষণ ছাড়া শুষ্ক মৌসুমে পানি তোলা বাড়াবেন না।",
    "Division values.": "বিভাগের মান।",
    "National totals = sum of the 8 divisions.": "জাতীয় মোট = ৮টি বিভাগের যোগফল।",
    "Stored alerts from the rule engine (config/alert_rules.yaml). National alerts are included for every division; prediction-based alerts are marked isPrediction.":
        "নিয়মভিত্তিক ব্যবস্থার সংরক্ষিত সতর্কবার্তা। জাতীয় সতর্কবার্তা প্রতিটি বিভাগে দেখানো হয়; পূর্বাভাসভিত্তিক সতর্কবার্তা আলাদা করে চিহ্নিত।",
    "SPI dryness classes (McKee et al. 1993; WMO-No. 1090, 2012) applied to a normal z-score of 3-month P - ET0 against 1991-2020":
        "৩ মাসের P - ET0-এর ১৯৯১-২০২০ তুলনায় z-স্কোরে SPI শুষ্কতা শ্রেণি (McKee et al. 1993; WMO-No. 1090, 2012) প্রয়োগ করা হয়েছে",
    # water budget
    "Distribution losses": "সরবরাহে অপচয়", "Surface water": "ভূপৃষ্ঠের পানি", "Total available": "মোট প্রাপ্য",
    "Unallocated (storage / outflow)": "বণ্টন হয়নি (মজুত / বহির্গমন)", "Groundwater": "ভূগর্ভস্থ পানি",
    "Agriculture": "কৃষি", "Domestic": "গৃহস্থালি", "Industry": "শিল্প", "Environment": "পরিবেশ",
    "'Current' allocation is a pro-rata proxy for current practice, not observed allocation data.":
        "'বর্তমান' বণ্টন হলো বর্তমান চর্চার আনুপাতিক অনুমান, পর্যবেক্ষিত বণ্টনের তথ্য নয়।",
    "Distribution losses apply to piped domestic and industrial conveyance; irrigation losses are inside agricultural gross demand (irrigation efficiency).":
        "সরবরাহের অপচয় পাইপে যাওয়া গৃহস্থালি ও শিল্পের পানিতে ধরা হয়; সেচের অপচয় কৃষির মোট চাহিদার মধ্যেই ধরা আছে (সেচ দক্ষতা)।",
    "Environment = reserved in-stream share of surface supply (AQUASTAT environmental flow requirement).":
        "পরিবেশ = নদীতে রেখে দেওয়া ভূপৃষ্ঠের পানির অংশ (AQUASTAT পরিবেশগত প্রবাহের প্রয়োজন)।",
    "Supply = surface (transboundary inflow + local runoff) + renewable groundwater; Estimated from AQUASTAT and ERA5 rainfall normals.":
        "সরবরাহ = ভূপৃষ্ঠের পানি (সীমান্ত পেরিয়ে আসা প্রবাহ + স্থানীয় প্রবাহ) + নবায়নযোগ্য ভূগর্ভস্থ পানি; AQUASTAT ও ERA5 বৃষ্টির স্বাভাবিক মান থেকে হিসাব করা।",
    "Dry season (December-April)": "শুষ্ক মৌসুম (ডিসেম্বর-এপ্রিল)", "Annual": "বার্ষিক",
    # dashboard KPIs
    "Current efficiency: AQUASTAT irrigation requirement / agricultural withdrawal": "বর্তমান দক্ষতা: AQUASTAT সেচের প্রয়োজন / কৃষিতে পানি উত্তোলন",
    "OLS trend of the national TWS anomaly with seasonal harmonics; regional (~300 km).":
        "মৌসুমি প্রভাব বাদ দিয়ে জাতীয় TWS স্বাভাবিক থেকে পার্থক্যের OLS প্রবণতা; আঞ্চলিক (~৩০০ কিমি)।",
    "Irrigation demand (weather-based)": "সেচের চাহিদা (আবহাওয়াভিত্তিক)",
    "Potential water saving (scenario)": "সম্ভাব্য পানি সাশ্রয় (পরিস্থিতি)", "Water availability": "পানির প্রাপ্যতা",
    "Water storage (GRACE TWS anomaly)": "পানির মজুত (GRACE TWS স্বাভাবিক থেকে পার্থক্য)",
    "Water utilization (SDG 6.4.2 water stress)": "পানির ব্যবহার (SDG 6.4.2 পানির চাপ)",
    "National data: this source has no division-level values.": "জাতীয় তথ্য: এই উৎসে বিভাগভিত্তিক মান নেই।",
    "National withdrawal statistics are not available per division.": "পানি উত্তোলনের জাতীয় পরিসংখ্যান বিভাগভিত্তিক পাওয়া যায় না।",
    "Total water storage, not a groundwater level; regional (~300 km).": "মোট পানির মজুত, ভূগর্ভস্থ পানির স্তর নয়; আঞ্চলিক (~৩০০ কিমি)।",
    "Reference-crop estimate (Kc = 1) at the division's representative point.": "বিভাগের প্রতিনিধি বিন্দুতে রেফারেন্স ফসলের হিসাব (Kc = 1)।",
    "Total water storage (TWS) anomaly, cm equivalent water height — not a groundwater level":
        "মোট পানির মজুত (TWS) স্বাভাবিক থেকে পার্থক্য, সমতুল্য পানির উচ্চতা সেমিতে — ভূগর্ভস্থ পানির স্তর নয়",
    "Weather-derived indicators at each division's representative point (ERA5 reanalysis and Open-Meteo forecast). National statistics (AQUASTAT) are not available per division and are not shown here.":
        "প্রতিটি বিভাগের প্রতিনিধি বিন্দুর আবহাওয়া থেকে পাওয়া সূচক (ERA5 পুনর্বিশ্লেষণ ও Open-Meteo পূর্বাভাস)। জাতীয় পরিসংখ্যান (AQUASTAT) বিভাগভিত্তিক নেই, তাই এখানে দেখানো হয়নি।",
    "Weather-model estimate of current conditions, not a station reading.": "বর্তমান অবস্থার আবহাওয়া-মডেল অনুমান, কোনো স্টেশনের মাপা মান নয়।",
    "Representative divisional weather points (Open-Meteo weather model), not weather stations. Each point stands for its whole division.":
        "বিভাগের প্রতিনিধি আবহাওয়া বিন্দু (Open-Meteo আবহাওয়া মডেল), আবহাওয়া স্টেশন নয়। প্রতিটি বিন্দু পুরো বিভাগকে বোঝায়।",
    "Climatic water balance P − ET0, last 30 days": "জলবায়ুগত পানির ভারসাম্য P − ET0, গত ৩০ দিন",
    "Climatic water balance P − ET0, next 7 days (forecast)": "জলবায়ুগত পানির ভারসাম্য P − ET0, আগামী ৭ দিন (পূর্বাভাস)",
    "Rainfall, last 30 days minus the same days last year": "গত ৩০ দিনের বৃষ্টি বিয়োগ গত বছরের একই দিনগুলো",
    "Rainfall, last 30 days vs 1991–2020 mean": "গত ৩০ দিনের বৃষ্টি বনাম ১৯৯১–২০২০ গড়",
    "Reference-crop irrigation need, last 30 days": "রেফারেন্স ফসলের সেচের প্রয়োজন, গত ৩০ দিন",
    "Seasonal dryness (3-month P − ET0 z-score)": "মৌসুমি শুষ্কতা (৩ মাসের P − ET0 z-স্কোর)",
    "Climatic water balance P - ET0": "জলবায়ুগত পানির ভারসাম্য P - ET0", "Mean temperature": "গড় তাপমাত্রা",
    "Soil moisture 0-7 cm (model)": "মাটির আর্দ্রতা ০-৭ সেমি (মডেল)", "Rainfall": "বৃষ্টি", "Temperature": "তাপমাত্রা",
    "Climatic water balance (P - ET0) anomaly": "জলবায়ুগত পানির ভারসাম্য (P - ET0)-এর স্বাভাবিক থেকে পার্থক্য",
    "Rainfall anomaly vs 1991-2020 normal": "১৯৯১-২০২০ স্বাভাবিকের তুলনায় বৃষ্টির পার্থক্য",
    "Agricultural demand: FAO-56 model vs AQUASTAT reported withdrawal": "কৃষির চাহিদা: FAO-56 মডেল বনাম AQUASTAT-এ জানানো উত্তোলন",
    "Annual stress ratio: BlueSense vs FAO SDG 6.4.2 water stress": "বার্ষিক চাপের অনুপাত: BlueSense বনাম FAO SDG 6.4.2 পানির চাপ",
    "Both divide withdrawals/demand by renewable supply minus environmental flow requirements.":
        "দুটোই উত্তোলন/চাহিদাকে নবায়নযোগ্য সরবরাহ বিয়োগ পরিবেশগত প্রবাহের প্রয়োজন দিয়ে ভাগ করে।",
    "The model applies FAO-56 to all AQUASTAT irrigated rice as Boro; differences show the uncertainty of these assumptions.":
        "মডেল AQUASTAT-এর সব সেচের ধানকে বোরো ধরে FAO-56 প্রয়োগ করে; পার্থক্যগুলো এই অনুমানের অনিশ্চয়তা দেখায়।",
    # explorer
    "A difference between periods is not evidence of its cause.": "দুই সময়ের পার্থক্য তার কারণের প্রমাণ নয়।",
    "A percentage change is given for rainfall only; for temperature and the GRACE anomaly the absolute change is the meaningful quantity.":
        "শতাংশ পরিবর্তন শুধু বৃষ্টির জন্য দেওয়া হয়; তাপমাত্রা ও GRACE স্বাভাবিক থেকে পার্থক্যের জন্য আসল পরিবর্তনই অর্থবহ।",
    "GRACE is the national series (regional, ~300 km) and starts in 2002-04; its means use the months present (the 2017-07 to 2018-05 mission gap is not filled).":
        "GRACE জাতীয় সিরিজ (আঞ্চলিক, ~৩০০ কিমি), শুরু ২০০২-০৪ থেকে; গড় হিসাবে শুধু থাকা মাসগুলো ধরা হয় (২০১৭-০৭ থেকে ২০১৮-০৫-এর ফাঁক পূরণ করা হয়নি)।",
    "Means use complete calendar years only; missing years are listed, never filled.":
        "গড় হিসাবে শুধু পূর্ণ বছর ধরা হয়; বাদ পড়া বছরগুলো তালিকায় দেখানো হয়, কখনো পূরণ করা হয় না।",
    "Complete years only; GRACE national months present; no interpolation.": "শুধু পূর্ণ বছর; GRACE-এর থাকা জাতীয় মাস; কোনো অনুমিত পূরণ নেই।",
    "National estimate based on eight representative divisional weather points.": "আটটি বিভাগীয় প্রতিনিধি আবহাওয়া বিন্দুর ভিত্তিতে জাতীয় অনুমান।",
    "Representative Open-Meteo point for the division.": "বিভাগের প্রতিনিধি Open-Meteo বিন্দু।",
    "3-month P − ET0 z-score": "৩ মাসের P − ET0 z-স্কোর", "Annual mean temperature trend": "বার্ষিক গড় তাপমাত্রার প্রবণতা",
    "Annual rainfall trend": "বার্ষিক বৃষ্টির প্রবণতা", "Departure from normal": "স্বাভাবিক থেকে পার্থক্য",
    "Dry-season stress ratio (engine estimate)": "শুষ্ক মৌসুমের চাপের অনুপাত (ইঞ্জিনের অনুমান)",
    "Mean temperature, last 12 complete months": "গড় তাপমাত্রা, গত ১২টি পূর্ণ মাস", "Normal (1991–2020)": "স্বাভাবিক (১৯৯১–২০২০)",
    "Normal for the same months (1991–2020)": "একই মাসগুলোর স্বাভাবিক (১৯৯১–২০২০)",
    "Predicted dryness z (next month)": "পূর্বাভাসিত শুষ্কতা z (আগামী মাস)", "Rainfall, last 12 complete months": "বৃষ্টি, গত ১২টি পূর্ণ মাস",
    "TWS anomaly, latest month (national)": "TWS স্বাভাবিক থেকে পার্থক্য, সর্বশেষ মাস (জাতীয়)", "TWS trend (national)": "TWS প্রবণতা (জাতীয়)",
    "Mean of the same calendar months 1991–2020": "১৯৯১–২০২০ সালের একই মাসগুলোর গড়", "Not a groundwater level": "ভূগর্ভস্থ পানির স্তর নয়",
    "autocorrelation ignored": "স্বয়ংসম্পর্ক বিবেচনা করা হয়নি", "describes change, not its cause": "পরিবর্তন বোঝায়, তার কারণ নয়",
    "dry season = the engine's dry-season months": "শুষ্ক মৌসুম = ইঞ্জিনের শুষ্ক মৌসুমের মাসগুলো",
    "Rule: the higher of the two levels.": "নিয়ম: দুই স্তরের মধ্যে যেটি বেশি।",
    "GRACE cannot resolve a single division (about 300 km), so this is national context only.":
        "GRACE একটি বিভাগ আলাদা করে দেখতে পারে না (প্রায় ৩০০ কিমি), তাই এটি শুধু জাতীয় প্রেক্ষাপট।",
    "Historical surface-water occurrence (1984–2021, JRC Global Surface Water) is shown on the map. BlueSense stores no per-region statistic for it, so no surface-water percentage is reported.":
        "ভূপৃষ্ঠের পানির ঐতিহাসিক উপস্থিতি (১৯৮৪–২০২১, JRC Global Surface Water) মানচিত্রে দেখানো হয়েছে। BlueSense এর কোনো অঞ্চলভিত্তিক পরিসংখ্যান রাখে না, তাই ভূপৃষ্ঠের পানির শতাংশ দেওয়া হয়নি।",
    "Estimated scarcity risk": "আনুমানিক পানি সংকটের ঝুঁকি", "Historical trend": "ঐতিহাসিক প্রবণতা",
    "Seasonal dryness": "মৌসুমি শুষ্কতা", "Surface water (JRC)": "ভূপৃষ্ঠের পানি (JRC)", "Water storage (GRACE)": "পানির মজুত (GRACE)",
    "Rainfall vs normal": "বৃষ্টি বনাম স্বাভাবিক", "Temperature vs normal": "তাপমাত্রা বনাম স্বাভাবিক",
    "GRACE resolves about 300 km: BlueSense uses only the national series; it is total water storage, not a groundwater level.":
        "GRACE প্রায় ৩০০ কিমি পর্যন্ত আলাদা করতে পারে: BlueSense শুধু জাতীয় সিরিজ ব্যবহার করে; এটি মোট পানির মজুত, ভূগর্ভস্থ পানির স্তর নয়।",
    "JRC surface-water occurrence (1984–2021) is a historical map layer; BlueSense stores no per-division statistic, so no surface-water number is given.":
        "JRC ভূপৃষ্ঠের পানির উপস্থিতি (১৯৮৪–২০২১) একটি ঐতিহাসিক মানচিত্র স্তর; BlueSense বিভাগভিত্তিক কোনো পরিসংখ্যান রাখে না, তাই কোনো সংখ্যা দেওয়া হয়নি।",
    "The scarcity risk is an estimate (engine stress ratio with area-based splits of national data, combined with an ML dryness class); it is not a measured quantity.":
        "পানি সংকটের ঝুঁকি একটি অনুমান (জাতীয় তথ্য এলাকা অনুযায়ী ভাগ করে ইঞ্জিনের চাপের অনুপাত এবং ML শুষ্কতা শ্রেণি মিলিয়ে); এটি মাপা কোনো পরিমাণ নয়।",
    "Trends describe change over time; they do not establish a cause.": "প্রবণতা সময়ের সাথে পরিবর্তন বোঝায়; এগুলো কারণ প্রমাণ করে না।",
    "Weather values come from one representative Open-Meteo point per division (ERA5 reanalysis), not from weather stations or division averages.":
        "আবহাওয়ার মান প্রতিটি বিভাগের একটি প্রতিনিধি Open-Meteo বিন্দু থেকে আসে (ERA5 পুনর্বিশ্লেষণ), আবহাওয়া স্টেশন বা বিভাগের গড় থেকে নয়।",
    "JRC Global Surface Water": "JRC Global Surface Water", "Scarcity risk (engine + ML)": "পানি সংকটের ঝুঁকি (ইঞ্জিন + ML)",
    "Weather (Open-Meteo / ERA5)": "আবহাওয়া (Open-Meteo / ERA5)", "30 m raster (map only)": "৩০ মি রাস্টার (শুধু মানচিত্র)",
    "one point per division": "প্রতি বিভাগে একটি বিন্দু",
    "one point per division; national = area-weighted mean of 8 points": "প্রতি বিভাগে একটি বিন্দু; জাতীয় = ৮টি বিন্দুর এলাকাভিত্তিক গড়",
    "~300 km effective (0.25° display grid)": "কার্যকর ~৩০০ কিমি (০.২৫° প্রদর্শন গ্রিড)", "1984–2021 aggregate": "১৯৮৪–২০২১ সমষ্টি",
    "daily, aggregated to months": "দৈনিক, মাসে যোগ করা", "monthly climatology / next-month prediction": "মাসিক জলবায়ু / আগামী মাসের পূর্বাভাস",
    "No measured groundwater levels are available; well observations (e.g. BWDB) would be needed to assess groundwater locally.":
        "মাপা ভূগর্ভস্থ পানির স্তর নেই; স্থানীয়ভাবে ভূগর্ভস্থ পানি বুঝতে কূপের পর্যবেক্ষণ (যেমন BWDB) দরকার।",
    "Rainfall has been well below normal: compare with river gauge and groundwater well records (not available in BlueSense) before drawing conclusions.":
        "বৃষ্টি স্বাভাবিকের চেয়ে অনেক কম হয়েছে: সিদ্ধান্ত নেওয়ার আগে নদীর পানির মাপ ও কূপের রেকর্ডের সাথে মিলিয়ে দেখুন (এগুলো BlueSense-এ নেই)।",
    "Seasonal dryness is at least moderately dry: watch the next months' rainfall and the predicted dryness class.":
        "মৌসুমি শুষ্কতা অন্তত মাঝারি শুষ্ক: আগামী মাসগুলোর বৃষ্টি ও পূর্বাভাসিত শুষ্কতা শ্রেণি খেয়াল রাখুন।",
    "Bangladesh row: area-weighted mean of the eight representative points (weather) and the national engine run (risk).":
        "বাংলাদেশের সারি: আটটি প্রতিনিধি বিন্দুর এলাকাভিত্তিক গড় (আবহাওয়া) এবং জাতীয় ইঞ্জিনের হিসাব (ঝুঁকি)।",
    "Rainfall and temperature: last 12 complete months of ERA5 reanalysis vs the 1991–2020 normal.":
        "বৃষ্টি ও তাপমাত্রা: ERA5 পুনর্বিশ্লেষণের গত ১২টি পূর্ণ মাস বনাম ১৯৯১–২০২০ স্বাভাবিক।",
    "Scarcity risk is an estimate per division; districts have no water values.": "পানি সংকটের ঝুঁকি বিভাগভিত্তিক অনুমান; জেলার কোনো পানির মান নেই।",
    # map layers
    "Combined risk class per division; districts show their parent division.": "প্রতি বিভাগের সম্মিলিত ঝুঁকি শ্রেণি; জেলায় তার বিভাগের মান দেখায়।",
    "One Bangladesh-wide value: ~300 km resolution, not well depth.": "পুরো বাংলাদেশের একটি মান: ~৩০০ কিমি রেজোলিউশন, কূপের গভীরতা নয়।",
    "OpenStreetMap waterways rendered by the CARTO basemap.": "CARTO বেসম্যাপে দেখানো OpenStreetMap জলপথ।",
    "Share of 1984-2021 Landsat observations with water, 30 m.": "১৯৮৪-২০২১ সালের Landsat পর্যবেক্ষণে পানি থাকার হার, ৩০ মি।",
    "Terrarium DEM tiles; vertical exaggeration labelled on the map.": "Terrarium DEM টাইল; উচ্চতা বাড়িয়ে দেখানোর মাত্রা মানচিত্রে লেখা আছে।",
    "geoBoundaries ADM1/ADM2, simplified.": "geoBoundaries ADM1/ADM2, সরল করা।",
    "3D terrain (exaggerated)": "৩ডি ভূখণ্ড (বাড়িয়ে দেখানো)", "Division and district boundaries": "বিভাগ ও জেলার সীমানা",
    "Groundwater storage trend (GRACE, regional)": "ভূগর্ভস্থ মজুতের প্রবণতা (GRACE, আঞ্চলিক)",
    "Rivers and canals (basemap waterways)": "নদী ও খাল (বেসম্যাপের জলপথ)",
    "Scarcity risk (engine stress + ML dryness)": "পানি সংকটের ঝুঁকি (ইঞ্জিনের চাপ + ML শুষ্কতা)",
    "Surface water occurrence (JRC GSW)": "ভূপৃষ্ঠের পানির উপস্থিতি (JRC GSW)",
    # predictions
    "Seasonal cycle removed": "মৌসুমি চক্র বাদ দেওয়া", "Regional storage trend, roughly 300 km resolution; not well depth.":
        "আঞ্চলিক মজুতের প্রবণতা, প্রায় ৩০০ কিমি রেজোলিউশন; কূপের গভীরতা নয়।",
    "12-month projection (trend + seasonal cycle)": "আগামী ১২ মাসের হিসাব (প্রবণতা + মৌসুমি চক্র)",
    "Terrestrial water storage anomaly (GRACE/GRACE-FO, Bangladesh mean)": "স্থলভাগের পানির মজুতের স্বাভাবিক থেকে পার্থক্য (GRACE/GRACE-FO, বাংলাদেশের গড়)",
    "Climatic water balance P - ET0 (ERA5)": "জলবায়ুগত পানির ভারসাম্য P - ET0 (ERA5)",
    "Agricultural demand is held at today's irrigated area and the 1991-2020 climate normal.":
        "কৃষির চাহিদা আজকের সেচকৃত জমি ও ১৯৯১-২০২০ জলবায়ুর স্বাভাবিক মানে স্থির ধরা হয়েছে।",
    "No reliable monthly consumption history exists for Bangladeshi divisions, so this is a transparent projection (Estimated), not a machine-learning forecast.":
        "বাংলাদেশের বিভাগগুলোর নির্ভরযোগ্য মাসিক ব্যবহারের ইতিহাস নেই, তাই এটি একটি স্বচ্ছ ভবিষ্যৎ হিসাব (অনুমান), মেশিন-লার্নিং পূর্বাভাস নয়।",
    "Regional population follows the national World Bank projection ratio (2022 regional shares held fixed).":
        "আঞ্চলিক জনসংখ্যা বিশ্বব্যাংকের জাতীয় ভবিষ্যৎ হিসাবের অনুপাত মেনে চলে (২০২২ সালের আঞ্চলিক অংশ স্থির ধরা)।",
    "Monthly rainfall is only weakly predictable months ahead; compare the model with the climatology baseline in the metrics panel before relying on it.":
        "কয়েক মাস আগে মাসিক বৃষ্টির পূর্বাভাস দুর্বল; ভরসা করার আগে মেট্রিক প্যানেলে মডেলটিকে জলবায়ুভিত্তিক ভিত্তির সাথে তুলনা করুন।",
    "Target is the climatic water balance D = P - ET0 from ERA5 reanalysis at one point per division, not measured scarcity or water availability.":
        "লক্ষ্য হলো প্রতি বিভাগের একটি বিন্দুতে ERA5 পুনর্বিশ্লেষণের জলবায়ুগত পানির ভারসাম্য D = P - ET0, মাপা পানি সংকট বা প্রাপ্যতা নয়।",
    "The 90% interval comes from validation residuals per calendar month; its computed test coverage is shown in the metrics panel.":
        "৯০% সীমা প্রতি মাসের যাচাই-ত্রুটি থেকে নেওয়া; এর পরীক্ষিত কভারেজ মেট্রিক প্যানেলে দেখানো আছে।",
    "Under a scenario the forecast is re-run with perturbed recent inputs plus the scenario's direct effect on the target month — labelled Simulated, not a forecast.":
        "কোনো পরিস্থিতিতে সাম্প্রতিক ইনপুট বদলে এবং লক্ষ্য মাসে পরিস্থিতির সরাসরি প্রভাব যোগ করে পূর্বাভাস আবার চালানো হয় — এটি সিমুলেশন, পূর্বাভাস নয়।",
    "area-weighted mean of division forecasts": "বিভাগের পূর্বাভাসগুলোর এলাকাভিত্তিক গড়",
    # flow
    "Assumption (parameters.yaml distribution_loss_rate or the What-if lever), not a statistic.":
        "অনুমান (parameters.yaml-এর distribution_loss_rate বা What-if লিভার), পরিসংখ্যান নয়।",
    "Conceptual illustration": "ধারণাগত চিত্র", "Conceptual illustration: hypothetical network, not a real system.":
        "ধারণাগত চিত্র: কাল্পনিক নেটওয়ার্ক, বাস্তব ব্যবস্থা নয়।",
    "Agricultural water withdrawal, Bangladesh": "কৃষিতে পানি উত্তোলন, বাংলাদেশ", "Industrial water withdrawal, Bangladesh": "শিল্পে পানি উত্তোলন, বাংলাদেশ",
    "Municipal water withdrawal, Bangladesh": "পৌর পানি উত্তোলন, বাংলাদেশ",
    "Real national statistic, shown for scale; not used by the network.": "বাস্তব জাতীয় পরিসংখ্যান, তুলনার জন্য দেখানো; নেটওয়ার্কে ব্যবহার হয় না।",
    "CSR RL06.3 mascons: 0.25° grid of 1° equal-area mascons, native resolution ~300 km. Regional context only; never a division score.":
        "CSR RL06.3 mascon: ১° সমান-এলাকার mascon-এর ০.২৫° গ্রিড, মূল রেজোলিউশন ~৩০০ কিমি। শুধু আঞ্চলিক প্রেক্ষাপট; কখনো বিভাগের মান নয়।",
    # irrigation
    "USDA-SCS monthly method": "USDA-SCS মাসিক পদ্ধতি", "National water stress (SDG 6.4.2)": "জাতীয় পানির চাপ (SDG 6.4.2)",
    "Rainfall, last 30 days vs 1991-2020": "গত ৩০ দিনের বৃষ্টি বনাম ১৯৯১-২০২০", "Seasonal dryness (3-month P - ET0)": "মৌসুমি শুষ্কতা (৩ মাসের P - ET0)",
    "Estimate — validate locally. This is not a field prescription; check with local extension services.":
        "এটি একটি অনুমান — স্থানীয়ভাবে যাচাই করুন। এটি মাঠের জন্য নির্দিষ্ট পরামর্শ নয়; স্থানীয় কৃষি সম্প্রসারণ অফিসের সাথে কথা বলুন।",
    "The crop is outside its season for the selected dates (not planted); no irrigation is estimated. Adjust the planting date or stage.":
        "বাছাই করা তারিখে ফসলটির মৌসুম নয় (রোপণ হয়নি); তাই সেচের হিসাব করা হয়নি। রোপণের তারিখ বা পর্যায় বদলে দেখুন।",
    "Open-Meteo model estimate (3-9 cm), not a field measurement": "Open-Meteo মডেলের অনুমান (৩-৯ সেমি), মাঠে মাপা মান নয়",
    "assumed field flooded to the AWD ponding depth": "ধরে নেওয়া হয়েছে মাঠ AWD পদ্ধতির পানি জমার গভীরতা পর্যন্ত ভেজানো",
    "model soil moisture (Open-Meteo, 3-9 cm; model data, not a field measurement)": "মডেলের মাটির আর্দ্রতা (Open-Meteo, ৩-৯ সেমি; মডেলের তথ্য, মাঠে মাপা নয়)",
    "assumed at field capacity": "মাঠের পূর্ণ ধারণক্ষমতায় ধরা হয়েছে",
    "Crop coefficient": "ফসল সহগ (Kc)", "Irrigation efficiency": "সেচ দক্ষতা", "Planting date": "রোপণের তারিখ",
    "Reference ET0": "রেফারেন্স ET0", "Soil moisture (start)": "মাটির আর্দ্রতা (শুরুতে)", "Weather point": "আবহাওয়া বিন্দু",
    "Soil": "মাটি", "Sand": "বালু", "Loamy sand": "দোআঁশ বালু", "Sandy loam": "বেলে দোআঁশ", "Loam": "দোআঁশ", "Silt loam": "পলি দোআঁশ",
    "Silt": "পলি", "Silty clay loam": "পলি এঁটেল দোআঁশ", "Silty clay": "পলি এঁটেল", "Clay": "এঁটেল", "Clay loam": "এঁটেল দোআঁশ",
    # flow disclaimer
    "Data source": "তথ্যের উৎস",
    # class sources
    "BlueSense display bins (not an official classification)": "BlueSense-এর প্রদর্শন ভাগ (সরকারি শ্রেণিবিভাগ নয়)",
    "India Meteorological Department rainfall departure categories": "ভারতীয় আবহাওয়া অধিদপ্তরের বৃষ্টির স্বাভাবিক থেকে পার্থক্যের শ্রেণি",
    "SPI classes (McKee et al. 1993; WMO-No. 1090, 2012)": "SPI শ্রেণি (McKee et al. 1993; WMO-No. 1090, 2012)",
    # errors
    "Internal server error.": "সার্ভারে একটি সমস্যা হয়েছে।",
    "CONCEPTUAL ILLUSTRATION (SIMULATED hypothetical network). BlueSense has no IoT sensors, no real-time pipe pressure and no pump or valve control; it does not detect physical leaks. The network uses no real data; the national AQUASTAT magnitudes are shown beside it for scale only.":
        "ধারণাগত চিত্র (সিমুলেট করা কাল্পনিক নেটওয়ার্ক)। BlueSense-এর কোনো IoT সেন্সর, রিয়েল-টাইম পাইপের চাপ বা পাম্প/ভালভ নিয়ন্ত্রণ নেই; এটি বাস্তবের লিক শনাক্ত করে না। নেটওয়ার্কে কোনো বাস্তব তথ্য ব্যবহার হয় না; শুধু তুলনার জন্য পাশে জাতীয় AQUASTAT মান দেখানো হয়েছে।",
    "Normal D for target month": "লক্ষ্য মাসের স্বাভাবিক D", "Variability of D (target month)": "D-এর তারতম্য (লক্ষ্য মাস)",
    "Extra inputs are not permitted": "অতিরিক্ত মান গ্রহণযোগ্য নয়",
    "midnight Pacific time (about 1-2 pm in Bangladesh)": "প্রশান্ত মহাসাগরীয় সময়ের মধ্যরাতে (বাংলাদেশে দুপুর প্রায় ১-২টা)",
    "ERA5/ERA5-Land reanalysis via Open-Meteo.": "Open-Meteo-র মাধ্যমে ERA5/ERA5-Land পুনর্বিশ্লেষণ।",
    "Dryness uses the existing 3-month P - ET0 normal z-score, with at least 25 complete reference windows in 1991-2020; it is not a gamma-fitted SPI.":
        "শুষ্কতা হলো ৩ মাসের P - ET0-এর স্বাভাবিক z-স্কোর, ১৯৯১-২০২০ সালের অন্তত ২৫টি পূর্ণ রেফারেন্স সময় দিয়ে হিসাব করা; এটি গামা-ফিট করা SPI নয়।",
    "National dryness is the area-weighted mean of all eight point z-scores.": "জাতীয় শুষ্কতা আটটি বিন্দুর z-স্কোরের এলাকাভিত্তিক গড়।",
    # What-if KPI labels
    "Annual water availability": "বার্ষিক পানির প্রাপ্যতা", "Dry-season availability": "শুষ্ক মৌসুমের প্রাপ্যতা",
    "Annual consumptive demand": "বার্ষিক ভোগের চাহিদা", "Dry-season consumptive demand": "শুষ্ক মৌসুমের ভোগের চাহিদা",
    "Annual unmet demand": "বার্ষিক অপূর্ণ চাহিদা", "Dry-season unmet demand": "শুষ্ক মৌসুমের অপূর্ণ চাহিদা",
    "Annual stress ratio": "বার্ষিক চাপের অনুপাত", "Dry-season stress ratio": "শুষ্ক মৌসুমের চাপের অনুপাত",
    "Annual distribution losses": "বার্ষিক সরবরাহে অপচয়", "Gross irrigation requirement (annual)": "মোট সেচের প্রয়োজন (বার্ষিক)",
    "Groundwater supply (annual)": "ভূগর্ভস্থ পানির সরবরাহ (বার্ষিক)",
    # KPI and prediction labels
    "Water demand": "পানির চাহিদা", "Groundwater storage": "ভূগর্ভস্থ পানির মজুত",
    "Climatic water balance (P - ET0)": "জলবায়ুগত পানির ভারসাম্য (P - ET0)",
    "Area-weighted mean of the eight division predictions": "আটটি বিভাগের পূর্বাভাসের এলাকাভিত্তিক গড়",
    "Prediction of the climatic water balance (P - ET0), not measured water availability.": "জলবায়ুগত পানির ভারসাম্যের (P - ET0) পূর্বাভাস, মাপা পানির প্রাপ্যতা নয়।",
    "Monthly water-balance model on the 1991-2020 normal climate year (derived), national only.": "১৯৯১-২০২০ সালের স্বাভাবিক জলবায়ু বছরের মাসিক পানি-ভারসাম্য মডেল (হিসাব করা), শুধু জাতীয়।",
    "Select a division to see a local explanation (the national value is an area-weighted mean of division forecasts).": "স্থানীয় ব্যাখ্যা দেখতে একটি বিভাগ বাছুন (জাতীয় মান বিভাগগুলোর পূর্বাভাসের এলাকাভিত্তিক গড়)।",
    "Very high": "খুব বেশি",
    # Copilot read-only tool descriptions (shown as tooltips; the model itself always gets the English descriptions)
    "Current weather (model estimate, Open-Meteo) for Bangladesh or a division: temperature, humidity, precipitation, wind, with time and data status.": "বাংলাদেশ বা কোনো বিভাগের বর্তমান আবহাওয়া (মডেলের অনুমান, Open-Meteo): তাপমাত্রা, আর্দ্রতা, বৃষ্টি, বাতাস, সময় ও তথ্যের অবস্থাসহ।",
    "Daily weather forecast (Open-Meteo) for the next 1-16 days: rain, temperature, reference ET0.": "আগামী ১-১৬ দিনের দৈনিক আবহাওয়ার পূর্বাভাস (Open-Meteo): বৃষ্টি, তাপমাত্রা, রেফারেন্স ET0।",
    "Command Center KPIs and insights for Bangladesh or a division (water stress, rainfall anomaly, storage, saving potential), each with data kind and date.": "বাংলাদেশ বা কোনো বিভাগের Command Center-এর মূল সূচক ও পর্যবেক্ষণ (পানির চাপ, বৃষ্টির স্বাভাবিক থেকে পার্থক্য, মজুত, সাশ্রয়ের সম্ভাবনা), প্রতিটির তথ্যের ধরন ও তারিখসহ।",
    "Weather-derived indicators and classes for all eight divisions (seasonal dryness z-score, 30-day rainfall vs normal, 7-day forecast water balance, reference-crop irrigation need).": "আটটি বিভাগের আবহাওয়াভিত্তিক সূচক ও শ্রেণি (মৌসুমি শুষ্কতার z-স্কোর, ৩০ দিনের বৃষ্টি বনাম স্বাভাবিক, ৭ দিনের পূর্বাভাসিত পানির ভারসাম্য, রেফারেন্স ফসলের সেচের প্রয়োজন)।",
    "National FAO AQUASTAT statistics with reference years: renewable water resources, withdrawals, SDG 6.4.2 water stress.": "রেফারেন্স বছরসহ FAO AQUASTAT-এর জাতীয় পরিসংখ্যান: নবায়নযোগ্য পানি, পানি উত্তোলন, SDG 6.4.2 পানির চাপ।",
    "National AQUASTAT water budget: renewable surface and groundwater, total, sector withdrawals, environmental flow, remainder, with each part's reference year.": "AQUASTAT-এর দেশের পানির হিসাব: নবায়নযোগ্য ভূপৃষ্ঠ ও ভূগর্ভস্থ পানি, মোট, খাতভিত্তিক উত্তোলন, পরিবেশগত প্রবাহ, অবশিষ্ট, প্রতিটি অংশের রেফারেন্স বছরসহ।",
    "GRACE terrestrial water storage anomaly for Bangladesh (regional, about 300 km resolution, not a well level): trend, latest month, change vs the same month last year.": "বাংলাদেশের GRACE স্থলভাগের পানির মজুতের পার্থক্য (আঞ্চলিক, প্রায় ৩০০ কিমি রেজোলিউশন, কূপের স্তর নয়): প্রবণতা, সর্বশেষ মাস, গত বছরের একই মাসের তুলনায় পরিবর্তন।",
    "Open alerts for Bangladesh or a division (severity, rule, value, threshold, basis).": "বাংলাদেশ বা কোনো বিভাগের খোলা সতর্কবার্তা (মাত্রা, নিয়ম, মান, সীমা, ভিত্তি)।",
    "Machine-learning prediction of the climatic water balance (P - ET0) 1, 3 or 6 months ahead with the 90% interval, the normal for that month and the model card.": "১, ৩ বা ৬ মাস আগের জলবায়ুগত পানির ভারসাম্যের (P - ET0) মেশিন-লার্নিং পূর্বাভাস, ৯০% সীমা, সেই মাসের স্বাভাবিক মান ও মডেল কার্ডসহ।",
    "FAO-56 irrigation estimate for a crop over the next 7 days using the stored forecast of a division's weather point.": "বিভাগের আবহাওয়া বিন্দুর সংরক্ষিত পূর্বাভাস দিয়ে আগামী ৭ দিনে কোনো ফসলের FAO-56 সেচের হিসাব।",
    "Evidence-based analysis of Bangladesh or one division from the Water Explorer: rainfall and temperature of the last 12 complete months vs the 1991-2020 normal, seasonal dryness, long-term trends with 95% intervals, the estimated scarcity risk and what drives it, national GRACE context, data coverage, source status and limitations. Every finding lists its values.": "Water Explorer থেকে বাংলাদেশ বা একটি বিভাগের প্রমাণভিত্তিক বিশ্লেষণ: গত ১২টি পূর্ণ মাসের বৃষ্টি ও তাপমাত্রা বনাম ১৯৯১-২০২০ স্বাভাবিক, মৌসুমি শুষ্কতা, ৯৫% সীমাসহ দীর্ঘমেয়াদি প্রবণতা, আনুমানিক পানি সংকটের ঝুঁকি ও তার কারণ, জাতীয় GRACE প্রেক্ষাপট, তথ্যের পরিসর, উৎসের অবস্থা ও সীমাবদ্ধতা। প্রতিটি ফলাফলের সাথে তার মান দেওয়া থাকে।",
    "All eight divisions and Bangladesh side by side: estimated scarcity risk with its stress and dryness classes, rainfall of the last 12 complete months vs normal, seasonal dryness class and current temperature.": "আটটি বিভাগ ও বাংলাদেশ পাশাপাশি: চাপ ও শুষ্কতার শ্রেণিসহ আনুমানিক পানি সংকটের ঝুঁকি, গত ১২টি পূর্ণ মাসের বৃষ্টি বনাম স্বাভাবিক, মৌসুমি শুষ্কতার শ্রেণি ও বর্তমান তাপমাত্রা।",
    "Compare two year ranges for Bangladesh or a division: mean annual rainfall, temperature and P - ET0 (complete years only, missing years listed) and the national GRACE mean anomaly.": "বাংলাদেশ বা কোনো বিভাগের দুটি সময়কালের তুলনা: গড় বার্ষিক বৃষ্টি, তাপমাত্রা ও P - ET0 (শুধু পূর্ণ বছর, বাদ পড়া বছরের তালিকাসহ) এবং জাতীয় GRACE গড় স্বাভাবিক থেকে পার্থক্য।",
    "Run the national what-if water-balance model with scenario levers (computes only, stores nothing). Returns baseline vs scenario.": "পরিস্থিতির লিভার দিয়ে জাতীয় \"কী হলে কী হবে\" পানি-ভারসাম্য মডেল চালায় (শুধু হিসাব করে, কিছু সংরক্ষণ করে না)। ভিত্তি বনাম পরিস্থিতি ফেরত দেয়।",
    "Search BlueSense's own documentation (Methods, Data sources, Model card, Limitations, Assumptions) for how something is calculated, which sources and assumptions are used, how the forecast model was trained and evaluated, and what BlueSense cannot do. Returns the best-matching sections with their document and section names. Not for current values: use the data tools for numbers.": "কোনো কিছু কীভাবে হিসাব হয়, কোন উৎস ও অনুমান ব্যবহার হয়, পূর্বাভাস মডেল কীভাবে প্রশিক্ষিত ও যাচাই করা হয়েছে এবং BlueSense কী পারে না — তা জানতে BlueSense-এর নিজস্ব ডকুমেন্টেশন (পদ্ধতি, তথ্যসূত্র, মডেল কার্ড, সীমাবদ্ধতা, অনুমান) খোঁজে। সবচেয়ে মিলে যাওয়া অংশগুলো ফেরত দেয়। বর্তমান মানের জন্য নয়: সংখ্যার জন্য তথ্যের টুল ব্যবহার করুন।",
    "trend below -0.5 cm/yr and its 95% CI excludes 0": "প্রবণতা বছরে -0.5 সেমির কম এবং এর ৯৫% সীমায় 0 নেই",
    "30-day rainfall at least 30% below the 1991-2020 mean for the same days; skipped when that mean is under 5 mm (dry season)":
        "৩০ দিনের বৃষ্টি একই দিনগুলোর ১৯৯১-২০২০ গড়ের চেয়ে অন্তত ৩০% কম; গড় ৫ মিমির কম হলে (শুষ্ক মৌসুম) বাদ দেওয়া হয়",
    "Not found.": "পাওয়া যায়নি।",
}

# (English pattern with {placeholders}, Bengali) — values are passed through app.i18n.term
TEMPLATES: list[tuple[str, str]] = [
    # alerts
    ("Bangladesh-wide storage anomaly trend is {t} cm/yr (95% CI {a} to {b}). Regional signal, not well depth.",
     "সারা বাংলাদেশে পানির মজুতের স্বাভাবিক থেকে পার্থক্যের প্রবণতা বছরে {t} সেমি (৯৫% সীমা {a} থেকে {b})। এটি আঞ্চলিক সংকেত, কূপের গভীরতা নয়।"),
    ("Dry-season (Dec-Apr) stress ratio is {p}% of usable supply.", "শুষ্ক মৌসুমে (ডিসেম্বর-এপ্রিল) পানির চাহিদা ব্যবহারযোগ্য পানির {p}%-এর সমান।"),
    ("Rainfall {a} to {b} was {x} mm vs a 1991-2020 normal of {n} mm ({p}%).",
     "{a} থেকে {b} পর্যন্ত বৃষ্টি হয়েছে {x} মিমি, যেখানে ১৯৯১-২০২০ সালের স্বাভাবিক {n} মিমি ({p}%)।"),
    ("Bangladesh-wide TWS anomaly trend {t} cm/yr (95% CI {a} to {b}) through {m}. Regional (~300 km) total water storage, not a groundwater level.",
     "{m} পর্যন্ত সারা বাংলাদেশে TWS স্বাভাবিক থেকে পার্থক্যের প্রবণতা বছরে {t} সেমি (৯৫% সীমা {a} থেকে {b})। এটি আঞ্চলিক (~৩০০ কিমি) মোট পানির মজুত, ভূগর্ভস্থ পানির স্তর নয়।"),
    ("P - ET0 for {a} to {b} was {x} mm (z = {z}, {cls:c}) against the 1991-2020 distribution for the same months.",
     "{a} থেকে {b} পর্যন্ত বৃষ্টি থেকে বাষ্পীভবন বাদ দিলে পানির ভারসাম্য (P - ET0) ছিল {x} মিমি (z = {z}, {cls}), একই মাসগুলোর ১৯৯১-২০২০ সালের তুলনায়।"),
    ("Rainfall {a} to {b} was {x} mm against a 1991-2020 mean of {n} mm ({p}%) at the division's representative point.",
     "বিভাগের প্রতিনিধি বিন্দুতে {a} থেকে {b} পর্যন্ত বৃষ্টি হয়েছে {x} মিমি, যেখানে ১৯৯১-২০২০ সালের গড় {n} মিমি ({p}%)।"),
    ("Predicted climatic water balance for {m} is {x} mm (z = {z}).", "{m}-এর জন্য পূর্বাভাসিত জলবায়ুগত পানির ভারসাম্য {x} মিমি (z = {z})।"),
    ("{x} MCM ({p}%) of dry-season demand is not met.", "শুষ্ক মৌসুমের চাহিদার {x} MCM ({p}%) পূরণ হচ্ছে না।"),
    ("Distribution loss rate is {p}% of conveyed piped volume.", "পাইপে পাঠানো পানির {p}% সরবরাহের পথে অপচয় হচ্ছে।"),
    ("Assumption (parameters.yaml {k}): {rest}", "অনুমান (parameters.yaml {k}): {rest}"),
    # dashboard insights
    ("{n:n} open alerts: {parts} (rule engine; see Recent alerts).", "{n}টি খোলা সতর্কবার্তা: {parts} (নিয়মভিত্তিক; সাম্প্রতিক সতর্কবার্তা দেখুন)।"),
    ("{n:n} open alert: {parts} (rule engine; see Recent alerts).", "{n}টি খোলা সতর্কবার্তা: {parts} (নিয়মভিত্তিক; সাম্প্রতিক সতর্কবার্তা দেখুন)।"),
    ("{n:n} {sev:w}", "{n}টি {sev}"),
    ("{v}, {n:n} month(s) ago", "{v}, {n} মাস আগে"), ("{v}, latest month", "{v}, সর্বশেষ মাস"),
    ("{v}, {n:n}-month mean", "{v}, {n} মাসের গড়"),
    ("Over the three months to {m}, {k} of {n} divisions were moderately dry or drier (P − ET0 against 1991–2020, SPI classes); driest: {name} (z = {z}).",
     "{m} পর্যন্ত গত তিন মাসে {n}টি বিভাগের মধ্যে {k}টি স্বাভাবিকের চেয়ে শুষ্ক ছিল (মাঝারি বা তার বেশি; ১৯৯১–২০২০ সালের তুলনায় P − ET0, SPI শ্রেণি); সবচেয়ে শুষ্ক: {name} (z = {z})।"),
    ("Over the three months to {m}, P − ET0 in {name} was z = {z} against 1991–2020 — '{cls:c}' (SPI classes).",
     "{m} পর্যন্ত তিন মাসে {name}-এ P − ET0 ছিল z = {z} (১৯৯১–২০২০ সালের তুলনায়) — '{cls}' (SPI শ্রেণি)।"),
    ("Rainfall in the 30 days to {d} was {p}% below the 1991–2020 mean nationally (area-weighted mean of the eight points) — '{cls:c}' (IMD categories).",
     "{d} পর্যন্ত ৩০ দিনে সারা দেশে বৃষ্টি ১৯৯১–২০২০ সালের গড়ের চেয়ে {p}% কম হয়েছে (আটটি বিন্দুর এলাকাভিত্তিক গড়) — '{cls}' (IMD শ্রেণি)।"),
    ("Rainfall in the 30 days to {d} was {p}% above the 1991–2020 mean nationally (area-weighted mean of the eight points) — '{cls:c}' (IMD categories).",
     "{d} পর্যন্ত ৩০ দিনে সারা দেশে বৃষ্টি ১৯৯১–২০২০ সালের গড়ের চেয়ে {p}% বেশি হয়েছে (আটটি বিন্দুর এলাকাভিত্তিক গড়) — '{cls}' (IMD শ্রেণি)।"),
    ("Rainfall in the 30 days to {d} was {p}% below the 1991–2020 mean in {name} — '{cls:c}' (IMD categories).",
     "{d} পর্যন্ত ৩০ দিনে {name}-এ বৃষ্টি ১৯৯১–২০২০ সালের গড়ের চেয়ে {p}% কম হয়েছে — '{cls}' (IMD শ্রেণি)।"),
    ("Rainfall in the 30 days to {d} was {p}% above the 1991–2020 mean in {name} — '{cls:c}' (IMD categories).",
     "{d} পর্যন্ত ৩০ দিনে {name}-এ বৃষ্টি ১৯৯১–২০২০ সালের গড়ের চেয়ে {p}% বেশি হয়েছে — '{cls}' (IMD শ্রেণি)।"),
    ("Range across divisions: {a} {pa}% to {b} {pb}%.", "বিভাগগুলোর মধ্যে পরিসর: {a} {pa}% থেকে {b} {pb}%।"),
    ("Total water storage anomaly was {x} cm in {m}, {d} cm {hl} than {m2}; long-term trend {t} cm/yr (regional ~300 km signal, not a groundwater level).",
     "{m}-এ মোট পানির মজুতের স্বাভাবিক থেকে পার্থক্য ছিল {x} সেমি, {m2}-এর চেয়ে {d} সেমি {hl}; দীর্ঘমেয়াদি প্রবণতা বছরে {t} সেমি (আঞ্চলিক ~৩০০ কিমি সংকেত, ভূগর্ভস্থ পানির স্তর নয়)।"),
    ("Water stress (SDG 6.4.2) is {p}% — '{cls:c}' in the FAO classes — reference year {y} (AQUASTAT symbol {s}).",
     "পানির চাপ (SDG 6.4.2) {p}% — FAO শ্রেণিতে '{cls}' — রেফারেন্স বছর {y} (AQUASTAT প্রতীক {s})।"),
    ("This is a national statistic.", "এটি একটি জাতীয় পরিসংখ্যান।"),
    ("Forecast for the next 7 days (to {d}): P − ET0 of {x} mm nationally (weather-model forecast).",
     "আগামী ৭ দিনের পূর্বাভাস ({d} পর্যন্ত): সারা দেশে P − ET0 {x} মিমি (আবহাওয়া-মডেলের পূর্বাভাস)।"),
    ("Forecast for the next 7 days (to {d}): P − ET0 of {x} mm in {name} (weather-model forecast).",
     "আগামী ৭ দিনের পূর্বাভাস ({d} পর্যন্ত): {name}-এ P − ET0 {x} মিমি (আবহাওয়া-মডেলের পূর্বাভাস)।"),
    ("Reference year {a} vs {b}", "রেফারেন্স বছর {a} বনাম {b}"),
    ("vs reference year {y}", "রেফারেন্স বছর {y}-এর তুলনায়"),
    ("Latest genuine AQUASTAT reference year is {y}; later AQUASTAT years are imputed and not used.",
     "AQUASTAT-এর সর্বশেষ আসল রেফারেন্স বছর {y}; পরের বছরগুলো অনুমানে পূরণ করা, তাই ব্যবহার করা হয়নি।"),
    ("Assumption: irrigation efficiency rises from {a} to {b}.", "অনুমান: সেচ দক্ষতা {a} থেকে বেড়ে {b} হয়।"),
    ("AQUASTAT symbol {s}", "AQUASTAT প্রতীক {s}"),
    ("AQUASTAT value from {a:n}, carried forward to {b:n}.", "AQUASTAT-এর {a} সালের মান, {b} পর্যন্ত ধরে রাখা হয়েছে।"),
    ("{a:d} to {b:d} (division mean)", "{a} থেকে {b} (বিভাগের গড়)"),
    # explorer findings
    ("OLS over {n:n} complete years", "{n}টি পূর্ণ বছরের OLS"),
    ("Annual mean temperature {dir} by about {x} °C per decade over {p} (95% interval {a} to {b}).",
     "{p} সময়ে বার্ষিক গড় তাপমাত্রা প্রতি দশকে প্রায় {x} °C {dir} (৯৫% সীমা {a} থেকে {b})।"),
    ("Annual rainfall {dir} by about {x} mm per decade over {p} (95% interval {a} to {b}).",
     "{p} সময়ে বার্ষিক বৃষ্টি প্রতি দশকে প্রায় {x} মিমি {dir} (৯৫% সীমা {a} থেকে {b})।"),
    ("Annual mean temperature shows no clear linear trend over {p} ({x}; the 95% interval includes zero).",
     "{p} সময়ে বার্ষিক গড় তাপমাত্রায় স্পষ্ট কোনো প্রবণতা নেই ({x}; ৯৫% সীমার মধ্যে শূন্য আছে)।"),
    ("Annual rainfall shows no clear linear trend over {p} ({x}; the 95% interval includes zero).",
     "{p} সময়ে বার্ষিক বৃষ্টিতে স্পষ্ট কোনো প্রবণতা নেই ({x}; ৯৫% সীমার মধ্যে শূন্য আছে)।"),
    ("Bangladesh-wide terrestrial water storage was {x} cm in {m} relative to the 2004–2009 mean; the long-term trend is {t} cm/yr.",
     "{m}-এ সারা বাংলাদেশে স্থলভাগের পানির মজুত ২০০৪–২০০৯ সালের গড়ের তুলনায় {x} সেমি ছিল; দীর্ঘমেয়াদি প্রবণতা বছরে {t} সেমি।"),
    ("Bangladesh-wide terrestrial water storage was {x} cm in {m} relative to the 2004–2009 mean.",
     "{m}-এ সারা বাংলাদেশে স্থলভাগের পানির মজুত ২০০৪–২০০৯ সালের গড়ের তুলনায় {x} সেমি ছিল।"),
    ("Estimated scarcity risk is {lvl:r}, set by the dry-season stress class ({s:r}).",
     "আনুমানিক পানি সংকটের ঝুঁকি {lvl}, যা শুষ্ক মৌসুমের চাপের শ্রেণি ({s}) থেকে এসেছে।"),
    ("Estimated scarcity risk is {lvl:r}, set by the predicted dryness class ({d:c}).",
     "আনুমানিক পানি সংকটের ঝুঁকি {lvl}, যা পূর্বাভাসিত শুষ্কতার শ্রেণি ({d}) থেকে এসেছে।"),
    ("Estimated scarcity risk is {lvl:r}, set equally by stress ({s:r}) and dryness ({d:c}).",
     "আনুমানিক পানি সংকটের ঝুঁকি {lvl}, যা চাপ ({s}) ও শুষ্কতা ({d}) দুটো থেকেই সমানভাবে এসেছে।"),
    ("Mean temperature over the same 12 months was {x} °C, {word} the 1991–2020 normal ({d} °C).",
     "একই ১২ মাসে গড় তাপমাত্রা ছিল {x} °C, যা ১৯৯১–২০২০ সালের স্বাভাবিকের {word} ({d} °C)।"),
    ("Rainfall over the last 12 complete months ({a} to {b}) was {p} below the 1991–2020 normal for the same months.",
     "গত ১২টি পূর্ণ মাসে ({a} থেকে {b}) বৃষ্টি একই মাসগুলোর ১৯৯১–২০২০ সালের স্বাভাবিকের চেয়ে {p} কম হয়েছে।"),
    ("Rainfall over the last 12 complete months ({a} to {b}) was {p} above the 1991–2020 normal for the same months.",
     "গত ১২টি পূর্ণ মাসে ({a} থেকে {b}) বৃষ্টি একই মাসগুলোর ১৯৯১–২০২০ সালের স্বাভাবিকের চেয়ে {p} বেশি হয়েছে।"),
    ("Rainfall over the last 12 complete months ({a} to {b}) was within 10% of the 1991–2020 normal ({p}).",
     "গত ১২টি পূর্ণ মাসে ({a} থেকে {b}) বৃষ্টি ১৯৯১–২০২০ সালের স্বাভাবিকের ১০%-এর মধ্যে ছিল ({p})।"),
    ("Seasonal dryness (3-month P − ET0 z-score) is {z}: {cls:c} (SPI classes).", "মৌসুমি শুষ্কতা (৩ মাসের P − ET0 z-স্কোর) {z}: {cls} (SPI শ্রেণি)।"),
    ("The estimated risk is {lvl:r}: check the engine's dry-season demand and supply assumptions in Water Budget and What-if, since the estimate depends on them.",
     "আনুমানিক ঝুঁকি {lvl}: Water Budget ও What-if-এ ইঞ্জিনের শুষ্ক মৌসুমের চাহিদা ও সরবরাহের অনুমানগুলো দেখুন, কারণ এই অনুমান সেগুলোর ওপর নির্ভর করে।"),
    ("{name}: estimated scarcity risk {lvl:r}.", "{name}: আনুমানিক পানি সংকটের ঝুঁকি {lvl}।"),
    ("Evidence-based analysis for {name} ({level}); every finding lists its values.",
     "{name}-এর জন্য প্রমাণভিত্তিক বিশ্লেষণ ({level}); প্রতিটি ফলাফলের সাথে তার মান দেওয়া আছে।"),
    ("{a:d} to {b:d}", "{a} থেকে {b}"),
    # predictions
    ("For {name}, the {model} model forecasts a climatic water balance of {x} mm for {m} (90% interval {a} to {b} mm), against a training-period normal of {n} mm (z = {z}, {cls:c}).",
     "{name}-এর জন্য {model} মডেল {m}-এ জলবায়ুগত পানির ভারসাম্য {x} মিমি পূর্বাভাস দিচ্ছে (৯০% সীমা {a} থেকে {b} মিমি), যেখানে প্রশিক্ষণ-সময়ের স্বাভাবিক {n} মিমি (z = {z}, {cls})।"),
    ("For {name}, the {model} model simulates a climatic water balance of {x} mm for {m} (90% interval {a} to {b} mm), against a training-period normal of {n} mm (z = {z}, {cls:c}).",
     "{name}-এর জন্য {model} মডেল {m}-এ জলবায়ুগত পানির ভারসাম্য {x} মিমি সিমুলেট করছে (৯০% সীমা {a} থেকে {b} মিমি), যেখানে প্রশিক্ষণ-সময়ের স্বাভাবিক {n} মিমি (z = {z}, {cls})।"),
    ("With a dry-season stress ratio of {p}% ({s:r}), the combined scarcity risk is {lvl:r}.",
     "শুষ্ক মৌসুমের চাপের অনুপাত {p}% ({s}) ধরে সম্মিলিত পানি সংকটের ঝুঁকি {lvl}।"),
    # what-if
    ("Baseline for {name}: no scenario changes applied.", "{name}-এর ভিত্তি অবস্থা: কোনো পরিস্থিতি পরিবর্তন প্রয়োগ করা হয়নি।"),
    ("Scenario for {name} ({parts}): dry-season supply changes from {a} to {b} MCM and consumptive demand from {c} to {d} MCM.",
     "{name}-এর পরিস্থিতি ({parts}): শুষ্ক মৌসুমের সরবরাহ {a} থেকে {b} MCM এবং ভোগের চাহিদা {c} থেকে {d} MCM হয়।"),
    ("Dry-season unmet demand moves from {a} to {b} MCM and the stress ratio from {c}% to {d}%.",
     "শুষ্ক মৌসুমের অপূর্ণ চাহিদা {a} থেকে {b} MCM এবং চাপের অনুপাত {c}% থেকে {d}% হয়।"),
    ("Scarcity risk: {a:r} -> {b:r}.", "পানি সংকটের ঝুঁকি: {a} -> {b}।"),
    ("All results are Simulated.", "সব ফলাফল সিমুলেশন।"),
    # irrigation
    ("Next irrigation around {d}: apply about {x} mm gross ({v} m³ for {a} ha).",
     "পরের সেচ আনুমানিক {d}-এ: মোট প্রায় {x} মিমি পানি দিন ({a} হেক্টরে {v} m³)।"),
    ("Recent conditions at {name} are dry ({vals}).", "{name}-এ সাম্প্রতিক অবস্থা শুষ্ক ({vals})।"),
    ("The model soil moisture may overstate field moisture: check the field before relying on the date above.",
     "মডেলের মাটির আর্দ্রতা মাঠের আসল আর্দ্রতার চেয়ে বেশি দেখাতে পারে: ওপরের তারিখে ভরসা করার আগে মাঠ দেখে নিন।"),
    ("The default {crop} season is not active today, so sowing/transplanting today ({d}) was assumed.",
     "আজ {crop}-এর স্বাভাবিক মৌসুম চলছে না, তাই আজ ({d}) বপন/রোপণ ধরে নেওয়া হয়েছে।"),
    ("Enter your actual planting date for a better estimate.", "আরও ভালো হিসাবের জন্য আপনার আসল রোপণের তারিখ দিন।"),
    ("The crop is outside its season for the selected dates ({stage}); no irrigation is estimated.",
     "বাছাই করা তারিখে ফসলটির মৌসুম নয় ({stage}); তাই সেচের হিসাব করা হয়নি।"),
    ("Adjust the planting date or stage.", "রোপণের তারিখ বা পর্যায় বদলে দেখুন।"),
    ("No irrigation trigger reached between {a} and {b} given forecast rainfall; re-check as the forecast updates.",
     "পূর্বাভাসের বৃষ্টি ধরে {a} থেকে {b}-এর মধ্যে সেচ দেওয়ার দরকার হয়নি; পূর্বাভাস হালনাগাদ হলে আবার দেখুন।"),
    ("The requirement includes about {x} mm of land-preparation water (puddling and initial flooding) needed at transplanting, about {v} m³ gross for {a} ha.",
     "এই প্রয়োজনের মধ্যে রোপণের সময় জমি তৈরির (কাদা করা ও প্রথম ভেজানো) প্রায় {x} মিমি পানি ধরা আছে, {a} হেক্টরে মোট প্রায় {v} m³।"),
    ("Use Alternate Wetting and Drying (AWD): re-flood to ~5 cm when the field water level falls 15 cm below the surface.",
     "পর্যায়ক্রমে ভেজানো ও শুকানো (AWD) পদ্ধতি ব্যবহার করুন: মাঠের পানির স্তর মাটির ১৫ সেমি নিচে নামলে আবার ~৫ সেমি পানি দিন।"),
    ("At an assumed {s} saving this period's gross need would fall by about {v} m³ (assumption — verify locally).",
     "ধরে নেওয়া {s} সাশ্রয়ে এই সময়ের মোট প্রয়োজন প্রায় {v} m³ কমবে (অনুমান — স্থানীয়ভাবে যাচাই করুন)।"),
    ("Raising irrigation efficiency from {a} to 0.75 (e.g. lined channels, buried pipes) would cut this period's gross requirement from {b} to {c} mm.",
     "সেচ দক্ষতা {a} থেকে ০.৭৫-এ বাড়ালে (যেমন পাকা নালা, মাটির নিচের পাইপ) এই সময়ের মোট প্রয়োজন {b} থেকে কমে {c} মিমি হবে।"),
    ("The forecast has no complete ET0/rainfall for {days}; the estimate covers {a} to {b} only (missing days are never assumed to be dry).",
     "{days}-এর জন্য পূর্বাভাসে পূর্ণ ET0/বৃষ্টির তথ্য নেই; হিসাব শুধু {a} থেকে {b} পর্যন্ত (বাদ পড়া দিনকে কখনো শুকনো ধরা হয় না)।"),
    ("The stored forecast ends before today, so its own window from {d} is evaluated (retrieved {age}).",
     "সংরক্ষিত পূর্বাভাস আজকের আগেই শেষ, তাই {d} থেকে তার নিজের সময়টুকু হিসাব করা হয়েছে (সংগ্রহ {age})।"),
    ("Refresh the weather data for a current estimate.", "বর্তমান হিসাবের জন্য আবহাওয়ার তথ্য হালনাগাদ করুন।"),
    ("{a:d} to {b:d} ({n:n} days)", "{a} থেকে {b} ({n} দিন)"),
    ("{x} mm forecast, {y} mm effective (USDA-SCS method scaled to the period)", "পূর্বাভাসে {x} মিমি, কার্যকর {y} মিমি (সময় অনুযায়ী USDA-SCS পদ্ধতি)"),
    ("{x} m³/m³ model estimate -> starting depletion {d} mm", "{x} m³/m³ মডেলের অনুমান -> শুরুতে ঘাটতি {d} মিমি"),
    ("unavailable -> {basis}", "পাওয়া যায়নি -> {basis}"),
    ("{d:d} (assumed today: season not active)", "{d} (আজ ধরে নেওয়া: মৌসুম চলছে না)"),
    ("{d:d} (entered)", "{d} (আপনার দেওয়া)"), ("{d:d} (default)", "{d} (ডিফল্ট)"), ("{d:d} (assumed today)", "{d} (আজ ধরে নেওয়া)"),
    ("{x} mm/day mean, {a} to {b}", "দিনে গড় {x} মিমি, {a} থেকে {b}"),
    ("Kc {k} today ({stage}, day {n})", "আজ Kc {k} ({stage}, {n}তম দিন)"),
    ("{soil}: TAW {a} mm, RAW {b} mm", "{soil}: TAW {a} মিমি, RAW {b} মিমি"),
    ("{name} representative point (one of eight divisional points)", "{name}-এর প্রতিনিধি বিন্দু (আটটি বিভাগীয় বিন্দুর একটি)"),
    ("{x:v} ({cls:c}), national", "{x} ({cls}), জাতীয়"),
    ("{x:v} ({cls:c})", "{x} ({cls})"),
    # API errors
    ("Copilot limit: {n:n} questions per minute. Please wait a moment.", "Copilot-এর সীমা: মিনিটে {n}টি প্রশ্ন। একটু অপেক্ষা করুন।"),
    ("You have reached today's Copilot limit of {n:n} questions. It resets at {t}.", "আজকের Copilot সীমা {n}টি প্রশ্ন পূর্ণ হয়েছে। এটি আবার শুরু হবে {t}।"),
    ("The Copilot has reached today's site-wide limit, which protects the free AI quota. It resets at {t}.", "বিনামূল্যের AI কোটা রক্ষায় আজ পুরো সাইটের Copilot সীমা পূর্ণ হয়েছে। এটি আবার শুরু হবে {t}।"),
    ("The Copilot is answering other questions. Try again in a few seconds.", "Copilot এখন অন্য প্রশ্নের উত্তর দিচ্ছে। কয়েক সেকেন্ড পর আবার চেষ্টা করুন।"),
    ("Unknown crop '{c}'. Options: {o}", "অজানা ফসল '{c}'। বিকল্প: {o}"),
    ("Unknown soil '{c}'. Options: {o}", "অজানা মাটি '{c}'। বিকল্প: {o}"),
    ("Unknown region '{r}'. See GET /api/regions.", "অজানা অঞ্চল '{r}'। GET /api/regions দেখুন।"),
    ("Invalid request — {m}", "অনুরোধটি সঠিক নয় — {m}"),
    ("Invalid scenario parameters — {m}", "পরিস্থিতির মান সঠিক নয় — {m}"),
    ("Not found: {x}", "পাওয়া যায়নি: {x}"),
    ("Alert {a} does not exist.", "সতর্কবার্তা {a} নেই।"),
    ("A refresh ran recently; try again in {n} minutes.", "কিছুক্ষণ আগেই হালনাগাদ হয়েছে; {n} মিনিট পর আবার চেষ্টা করুন।"),
    ("allocation shares must add up to 100 % (now {x} %)", "বণ্টনের অংশগুলোর যোগফল ১০০ % হতে হবে (এখন {x} %)"),
    # field-level validation messages ("rainfallChangePct: ..."): keep the field name, translate the message
    ("{f:w}: {msg}", "{f}: {msg}"),
]
