import streamlit as st
from datetime import datetime, timedelta

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Jeeyars – Facebook & Instagram Ads",
    page_icon="📢",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
#  TRANSLATIONS
# ─────────────────────────────────────────────
TRANSLATIONS = {
    "en": {
        "lang_label": "🌐 Language",
        "nav_cta": "🚀 Book Free Consultation",
        "badge": "Facebook & Instagram Ads Expert – Pakistan",
        "hero_h1": "7 Days\nReal Results\nGuarantee",
        "hero_sub": "Take your business to the next level with Meta Ads — Only **Rs. 3,730** for a powerful 1-week campaign!",
        "stat1": "Happy Clients", "stat2": "Avg. ROAS", "stat3": "Days Results",
        "hero_cta1": "📅 Book Appointment →", "hero_cta2": "See Results",
        "p1label": "Service Cost", "p2label": "Ad Budget (300/day)", "p3label": "Tax",
        "total_label": "Total – 1 Week",
        "why_tag": "Why Jeeyars?", "why_h2": "We Run Only **Effective Ads**",
        "why_sub": "We don't just build campaigns — we design targeted strategies that bring real leads and sales for your business.",
        "w1t": "🎯 Targeted Audience", "w1p": "We precisely target your ideal customers — age, location, interests, behavior all considered.",
        "w2t": "📊 Daily Reporting", "w2p": "Daily WhatsApp updates on campaign performance — clicks, leads, spend, all transparent.",
        "w3t": "⚡ Fast Setup", "w3p": "Your ad goes live within 24 hours of payment — no delays, no excuses.",
        "w4t": "🔄 A/B Testing", "w4p": "We test multiple creatives to find the best performing ad and scale it efficiently.",
        "w5t": "💬 Free Consultation", "w5p": "We understand your business first, then build a custom strategy just for you.",
        "w6t": "✅ Results Guarantee", "w6p": "No leads in 7 days? We extend the campaign for free. That's our commitment.",
        "cases_tag": "Case Studies", "cases_h2": "Our **Real Results**",
        "cases_sub": "These aren't just numbers — these are real success stories of business owners who grew with Jeeyars.",
        "how_tag": "Process", "how_h2": "How Does **Our Process Work?**",
        "how_sub": "Simple 5-step process — you just need to talk to us, we'll handle the rest.",
        "s1t": "1. Book Free Consultation", "s1p": "Fill in the form below and choose your preferred time slot (8PM–12AM).",
        "s2t": "2. Strategy Call", "s2p": "We discuss your business, target audience, and goals to build a custom plan.",
        "s3t": "3. Payment & Setup", "s3p": "Your ad campaign goes live within 24 hours — creatives, copy, all handled by us.",
        "s4t": "4. Daily Updates", "s4p": "Performance report on WhatsApp every day — full transparency, no confusion.",
        "s5t": "5. Results & Scale", "s5p": "After 7 days we review results and build a scaling plan for the next phase.",
        "book_tag": "Appointment", "book_h2": "Book Your Slot **Right Now**",
        "book_sub": "Consultation is completely free — get your full ads plan ready in just 30 minutes.",
        "time_notice": "🕗 Sessions available: **8:00 PM – 12:00 AM** | Each session is 30 minutes.",
        "choose_date": "📅 Choose Date", "choose_slot": "⏰ Choose Time Slot",
        "f_name": "Your Name *", "f_phone": "Phone / WhatsApp *",
        "f_biz": "Business Type *", "f_biz_ph": "Select business type",
        "f_goal": "Your Goal",
        "biz_options": ["Clothing / Fashion", "Food / Restaurant", "Real Estate",
                        "Education / Coaching", "Beauty / Salon", "Ecommerce Store",
                        "Services Business", "Other"],
        "slot_warn": "⚠️ Please select date and time slot first!",
        "submit_btn": "🚀 Confirm Appointment – FREE",
        "form_note": "No spam. No hidden charges. 100% free consultation.",
        "success_title": "✅ Appointment Booked!",
        "success_sub": "We'll send you a WhatsApp confirmation. Thank you! 🎉",
        "faq_tag": "FAQ", "faq_h2": "Common **Questions**",
        "faqs": [
            ("What's included in Rs. 3,730?",
             "You get: 7-day full Meta Ads campaign (Facebook + Instagram), professional ad creative design, audience targeting setup, daily performance reports, and a dedicated account manager — all included."),
            ("Is there a results guarantee?",
             "Yes! If no meaningful results in 7 days, we extend the campaign for free. Our goal is your business growth."),
            ("I don't have a Facebook page / Ad account — what happens?",
             "No problem! We help you set up your Business Manager too. Just mention it on the consultation call."),
            ("How do I pay?",
             "After consultation, you can pay via JazzCash, EasyPaisa, or bank transfer. The ad budget goes directly to Meta."),
            ("Why only 8PM – 12AM?",
             "We actively manage existing client campaigns during the day. Evening slots are exclusively for consultations so you get our full attention — quality over quantity!"),
        ],
        "footer": "© 2024 Jeeyars. All rights reserved. | Made with ❤️ for Pakistani Businesses",
        "wa_btn": "💬 WhatsApp Us",
    },
    "ur": {
        "lang_label": "🌐 زبان",
        "nav_cta": "🚀 مفت مشاورت بک کریں",
        "badge": "فیس بک اور انسٹاگرام اشتہارات ماہر – پاکستان",
        "hero_h1": "7 دن\nحقیقی نتائج\nگارنٹی",
        "hero_sub": "میٹا اشتہارات کے ساتھ اپنے کاروبار کو آگے بڑھائیں — صرف **Rs. 3,730** میں ایک ہفتہ کی طاقتور مہم!",
        "stat1": "خوش گاہک", "stat2": "اوسط ROAS", "stat3": "دن نتائج",
        "hero_cta1": "📅 اپوائنٹمنٹ بک کریں →", "hero_cta2": "نتائج دیکھیں",
        "p1label": "سروس چارج", "p2label": "اشتہار بجٹ (300/دن)", "p3label": "ٹیکس",
        "total_label": "کل – 1 ہفتہ",
        "why_tag": "جیاارز کیوں؟", "why_h2": "ہم صرف **مؤثر اشتہارات** چلاتے ہیں",
        "why_sub": "ہم صرف مہم نہیں بناتے — ہم ہدفی حکمت عملی ڈیزائن کرتے ہیں جو آپ کے کاروبار کے لیے حقیقی لیڈز اور فروخت لاتی ہے۔",
        "w1t": "🎯 ہدفی سامعین", "w1p": "ہم آپ کے مثالی گاہکوں کو درست طور پر ہدف بناتے ہیں — عمر، مقام، دلچسپیاں، رویہ سب مدنظر۔",
        "w2t": "📊 روزانہ رپورٹ", "w2p": "مہم کی کارکردگی پر روزانہ واٹس ایپ اپڈیٹ — کلکس، لیڈز، خرچ، سب شفاف۔",
        "w3t": "⚡ تیز سیٹ اپ", "w3p": "ادائیگی کے 24 گھنٹوں کے اندر آپ کا اشتہار لائیو — کوئی تاخیر نہیں۔",
        "w4t": "🔄 A/B ٹیسٹنگ", "w4p": "ہم بہترین کارکردگی کا اشتہار تلاش کرنے کے لیے متعدد کریٹیو ٹیسٹ کرتے ہیں۔",
        "w5t": "💬 مفت مشاورت", "w5p": "پہلے آپ کے کاروبار کو سمجھتے ہیں، پھر خصوصی حکمت عملی بناتے ہیں۔",
        "w6t": "✅ نتائج گارنٹی", "w6p": "7 دن میں لیڈز نہیں؟ ہم مہم مفت بڑھاتے ہیں۔ یہ ہمارا وعدہ ہے۔",
        "cases_tag": "کیس اسٹڈیز", "cases_h2": "ہمارے **حقیقی نتائج**",
        "cases_sub": "یہ صرف نمبر نہیں — یہ ان کاروباری مالکان کی حقیقی کامیابی کی کہانیاں ہیں جو جیاارز کے ساتھ بڑھے۔",
        "how_tag": "عمل", "how_h2": "ہمارا **عمل کیسے کام کرتا ہے؟**",
        "how_sub": "آسان 5 مرحلہ عمل — آپ کو صرف ہم سے بات کرنی ہے، باقی ہم سنبھالیں گے۔",
        "s1t": "1. مفت مشاورت بک کریں", "s1p": "نیچے فارم بھریں اور اپنا پسندیدہ وقت منتخب کریں (رات 8 بجے سے 12 بجے)۔",
        "s2t": "2. حکمت عملی کال", "s2p": "ہم آپ کے کاروبار، ہدفی سامعین اور اہداف کے بارے میں بات کرتے ہیں۔",
        "s3t": "3. ادائیگی اور سیٹ اپ", "s3p": "آپ کی اشتہاری مہم 24 گھنٹوں میں لائیو — کریٹیو، کاپی سب ہم کریں گے۔",
        "s4t": "4. روزانہ اپڈیٹس", "s4p": "واٹس ایپ پر روزانہ کارکردگی رپورٹ — مکمل شفافیت۔",
        "s5t": "5. نتائج اور اسکیلنگ", "s5p": "7 دن بعد نتائج کا جائزہ لیتے ہیں اور اگلے مرحلے کا منصوبہ بناتے ہیں۔",
        "book_tag": "اپوائنٹمنٹ", "book_h2": "ابھی **سلاٹ بک کریں**",
        "book_sub": "مشاورت مکمل مفت ہے — صرف 30 منٹ میں اپنا مکمل اشتہاری منصوبہ تیار کروائیں۔",
        "time_notice": "🕗 سیشن دستیاب: **رات 8:00 بجے – 12:00 بجے** | ہر سیشن 30 منٹ۔",
        "choose_date": "📅 تاریخ منتخب کریں", "choose_slot": "⏰ وقت سلاٹ منتخب کریں",
        "f_name": "آپ کا نام *", "f_phone": "فون / واٹس ایپ *",
        "f_biz": "کاروبار کی قسم *", "f_biz_ph": "کاروبار کی قسم منتخب کریں",
        "f_goal": "آپ کا ہدف",
        "biz_options": ["کپڑے / فیشن", "کھانا / ریستوران", "رئیل اسٹیٹ",
                        "تعلیم / کوچنگ", "بیوٹی / سیلون", "ای کامرس اسٹور",
                        "سروسز بزنس", "دیگر"],
        "slot_warn": "⚠️ پہلے تاریخ اور وقت سلاٹ منتخب کریں!",
        "submit_btn": "🚀 اپوائنٹمنٹ کنفرم کریں – مفت",
        "form_note": "کوئی اسپام نہیں۔ کوئی چھپے ہوئے چارجز نہیں۔ 100% مفت مشاورت۔",
        "success_title": "✅ اپوائنٹمنٹ بک ہوگئی!",
        "success_sub": "ہم آپ کو واٹس ایپ تصدیق بھیجیں گے۔ شکریہ! 🎉",
        "faq_tag": "سوالات", "faq_h2": "عام **سوالات**",
        "faqs": [
            ("Rs. 3,730 میں کیا شامل ہے؟",
             "آپ کو ملتا ہے: 7 دن کی مکمل میٹا اشتہاری مہم، پیشہ ورانہ کریٹیو ڈیزائن، سامعین ہدف سیٹ اپ، روزانہ رپورٹس، اور ایک مختص اکاؤنٹ مینیجر — سب شامل۔"),
            ("کیا نتائج کی گارنٹی ہے؟",
             "ہاں! اگر 7 دنوں میں کوئی نتائج نہیں تو ہم مہم مفت بڑھاتے ہیں۔ ہمارا مقصد آپ کے کاروبار کی ترقی ہے۔"),
            ("میرے پاس فیس بک پیج / اشتہاری اکاؤنٹ نہیں — کیا ہوگا؟",
             "کوئی مسئلہ نہیں! ہم آپ کا بزنس مینیجر بھی سیٹ اپ کرنے میں مدد کریں گے۔ مشاورت کال پر بتائیں۔"),
            ("ادائیگی کیسے کروں؟",
             "مشاورت کے بعد آپ جاز کیش، ایزی پیسہ، یا بینک ٹرانسفر سے ادائیگی کر سکتے ہیں۔"),
            ("صرف رات 8 بجے سے 12 بجے کیوں؟",
             "دن میں ہم موجودہ کلائنٹ مہمات کا انتظام کرتے ہیں۔ شام کے سلاٹ خصوصی طور پر مشاورت کے لیے ہیں تاکہ آپ کو پوری توجہ ملے!"),
        ],
        "footer": "© 2024 جیاارز۔ تمام حقوق محفوظ ہیں۔ | پاکستانی کاروبار کے لیے ❤️ سے بنایا گیا",
        "wa_btn": "💬 واٹس ایپ کریں",
    },
    "ro": {
        "lang_label": "🌐 Zaban",
        "nav_cta": "🚀 Muft Mashwara Book Karein",
        "badge": "Facebook & Instagram Ads Expert – Pakistan",
        "hero_h1": "7 Din\nAsli Nataij\nGuarantee",
        "hero_sub": "Meta Ads ke sath apna business aage badhayein — Sirf **Rs. 3,730** mein ek hafte ki zabardast campaign!",
        "stat1": "Khush Clients", "stat2": "Avg. ROAS", "stat3": "Din Nataij",
        "hero_cta1": "📅 Appointment Book Karein →", "hero_cta2": "Nataij Dekhein",
        "p1label": "Service Charge", "p2label": "Ad Budget (300/din)", "p3label": "Tax",
        "total_label": "Total – 1 Hafta",
        "why_tag": "Jeeyars Kyun?", "why_h2": "Hum Sirf **Effective Ads** Chalate Hain",
        "why_sub": "Hum sirf campaign nahi banate — hum targeted strategy design karte hain jo aapke business ke liye asli leads aur sales lati hai.",
        "w1t": "🎯 Targeted Audience", "w1p": "Hum aapke ideal customers ko precisely target karte hain — umar, location, dilchaspi, behaviour sab consider.",
        "w2t": "📊 Roz ki Report", "w2p": "Campaign performance par rozana WhatsApp update — clicks, leads, spend, sab transparent.",
        "w3t": "⚡ Jaldi Setup", "w3p": "Payment ke 24 ghante ke andar aapka ad live — koi delay nahi, koi bahana nahi.",
        "w4t": "🔄 A/B Testing", "w4p": "Hum multiple creatives test karte hain takay best performing ad dhundh sakein.",
        "w5t": "💬 Muft Mashwara", "w5p": "Pehle aapka business samajhte hain, phir custom strategy banate hain.",
        "w6t": "✅ Nataij Guarantee", "w6p": "7 din mein leads nahi? Campaign muft extend karte hain. Yahi hamara wada hai.",
        "cases_tag": "Case Studies", "cases_h2": "Hamare **Asli Nataij**",
        "cases_sub": "Yeh sirf numbers nahi — yeh un business owners ki asli success stories hain jo Jeeyars ke sath barhay.",
        "how_tag": "Process", "how_h2": "Hamara **Process Kaise Kaam Karta Hai?**",
        "how_sub": "Seedha 5-qadam process — aapko sirf humse baat karni hai, baqi hum sambhaleinge.",
        "s1t": "1. Muft Mashwara Book Karein", "s1p": "Neeche form bharein aur apna pasandida time slot chunein (raat 8 baje se 12 baje).",
        "s2t": "2. Strategy Call", "s2p": "Hum aapka business, target audience aur goals discuss karte hain.",
        "s3t": "3. Payment & Setup", "s3p": "Aapki ad campaign 24 ghante mein live — creatives, copy sab hum karein ge.",
        "s4t": "4. Roz ki Updates", "s4p": "WhatsApp par rozana performance report — poori transparency.",
        "s5t": "5. Nataij & Scaling", "s5p": "7 din baad results review karte hain aur agli phase ka plan banate hain.",
        "book_tag": "Appointment", "book_h2": "Abhi **Slot Book Karein**",
        "book_sub": "Mashwara bilkul muft hai — sirf 30 minute mein poora ads plan taiyar karwayein.",
        "time_notice": "🕗 Sessions available: **Raat 8:00 baje – 12:00 baje** | Har session 30 minute.",
        "choose_date": "📅 Taareekh Chunein", "choose_slot": "⏰ Time Slot Chunein",
        "f_name": "Aapka Naam *", "f_phone": "Phone / WhatsApp *",
        "f_biz": "Business ki Qisam *", "f_biz_ph": "Business type chunein",
        "f_goal": "Aapka Goal",
        "biz_options": ["Kapray / Fashion", "Khana / Restaurant", "Real Estate",
                        "Education / Coaching", "Beauty / Salon", "Ecommerce Store",
                        "Services Business", "Doosra"],
        "slot_warn": "⚠️ Pehle date aur time slot chunein!",
        "submit_btn": "🚀 Appointment Confirm Karein – MUFT",
        "form_note": "Koi spam nahi. Koi chuppe charges nahi. 100% muft mashwara.",
        "success_title": "✅ Appointment Book Ho Gayi!",
        "success_sub": "Hum aapko WhatsApp confirmation bhejenge. Shukriya! 🎉",
        "faq_tag": "FAQ", "faq_h2": "Aam **Sawalat**",
        "faqs": [
            ("Rs. 3,730 mein kya shamil hai?",
             "Aapko milega: 7-din ki poori Meta Ads campaign, professional ad creative design, audience targeting setup, roz ki reports, aur dedicated account manager — sab shamil."),
            ("Kya nataij ki guarantee hai?",
             "Haan! Agar 7 din mein koi nataij nahi toh hum campaign muft extend karte hain."),
            ("Mere paas Facebook page / Ad account nahi — kya hoga?",
             "Koi masla nahi! Hum aapka Business Manager bhi setup karne mein madad karenge."),
            ("Payment kaise karoonga?",
             "Mashware ke baad JazzCash, EasyPaisa, ya bank transfer se payment kar sakte hain."),
            ("Sirf raat 8 baje se 12 baje kyun?",
             "Din mein hum existing clients ki campaigns manage karte hain. Shaam ke slots sirf mashware ke liye hain takay aapko poori attention milay!"),
        ],
        "footer": "© 2024 Jeeyars. Tamam huqooq mahfooz. | Pakistani business ke liye ❤️ se banaya gaya",
        "wa_btn": "💬 WhatsApp Karein",
    }
}

CASE_STUDIES = [
    {
        "niche": "Clothing / Fashion",
        "name": "Style Boutique PK",
        "badge": "⭐ Featured",
        "metrics": [("5.2x", "ROAS"), ("312", "Orders"), ("Rs.18K", "Ad Spend"), ("Rs.93K", "Revenue")],
        "quote": "Jeeyars ne hamari online sales 3x kar deen sirf ek hafte mein. Bohot impressed hain!",
    },
    {
        "niche": "Food / Restaurant",
        "name": "Desi Dhabha Online",
        "badge": "🔥 Top Result",
        "metrics": [("4.8x", "ROAS"), ("187", "Orders"), ("Rs.21K", "Ad Spend"), ("Rs.101K", "Revenue")],
        "quote": "Home delivery orders itne zyada ho gaye ke hum manage nahi kar pa rahe the — best problem ever!",
    },
    {
        "niche": "Real Estate",
        "name": "City Homes DHA",
        "badge": "💎 Premium",
        "metrics": [("38", "Leads"), ("Rs.3,730", "Spent"), ("Rs.2.1M", "Value"), ("4", "Deals Closed")],
        "quote": "Ek week mein 38 qualified leads — humare expectations se kahi zyada. Highly recommended!",
    },
    {
        "niche": "Beauty / Salon",
        "name": "Glamour Studio",
        "badge": "✨ New Client",
        "metrics": [("6.1x", "ROAS"), ("94", "Bookings"), ("Rs.12K", "Ad Spend"), ("Rs.73K", "Revenue")],
        "quote": "Pehle hum sirf walk-in pe depend karte the. Ab online booking full ho jaati hai!",
    },
    {
        "niche": "Education / Coaching",
        "name": "SkillBoost Academy",
        "badge": "📚 Education",
        "metrics": [("62", "Admissions"), ("Rs.15K", "Ad Spend"), ("Rs.186K", "Revenue"), ("12x", "ROI")],
        "quote": "Sirf ek course ki ads se itni registrations — ye toh hum sochte bhi nahi the. Kaam ka banda hai!",
    },
    {
        "niche": "Ecommerce Store",
        "name": "TechGear Pakistan",
        "badge": "🛒 Ecom King",
        "metrics": [("4.4x", "ROAS"), ("430", "Sales"), ("Rs.25K", "Ad Spend"), ("Rs.110K", "Revenue")],
        "quote": "Hamara store pehle bilkul obscure tha. Ab daily 30-40 orders aa rahe hain consistently!",
    },
]

SLOTS = ["8:00 PM", "8:30 PM", "9:00 PM", "9:30 PM", "10:00 PM", "10:30 PM", "11:00 PM", "11:30 PM"]

# ─────────────────────────────────────────────
#  CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Nunito:wght@400;600;700;800;900&display=swap');

:root {
  --blue: #0a3d8f;
  --blue-dark: #072d6e;
  --yellow: #f0e22a;
  --white: #ffffff;
  --gray: #f4f6fb;
  --text: #1a1a2e;
}

html, body, [data-testid="stApp"] {
  font-family: 'Nunito', sans-serif !important;
  background: var(--white) !important;
  color: var(--text) !important;
}

/* hide streamlit chrome */
#MainMenu, footer, header { visibility: hidden !important; }
[data-testid="stToolbar"] { display: none !important; }
.block-container { padding: 0 !important; max-width: 100% !important; }
[data-testid="stVerticalBlock"] > [data-testid="stVerticalBlock"] { gap: 0 !important; }

/* ── NAVBAR ── */
.jy-nav {
  position: sticky; top: 0; z-index: 900;
  background: rgba(7,45,110,0.97);
  backdrop-filter: blur(10px);
  display: flex; align-items: center; justify-content: space-between;
  padding: 14px 5%; border-bottom: 3px solid var(--yellow);
}
.jy-nav-logo { display: flex; align-items: center; gap: 10px; }
.jy-nav-icon { width: 42px; height: 42px; background: var(--yellow); border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; font-family: 'Bebas Neue', sans-serif; font-size: 22px; color: var(--blue-dark); font-weight: 900; }
.jy-nav-brand { font-family: 'Bebas Neue', sans-serif; font-size: 26px; color: var(--yellow); letter-spacing: 2px; }
.jy-nav-cta { background: var(--yellow); color: var(--blue-dark); font-weight: 900; font-size: 14px; padding: 10px 20px; border-radius: 50px; text-decoration: none; white-space: nowrap; }

/* ── HERO ── */
.jy-hero {
  min-height: 90vh;
  background: linear-gradient(135deg, var(--blue-dark) 0%, var(--blue) 60%, #1a56c4 100%);
  display: flex; align-items: center;
  padding: 80px 5%;
  position: relative; overflow: hidden;
}
.jy-hero::before {
  content:''; position: absolute; top: -100px; right: -100px;
  width: 600px; height: 600px;
  background: radial-gradient(circle, rgba(240,226,42,0.15) 0%, transparent 70%);
  border-radius: 50%;
}
.jy-badge {
  display: inline-flex; align-items: center; gap: 8px;
  background: rgba(240,226,42,0.15); border: 1px solid rgba(240,226,42,0.4);
  color: var(--yellow); font-size: 13px; font-weight: 700;
  padding: 8px 18px; border-radius: 50px; margin-bottom: 24px;
}
.badge-dot { width: 8px; height: 8px; background: var(--yellow); border-radius: 50%; display: inline-block; }
.jy-h1 { font-family: 'Bebas Neue', sans-serif; font-size: clamp(52px,7vw,90px); color: var(--white); line-height: 1.0; margin-bottom: 12px; }
.jy-h1 span { color: var(--yellow); }
.jy-hero-sub { font-size: clamp(16px,2.2vw,20px); color: rgba(255,255,255,0.85); font-weight: 600; margin-bottom: 32px; line-height: 1.7; }
.jy-stat-num { font-family: 'Bebas Neue', sans-serif; font-size: 40px; color: var(--yellow); line-height: 1; }
.jy-stat-label { font-size: 12px; color: rgba(255,255,255,0.7); font-weight: 600; text-transform: uppercase; letter-spacing: 1px; }
.jy-btn-primary { background: var(--yellow); color: var(--blue-dark); font-weight: 900; font-size: 18px; padding: 18px 40px; border-radius: 60px; text-decoration: none; display: inline-flex; align-items: center; gap: 10px; box-shadow: 0 8px 30px rgba(240,226,42,0.4); }
.jy-btn-secondary { background: transparent; color: var(--white); font-weight: 700; font-size: 16px; padding: 18px 32px; border-radius: 60px; border: 2px solid rgba(255,255,255,0.4); text-decoration: none; }

/* ── PRICING STRIP ── */
.jy-pricing {
  background: var(--yellow); padding: 24px 5%;
  display: flex; align-items: center; justify-content: center;
  flex-wrap: wrap; gap: 24px;
}
.jy-price-item .plabel { font-weight: 700; font-size: 14px; color: var(--blue-dark); }
.jy-price-item .pamount { font-family: 'Bebas Neue', sans-serif; font-size: 28px; color: var(--blue-dark); }
.jy-price-divider { width: 1px; height: 40px; background: rgba(7,45,110,0.2); }
.jy-price-total { font-family: 'Bebas Neue', sans-serif; font-size: 44px; color: var(--blue-dark); }
.jy-price-total-label { font-size: 13px; font-weight: 800; color: var(--blue); text-transform: uppercase; }

/* ── SECTION ── */
.jy-section { padding: 80px 5%; }
.jy-section-gray { background: var(--gray); }
.jy-tag { display: inline-block; background: rgba(10,61,143,0.08); color: var(--blue); font-weight: 800; font-size: 12px; letter-spacing: 2px; text-transform: uppercase; padding: 6px 16px; border-radius: 50px; margin-bottom: 16px; }
.jy-h2 { font-family: 'Bebas Neue', sans-serif; font-size: clamp(36px,5vw,58px); color: var(--text); line-height: 1.1; margin-bottom: 16px; }
.jy-h2 span { color: var(--blue); }
.jy-sub { font-size: 17px; color: #555; max-width: 600px; line-height: 1.7; margin-bottom: 48px; }

/* ── WHY CARDS ── */
.why-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 24px; }
.why-card { background: var(--white); border-radius: 20px; padding: 36px 28px; border: 2px solid #eef1f8; transition: all 0.3s; }
.why-card:hover { border-color: var(--blue); transform: translateY(-4px); box-shadow: 0 20px 40px rgba(10,61,143,0.1); }
.why-icon { width: 60px; height: 60px; background: rgba(10,61,143,0.08); border-radius: 16px; display: flex; align-items: center; justify-content: center; font-size: 28px; margin-bottom: 20px; }
.why-card h3 { font-size: 20px; font-weight: 800; margin-bottom: 10px; }
.why-card p { font-size: 15px; color: #666; line-height: 1.6; }

/* ── CASE CARDS ── */
.case-card { background: var(--white); border-radius: 24px; overflow: hidden; box-shadow: 0 4px 20px rgba(0,0,0,0.07); margin-bottom: 8px; }
.case-header { background: linear-gradient(135deg, var(--blue-dark), var(--blue)); padding: 24px 28px; color: var(--white); display: flex; align-items: flex-start; justify-content: space-between; }
.case-niche { font-size: 13px; font-weight: 700; opacity: 0.7; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 6px; }
.case-name { font-size: 22px; font-weight: 800; }
.case-badge { background: var(--yellow); color: var(--blue-dark); font-size: 12px; font-weight: 900; padding: 6px 14px; border-radius: 50px; white-space: nowrap; }
.case-body { padding: 24px 28px; }
.metric { background: var(--gray); border-radius: 12px; padding: 16px; text-align: center; }
.metric-num { font-family: 'Bebas Neue', sans-serif; font-size: 32px; color: var(--blue); line-height: 1; }
.metric-label { font-size: 12px; font-weight: 700; color: #888; text-transform: uppercase; letter-spacing: 0.5px; margin-top: 4px; }
.case-quote { font-size: 14px; color: #555; line-height: 1.6; font-style: italic; border-left: 3px solid var(--yellow); padding-left: 14px; margin-top: 16px; }

/* ── STEPS ── */
.step { display: flex; gap: 24px; padding-bottom: 36px; position: relative; }
.step-num { width: 50px; height: 50px; min-width: 50px; background: var(--blue); color: var(--yellow); font-family: 'Bebas Neue', sans-serif; font-size: 24px; border-radius: 50%; display: flex; align-items: center; justify-content: center; }
.step-content h3 { font-size: 20px; font-weight: 800; margin-bottom: 8px; }
.step-content p { font-size: 15px; color: #666; line-height: 1.6; }

/* ── BOOKING ── */
.jy-booking { background: linear-gradient(135deg, var(--blue-dark), var(--blue)); color: var(--white); padding: 80px 5%; }
.jy-booking .jy-tag { background: rgba(255,255,255,0.15); color: var(--yellow); }
.jy-booking .jy-h2 { color: var(--white); }
.jy-booking .jy-h2 span { color: var(--yellow); }
.jy-booking .jy-sub { color: rgba(255,255,255,0.75); }
.time-notice { background: rgba(240,226,42,0.15); border: 1px solid rgba(240,226,42,0.3); border-radius: 16px; padding: 20px 24px; margin-bottom: 28px; }
.slots-label { font-size: 13px; font-weight: 700; color: rgba(255,255,255,0.6); text-transform: uppercase; letter-spacing: 1px; margin-bottom: 12px; }
.time-slot { background: rgba(255,255,255,0.1); border: 1px solid rgba(255,255,255,0.2); color: var(--white); font-size: 14px; font-weight: 700; padding: 12px; border-radius: 10px; text-align: center; cursor: pointer; }
.time-slot.selected { background: var(--yellow); color: var(--blue-dark); border-color: var(--yellow); }
.success-box { background: rgba(34,197,94,0.2); border: 1px solid rgba(34,197,94,0.4); color: #86efac; border-radius: 16px; padding: 24px; text-align: center; font-size: 16px; font-weight: 700; }

/* ── FAQ ── */
.jy-faq { border: 2px solid #eef1f8; border-radius: 16px; overflow: hidden; margin-bottom: 12px; }
.jy-faq-q { padding: 22px 24px; font-weight: 800; font-size: 16px; }
.jy-faq-a { padding: 0 24px 22px; font-size: 15px; color: #666; line-height: 1.7; }

/* ── FOOTER ── */
.jy-footer { background: var(--blue-dark); color: rgba(255,255,255,0.6); padding: 40px 5%; text-align: center; font-size: 14px; }
.jy-footer strong { color: var(--yellow); }

/* ── WA FLOAT ── */
.wa-float { position: fixed; bottom: 28px; right: 28px; z-index: 800; background: #25d366; color: white; width: 60px; height: 60px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 30px; box-shadow: 0 8px 24px rgba(37,211,102,0.5); text-decoration: none; }

/* streamlit button reset inside booking */
.stButton > button {
  background: var(--yellow) !important;
  color: var(--blue-dark) !important;
  font-weight: 900 !important;
  border: none !important;
  border-radius: 50px !important;
  width: 100% !important;
  font-size: 16px !important;
  padding: 14px !important;
}
.slot-btn > button {
  background: rgba(255,255,255,0.1) !important;
  color: white !important;
  border: 1px solid rgba(255,255,255,0.25) !important;
  border-radius: 10px !important;
  font-size: 13px !important;
  font-weight: 700 !important;
  padding: 10px 4px !important;
  width: 100% !important;
}
</style>

<!-- WhatsApp float -->
<a href="https://wa.me/923001234567" class="wa-float" target="_blank">💬</a>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  SESSION STATE
# ─────────────────────────────────────────────
if "lang" not in st.session_state:
    st.session_state.lang = None
if "selected_date" not in st.session_state:
    st.session_state.selected_date = None
if "selected_slot" not in st.session_state:
    st.session_state.selected_slot = None
if "booked" not in st.session_state:
    st.session_state.booked = False
if "show_all_cases" not in st.session_state:
    st.session_state.show_all_cases = False

# ─────────────────────────────────────────────
#  LANGUAGE SELECTION SCREEN
# ─────────────────────────────────────────────
if st.session_state.lang is None:
    st.markdown("""
    <style>
    [data-testid="stApp"] { background: #0d1b3e !important; }
    [data-testid="stVerticalBlock"] { gap: 0 !important; }
    /* Center the whole lang screen */
    .lang-screen-wrap {
        display: flex; flex-direction: column;
        align-items: center; justify-content: center;
        min-height: 100vh; padding: 20px;
    }
    .lang-modal-box {
        background: rgba(255,255,255,0.08);
        border: 1.5px solid rgba(255,255,255,0.15);
        border-radius: 28px;
        padding: 44px 40px 32px;
        text-align: center;
        width: 100%; max-width: 440px;
        box-shadow: 0 32px 80px rgba(0,0,0,0.5);
        margin-bottom: 0;
    }
    /* Style the streamlit buttons on lang screen */
    .lang-btn-wrap [data-testid="stButton"] button {
        background: rgba(255,255,255,0.08) !important;
        border: 1.5px solid rgba(255,255,255,0.18) !important;
        color: white !important;
        border-radius: 14px !important;
        padding: 16px 20px !important;
        font-size: 16px !important;
        font-weight: 800 !important;
        width: 100% !important;
        margin-bottom: 10px !important;
        transition: all 0.2s !important;
    }
    .lang-btn-wrap [data-testid="stButton"] button:hover {
        background: #f0e22a !important;
        color: #072d6e !important;
        border-color: #f0e22a !important;
        transform: translateY(-2px) !important;
    }
    /* hide default streamlit padding on lang screen */
    .lang-screen-wrap + div { display: none; }
    </style>
    """, unsafe_allow_html=True)

    # Top spacer
    st.markdown("<div style='height:60px'></div>", unsafe_allow_html=True)

    # Modal header (pure HTML, no buttons inside)
    _, center_col, _ = st.columns([1, 2, 1])
    with center_col:
        st.markdown("""
        <div class="lang-modal-box">
          <div style="width:64px;height:64px;background:#f0e22a;border-radius:16px;display:flex;align-items:center;justify-content:center;font-size:28px;font-weight:900;color:#072d6e;margin:0 auto 16px;">JY</div>
          <div style="font-size:34px;font-weight:900;color:#f0e22a;letter-spacing:4px;margin-bottom:8px;">JEEYARS</div>
          <p style="font-size:17px;color:rgba(255,255,255,0.95);font-weight:800;margin-bottom:6px;">🌐 Select Your Language</p>
          <p style="font-size:13px;color:rgba(255,255,255,0.45);margin-bottom:8px;">زبان منتخب کریں &nbsp;|&nbsp; Apni Zaban Chunein</p>
        </div>
        """, unsafe_allow_html=True)

        # Buttons rendered by Streamlit — OUTSIDE the HTML div
        st.markdown('<div class="lang-btn-wrap">', unsafe_allow_html=True)
        st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

        if st.button("🇬🇧   English — Continue in English", key="lang_en", use_container_width=True):
            st.session_state.lang = "en"
            st.rerun()

        if st.button("🇵🇰   اردو — اردو میں جاری رکھیں", key="lang_ur", use_container_width=True):
            st.session_state.lang = "ur"
            st.rerun()

        if st.button("✍️   Roman Urdu — Roman mein continue karein", key="lang_ro", use_container_width=True):
            st.session_state.lang = "ro"
            st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)

    st.stop()

# ─────────────────────────────────────────────
#  GET TRANSLATIONS
# ─────────────────────────────────────────────
T = TRANSLATIONS[st.session_state.lang]

# ─────────────────────────────────────────────
#  NAVBAR
# ─────────────────────────────────────────────
lang_options = {"en": "English 🇬🇧", "ur": "اردو 🇵🇰", "ro": "Roman Urdu ✍️"}
nav_col1, nav_col2 = st.columns([3, 1])
with nav_col1:
    st.markdown(f"""
    <div class="jy-nav">
      <div class="jy-nav-logo">
        <span class="jy-nav-icon">JY</span>
        <span class="jy-nav-brand">JEEYARS</span>
      </div>
      <a href="#booking" class="jy-nav-cta">{T['nav_cta']}</a>
    </div>
    """, unsafe_allow_html=True)

# Language switcher (sidebar-style)
with st.sidebar:
    st.markdown("### 🌐 " + T["lang_label"])
    chosen = st.radio("", list(lang_options.values()), index=list(lang_options.keys()).index(st.session_state.lang), label_visibility="collapsed")
    new_lang = [k for k, v in lang_options.items() if v == chosen][0]
    if new_lang != st.session_state.lang:
        st.session_state.lang = new_lang
        st.rerun()

# ─────────────────────────────────────────────
#  HERO
# ─────────────────────────────────────────────
h1_lines = T["hero_h1"].split("\n")
h1_html = h1_lines[0] + "<br>" + f"<span>{h1_lines[1]}</span>" + "<br>" + h1_lines[2]

st.markdown(f"""
<div class="jy-hero" id="top">
  <div style="max-width:650px;z-index:2;position:relative;">
    <div class="jy-badge"><span class="badge-dot"></span> {T['badge']}</div>
    <div class="jy-h1">{h1_html}</div>
    <div class="jy-hero-sub">{T['hero_sub']}</div>
    <div style="display:flex;gap:32px;margin-bottom:40px;flex-wrap:wrap;">
      <div><div class="jy-stat-num">150+</div><div class="jy-stat-label">{T['stat1']}</div></div>
      <div><div class="jy-stat-num">4.8x</div><div class="jy-stat-label">{T['stat2']}</div></div>
      <div><div class="jy-stat-num">7</div><div class="jy-stat-label">{T['stat3']}</div></div>
    </div>
    <div style="display:flex;gap:16px;flex-wrap:wrap;">
      <a href="#booking" class="jy-btn-primary">{T['hero_cta1']}</a>
      <a href="#cases" class="jy-btn-secondary">{T['hero_cta2']}</a>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  PRICING STRIP
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="jy-pricing">
  <div class="jy-price-item"><div class="plabel">{T['p1label']}</div><div class="pamount">1,000/-</div></div>
  <div class="jy-price-divider"></div>
  <div class="jy-price-item"><div class="plabel">{T['p2label']}</div><div class="pamount">2,100/-</div></div>
  <div class="jy-price-divider"></div>
  <div class="jy-price-item"><div class="plabel">{T['p3label']}</div><div class="pamount">630/-</div></div>
  <div class="jy-price-divider"></div>
  <div class="jy-price-item">
    <div class="jy-price-total-label">{T['total_label']}</div>
    <div class="jy-price-total">Rs. 3,730</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  WHY JEEYARS
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="jy-section" id="why">
  <span class="jy-tag">{T['why_tag']}</span>
  <div class="jy-h2">{T['why_h2'].replace('**', '<span>', 1).replace('**', '</span>', 1)}</div>
  <div class="jy-sub">{T['why_sub']}</div>
  <div class="why-grid">
    <div class="why-card"><div class="why-icon">{T['w1t'].split()[0]}</div><h3>{T['w1t']}</h3><p>{T['w1p']}</p></div>
    <div class="why-card"><div class="why-icon">{T['w2t'].split()[0]}</div><h3>{T['w2t']}</h3><p>{T['w2p']}</p></div>
    <div class="why-card"><div class="why-icon">{T['w3t'].split()[0]}</div><h3>{T['w3t']}</h3><p>{T['w3p']}</p></div>
    <div class="why-card"><div class="why-icon">{T['w4t'].split()[0]}</div><h3>{T['w4t']}</h3><p>{T['w4p']}</p></div>
    <div class="why-card"><div class="why-icon">{T['w5t'].split()[0]}</div><h3>{T['w5t']}</h3><p>{T['w5p']}</p></div>
    <div class="why-card"><div class="why-icon">{T['w6t'].split()[0]}</div><h3>{T['w6t']}</h3><p>{T['w6p']}</p></div>
  </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  CASE STUDIES
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="jy-section jy-section-gray" id="cases">
  <span class="jy-tag">{T['cases_tag']}</span>
  <div class="jy-h2">{T['cases_h2'].replace('**', '<span>', 1).replace('**', '</span>', 1)}</div>
  <div class="jy-sub">{T['cases_sub']}</div>
</div>
""", unsafe_allow_html=True)

visible_cases = CASE_STUDIES if st.session_state.show_all_cases else CASE_STUDIES[:3]
cols = st.columns(3)
for i, case in enumerate(visible_cases):
    with cols[i % 3]:
        metrics_html = "".join([
            f'<div class="metric"><div class="metric-num">{m[0]}</div><div class="metric-label">{m[1]}</div></div>'
            for m in case["metrics"]
        ])
        st.markdown(f"""
        <div class="case-card" style="margin-bottom:20px;">
          <div class="case-header">
            <div>
              <div class="case-niche">{case['niche']}</div>
              <div class="case-name">{case['name']}</div>
            </div>
            <span class="case-badge">{case['badge']}</span>
          </div>
          <div class="case-body">
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:16px;">
              {metrics_html}
            </div>
            <div class="case-quote">"{case['quote']}"</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

# See More button
st.markdown("<div style='background:var(--gray,#f4f6fb);padding:0 0 40px 0;text-align:center;'>", unsafe_allow_html=True)
see_more_col = st.columns([2, 1, 2])[1]
with see_more_col:
    label = "🔼 Show Less" if st.session_state.show_all_cases else "👁 See More Cases"
    if st.button(label, use_container_width=True):
        st.session_state.show_all_cases = not st.session_state.show_all_cases
        st.rerun()
st.markdown("</div>", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  PROCESS / HOW IT WORKS
# ─────────────────────────────────────────────
steps = [
    (T["s1t"], T["s1p"]), (T["s2t"], T["s2p"]), (T["s3t"], T["s3p"]),
    (T["s4t"], T["s4p"]), (T["s5t"], T["s5p"]),
]
steps_html = "".join([
    f'<div class="step"><div class="step-num">{i+1}</div><div class="step-content"><h3>{s[0]}</h3><p>{s[1]}</p></div></div>'
    for i, s in enumerate(steps)
])
st.markdown(f"""
<div class="jy-section" id="how">
  <span class="jy-tag">{T['how_tag']}</span>
  <div class="jy-h2">{T['how_h2'].replace('**', '<span>', 1).replace('**', '</span>', 1)}</div>
  <div class="jy-sub">{T['how_sub']}</div>
  <div style="max-width:700px;">{steps_html}</div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  BOOKING SECTION
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="jy-booking" id="booking">
  <span class="jy-tag">{T['book_tag']}</span>
  <div class="jy-h2">{T['book_h2'].replace('**', '<span>', 1).replace('**', '</span>', 1)}</div>
  <div class="jy-sub">{T['book_sub']}</div>
</div>
""", unsafe_allow_html=True)

with st.container():
    st.markdown('<div style="background:linear-gradient(135deg,#072d6e,#0a3d8f);padding:0 5% 60px;">', unsafe_allow_html=True)

    col_left, col_right = st.columns(2, gap="large")

    with col_left:
        st.markdown(f"""
        <div class="time-notice">
          <p style="color:rgba(255,255,255,0.9);font-size:15px;font-weight:600;">{T['time_notice']}</p>
        </div>
        <div class="slots-label">{T['choose_date']}</div>
        """, unsafe_allow_html=True)

        # Generate next 7 dates
        today = datetime.today()
        dates = [(today + timedelta(days=i)) for i in range(7)]
        date_cols = st.columns(4)
        for i, d in enumerate(dates):
            with date_cols[i % 4]:
                label = d.strftime("%b %d")
                is_active = st.session_state.selected_date == d.strftime("%Y-%m-%d")
                btn_style = "background:#f0e22a;color:#072d6e;border:none;" if is_active else "background:rgba(255,255,255,0.1);color:white;border:1px solid rgba(255,255,255,0.2);"
                st.markdown(f'<div style="{btn_style}padding:8px 10px;border-radius:8px;font-size:13px;font-weight:700;text-align:center;margin-bottom:8px;">{label}</div>', unsafe_allow_html=True)
                if st.button(label, key=f"date_{i}", use_container_width=True):
                    st.session_state.selected_date = d.strftime("%Y-%m-%d")
                    st.session_state.selected_slot = None
                    st.rerun()

        st.markdown(f'<div class="slots-label" style="margin-top:20px;">{T["choose_slot"]}</div>', unsafe_allow_html=True)
        slot_cols = st.columns(2)
        for i, slot in enumerate(SLOTS):
            with slot_cols[i % 2]:
                is_sel = st.session_state.selected_slot == slot
                sel_style = "background:#f0e22a;color:#072d6e;border-color:#f0e22a;" if is_sel else ""
                st.markdown(f'<div style="background:rgba(255,255,255,0.1);color:white;border:1px solid rgba(255,255,255,0.2);{sel_style}padding:11px;border-radius:10px;text-align:center;font-size:13px;font-weight:700;margin-bottom:8px;">{slot}</div>', unsafe_allow_html=True)
                if st.button(slot, key=f"slot_{i}", use_container_width=True):
                    st.session_state.selected_slot = slot
                    st.rerun()

    with col_right:
        if st.session_state.booked:
            st.markdown(f"""
            <div class="success-box">
              <span style="font-size:40px;">✅</span><br><br>
              <strong style="font-size:20px;">{T['success_title']}</strong><br><br>
              📅 {st.session_state.get('booked_name','')} | {st.session_state.get('booked_date','')} @ {st.session_state.get('booked_slot','')}<br><br>
              {T['success_sub']}
            </div>
            """, unsafe_allow_html=True)
        else:
            with st.form("booking_form"):
                name = st.text_input(T["f_name"], placeholder="Full Name")
                phone = st.text_input(T["f_phone"], placeholder="03XX-XXXXXXX")
                biz_opts = [""] + T["biz_options"]
                business = st.selectbox(T["f_biz"], biz_opts)
                goal = st.text_area(T["f_goal"], placeholder="What do you want to achieve?", height=90)

                if st.session_state.selected_date and st.session_state.selected_slot:
                    st.markdown(f"""
                    <div style="background:rgba(240,226,42,0.15);border:1px solid rgba(240,226,42,0.4);border-radius:10px;padding:12px 16px;margin:4px 0;color:rgba(255,255,255,0.9);font-size:14px;font-weight:700;">
                      📅 {st.session_state.selected_date} &nbsp;⏰ {st.session_state.selected_slot}
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f'<p style="color:#fca5a5;font-size:13px;font-weight:700;">{T["slot_warn"]}</p>', unsafe_allow_html=True)

                submitted = st.form_submit_button(T["submit_btn"], use_container_width=True)
                st.markdown(f'<p style="text-align:center;font-size:12px;opacity:0.6;color:white;">{T["form_note"]}</p>', unsafe_allow_html=True)

                if submitted:
                    if not name or not phone or not business or not st.session_state.selected_date or not st.session_state.selected_slot:
                        st.error(T["slot_warn"])
                    else:
                        st.session_state.booked = True
                        st.session_state.booked_name = name
                        st.session_state.booked_date = st.session_state.selected_date
                        st.session_state.booked_slot = st.session_state.selected_slot
                        st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  FAQ
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="jy-section" id="faq">
  <span class="jy-tag">{T['faq_tag']}</span>
  <div class="jy-h2">{T['faq_h2'].replace('**', '<span>', 1).replace('**', '</span>', 1)}</div>
</div>
""", unsafe_allow_html=True)

faq_col = st.columns([1, 2, 1])[1]
with faq_col:
    for q, a in T["faqs"]:
        with st.expander(q):
            st.markdown(f'<p style="font-size:15px;color:#555;line-height:1.7;">{a}</p>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  FOOTER
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="jy-footer">
  <p><strong>Jeeyars</strong> — Facebook & Instagram Ads Specialists</p>
  <p style="margin-top:8px;">{T['footer']}</p>
</div>
""", unsafe_allow_html=True)