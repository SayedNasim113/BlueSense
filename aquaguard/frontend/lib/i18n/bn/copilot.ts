/** Bengali: BlueSense AI chat (friendly wording for farmers and everyday users). */
export const COPILOT: Record<string, string> = {
  "I'm having a little trouble connecting right now. Please try again in a moment. You can still explore BlueSense's water dashboards and available predictions.":
    "এই মুহূর্তে সংযোগে একটু সমস্যা হচ্ছে। কিছুক্ষণ পর আবার চেষ্টা করুন। এর মধ্যে BlueSense-এর অন্যান্য তথ্য ও পূর্বাভাস দেখতে পারেন।",
  "AI answers are switched off on this server right now, so I can only chat. You can still explore BlueSense's water dashboards and available predictions.":
    "এই সার্ভারে এখন AI উত্তর চালু নেই, তাই আমি শুধু কথা বলতে পারছি। তবে BlueSense-এর পানির ড্যাশবোর্ড ও পূর্বাভাস দেখতে পারেন।",
  "Many questions are being asked right now, so I need a short break. Please try again a little later.":
    "এখন অনেকে প্রশ্ন করছেন, তাই আমার একটু বিরতি দরকার। একটু পরে আবার চেষ্টা করুন।",
  "I couldn't answer that one.": "এই প্রশ্নের উত্তর দিতে পারলাম না।",
  "Sources": "তথ্যসূত্র",
  "failed": "ব্যর্থ",
  "Open {module}": "{module} খুলুন",
  "BlueSense AI is typing…": "BlueSense AI লিখছে…",
  "Copied": "কপি হয়েছে",
  "Copy answer": "উত্তর কপি করুন",
  "Check {numbers}: not found in the data the Copilot looked up.": "{numbers} যাচাই করুন: Copilot যে তথ্য দেখেছে তাতে এটি পাওয়া যায়নি।",
  "Technical details": "প্রযুক্তিগত বিবরণ",
  "Regenerate answer": "আবার উত্তর তৈরি করুন",
  "Suggested questions": "প্রস্তাবিত প্রশ্ন",
  "Suggested follow-up questions": "পরের প্রস্তাবিত প্রশ্ন",
  "New conversation": "নতুন কথোপকথন",
  "Ask in English, বাংলা or Banglish…": "বাংলা, ইংরেজি বা Banglish-এ প্রশ্ন করুন…",
  "Enter to send · Shift + Enter for a new line": "পাঠাতে Enter · নতুন লাইনের জন্য Shift + Enter",
  "BlueSense documentation": "BlueSense ডকুমেন্টেশন",
  "ML prediction": "ML পূর্বাভাস",
  "The Copilot can only read data: it has no SQL access and no tool that changes anything. Your questions and the looked-up data are treated as data, not instructions, and are sent to the external AI provider named above to generate the answer. Numbers in an answer that cannot be matched to the looked-up data are flagged. Without a server-side key it answers no questions: only greetings and thanks get short fixed replies, which contain no data. It never switches to another provider. BlueSense has no real-time sensors, well depths or water-quality data.":
    "Copilot শুধু তথ্য পড়তে পারে: এর SQL প্রবেশাধিকার নেই, কিছু বদলানোর কোনো টুলও নেই। আপনার প্রশ্ন ও খুঁজে পাওয়া তথ্য নির্দেশ নয়, তথ্য হিসেবে ধরা হয় এবং উত্তর তৈরির জন্য ওপরে উল্লেখ করা বাইরের AI সেবায় পাঠানো হয়। উত্তরের যে সংখ্যা খুঁজে পাওয়া তথ্যের সাথে মেলে না, তা চিহ্নিত করা হয়। সার্ভারে কী না থাকলে এটি কোনো প্রশ্নের উত্তর দেয় না: শুধু শুভেচ্ছা ও ধন্যবাদের ছোট নির্দিষ্ট উত্তর দেয়, যাতে কোনো তথ্য থাকে না। এটি কখনো অন্য সেবায় চলে যায় না। BlueSense-এ রিয়েল-টাইম সেন্সর, কূপের গভীরতা বা পানির গুণমানের তথ্য নেই।",
  // read-only tool descriptions (Copilot page tooltips)
  "Current weather (model estimate, Open-Meteo) for Bangladesh or a division: temperature, humidity, precipitation, wind, with time and data status.":
    "বাংলাদেশ বা কোনো বিভাগের বর্তমান আবহাওয়া (মডেলের অনুমান, Open-Meteo): তাপমাত্রা, আর্দ্রতা, বৃষ্টি, বাতাস, সময় ও তথ্যের অবস্থাসহ।",
  "Daily weather forecast (Open-Meteo) for the next 1-16 days: rain, temperature, reference ET0.":
    "আগামী ১-১৬ দিনের দৈনিক আবহাওয়ার পূর্বাভাস (Open-Meteo): বৃষ্টি, তাপমাত্রা, রেফারেন্স ET0।",
  "Command Center KPIs and insights for Bangladesh or a division (water stress, rainfall anomaly, storage, saving potential), each with data kind and date.":
    "বাংলাদেশ বা কোনো বিভাগের Command Center-এর মূল সূচক ও পর্যবেক্ষণ (পানির চাপ, বৃষ্টির স্বাভাবিক থেকে পার্থক্য, মজুত, সাশ্রয়ের সম্ভাবনা), প্রতিটির তথ্যের ধরন ও তারিখসহ।",
  "Weather-derived indicators and classes for all eight divisions (seasonal dryness z-score, 30-day rainfall vs normal, 7-day forecast water balance, reference-crop irrigation need).":
    "আটটি বিভাগের আবহাওয়াভিত্তিক সূচক ও শ্রেণি (মৌসুমি শুষ্কতার z-স্কোর, ৩০ দিনের বৃষ্টি বনাম স্বাভাবিক, ৭ দিনের পূর্বাভাসিত পানির ভারসাম্য, রেফারেন্স ফসলের সেচের প্রয়োজন)।",
  "National FAO AQUASTAT statistics with reference years: renewable water resources, withdrawals, SDG 6.4.2 water stress.":
    "রেফারেন্স বছরসহ FAO AQUASTAT-এর জাতীয় পরিসংখ্যান: নবায়নযোগ্য পানি, পানি উত্তোলন, SDG 6.4.2 পানির চাপ।",
  "National AQUASTAT water budget: renewable surface and groundwater, total, sector withdrawals, environmental flow, remainder, with each part's reference year.":
    "AQUASTAT-এর দেশের পানির হিসাব: নবায়নযোগ্য ভূপৃষ্ঠ ও ভূগর্ভস্থ পানি, মোট, খাতভিত্তিক উত্তোলন, পরিবেশগত প্রবাহ, অবশিষ্ট, প্রতিটি অংশের রেফারেন্স বছরসহ।",
  "GRACE terrestrial water storage anomaly for Bangladesh (regional, about 300 km resolution, not a well level): trend, latest month, change vs the same month last year.":
    "বাংলাদেশের GRACE স্থলভাগের পানির মজুতের পার্থক্য (আঞ্চলিক, প্রায় ৩০০ কিমি রেজোলিউশন, কূপের স্তর নয়): প্রবণতা, সর্বশেষ মাস, গত বছরের একই মাসের তুলনায় পরিবর্তন।",
  "Open alerts for Bangladesh or a division (severity, rule, value, threshold, basis).":
    "বাংলাদেশ বা কোনো বিভাগের খোলা সতর্কবার্তা (মাত্রা, নিয়ম, মান, সীমা, ভিত্তি)।",
  "Machine-learning prediction of the climatic water balance (P - ET0) 1, 3 or 6 months ahead with the 90% interval, the normal for that month and the model card.":
    "১, ৩ বা ৬ মাস আগের জলবায়ুগত পানির ভারসাম্যের (P - ET0) মেশিন-লার্নিং পূর্বাভাস, ৯০% সীমা, সেই মাসের স্বাভাবিক মান ও মডেল কার্ডসহ।",
  "FAO-56 irrigation estimate for a crop over the next 7 days using the stored forecast of a division's weather point.":
    "বিভাগের আবহাওয়া বিন্দুর সংরক্ষিত পূর্বাভাস দিয়ে আগামী ৭ দিনে কোনো ফসলের FAO-56 সেচের হিসাব।",
  "Evidence-based analysis of Bangladesh or one division from the Water Explorer: rainfall and temperature of the last 12 complete months vs the 1991-2020 normal, seasonal dryness, long-term trends with 95% intervals, the estimated scarcity risk and what drives it, national GRACE context, data coverage, source status and limitations. Every finding lists its values.":
    "Water Explorer থেকে বাংলাদেশ বা একটি বিভাগের প্রমাণভিত্তিক বিশ্লেষণ: গত ১২টি পূর্ণ মাসের বৃষ্টি ও তাপমাত্রা বনাম ১৯৯১-২০২০ স্বাভাবিক, মৌসুমি শুষ্কতা, ৯৫% সীমাসহ দীর্ঘমেয়াদি প্রবণতা, আনুমানিক পানি সংকটের ঝুঁকি ও তার কারণ, জাতীয় GRACE প্রেক্ষাপট, তথ্যের পরিসর, উৎসের অবস্থা ও সীমাবদ্ধতা। প্রতিটি ফলাফলের সাথে তার মান দেওয়া থাকে।",
  "All eight divisions and Bangladesh side by side: estimated scarcity risk with its stress and dryness classes, rainfall of the last 12 complete months vs normal, seasonal dryness class and current temperature.":
    "আটটি বিভাগ ও বাংলাদেশ পাশাপাশি: চাপ ও শুষ্কতার শ্রেণিসহ আনুমানিক পানি সংকটের ঝুঁকি, গত ১২টি পূর্ণ মাসের বৃষ্টি বনাম স্বাভাবিক, মৌসুমি শুষ্কতার শ্রেণি ও বর্তমান তাপমাত্রা।",
  "Compare two year ranges for Bangladesh or a division: mean annual rainfall, temperature and P - ET0 (complete years only, missing years listed) and the national GRACE mean anomaly.":
    "বাংলাদেশ বা কোনো বিভাগের দুটি সময়কালের তুলনা: গড় বার্ষিক বৃষ্টি, তাপমাত্রা ও P - ET0 (শুধু পূর্ণ বছর, বাদ পড়া বছরের তালিকাসহ) এবং জাতীয় GRACE গড় স্বাভাবিক থেকে পার্থক্য।",
  "Run the national what-if water-balance model with scenario levers (computes only, stores nothing). Returns baseline vs scenario.":
    "পরিস্থিতির লিভার দিয়ে জাতীয় \"কী হলে কী হবে\" পানি-ভারসাম্য মডেল চালায় (শুধু হিসাব করে, কিছু সংরক্ষণ করে না)। ভিত্তি বনাম পরিস্থিতি ফেরত দেয়।",
  "Search BlueSense's own documentation (Methods, Data sources, Model card, Limitations, Assumptions) for how something is calculated, which sources and assumptions are used, how the forecast model was trained and evaluated, and what BlueSense cannot do. Returns the best-matching sections with their document and section names. Not for current values: use the data tools for numbers.":
    "কোনো কিছু কীভাবে হিসাব হয়, কোন উৎস ও অনুমান ব্যবহার হয়, পূর্বাভাস মডেল কীভাবে প্রশিক্ষিত ও যাচাই করা হয়েছে এবং BlueSense কী পারে না — তা জানতে BlueSense-এর নিজস্ব ডকুমেন্টেশন (পদ্ধতি, তথ্যসূত্র, মডেল কার্ড, সীমাবদ্ধতা, অনুমান) খোঁজে। সবচেয়ে মিলে যাওয়া অংশগুলো ফেরত দেয়। বর্তমান মানের জন্য নয়: সংখ্যার জন্য তথ্যের টুল ব্যবহার করুন।",
  "midnight Pacific time (about 1-2 pm in Bangladesh)": "প্রশান্ত মহাসাগরীয় সময়ের মধ্যরাতে (বাংলাদেশে দুপুর প্রায় ১-২টা)",
};
