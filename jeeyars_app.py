import streamlit as st
from datetime import datetime, timedelta

st.set_page_config(
    page_title="Jeeyars – Meta Ads Expert Pakistan",
    page_icon="📢", layout="wide",
    initial_sidebar_state="collapsed",
)

# ══════════════════════════════════════════════════════
#  SHARED DATA
# ══════════════════════════════════════════════════════
ADMIN_PASSWORD = "jeeyars2024"   # ← apna password yahan change karein
SLOTS = ["8:00 PM","8:30 PM","9:00 PM","9:30 PM","10:00 PM","10:30 PM","11:00 PM","11:30 PM"]
DB_FILE = "jeeyars_bookings.json"

import json, os

def load_bookings():
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return []
    return []

def save_bookings(data):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

CASE_STUDIES = [
    {"niche":"Clothing / Fashion","name":"Style Boutique PK","badge":"⭐ Featured",
     "metrics":[("5.2x","ROAS"),("312","Orders"),("Rs.18K","Ad Spend"),("Rs.93K","Revenue")],
     "quote":"Jeeyars ne hamari online sales 3x kar deen sirf ek hafte mein!"},
    {"niche":"Food / Restaurant","name":"Desi Dhabha Online","badge":"🔥 Top Result",
     "metrics":[("4.8x","ROAS"),("187","Orders"),("Rs.21K","Ad Spend"),("Rs.101K","Revenue")],
     "quote":"Home delivery orders itne zyada ho gaye ke hum manage nahi kar pa rahe the!"},
    {"niche":"Real Estate","name":"City Homes DHA","badge":"💎 Premium",
     "metrics":[("38","Leads"),("Rs.3,730","Spent"),("Rs.2.1M","Value"),("4","Deals Closed")],
     "quote":"Ek week mein 38 qualified leads — humare expectations se kahi zyada!"},
    {"niche":"Beauty / Salon","name":"Glamour Studio","badge":"✨ New Client",
     "metrics":[("6.1x","ROAS"),("94","Bookings"),("Rs.12K","Ad Spend"),("Rs.73K","Revenue")],
     "quote":"Pehle sirf walk-in pe depend karte the. Ab online booking full ho jaati hai!"},
    {"niche":"Education / Coaching","name":"SkillBoost Academy","badge":"📚 Education",
     "metrics":[("62","Admissions"),("Rs.15K","Ad Spend"),("Rs.186K","Revenue"),("12x","ROI")],
     "quote":"Sirf ek course ki ads se itni registrations — ye sochte bhi nahi the!"},
    {"niche":"Ecommerce Store","name":"TechGear Pakistan","badge":"🛒 Ecom King",
     "metrics":[("4.4x","ROAS"),("430","Sales"),("Rs.25K","Ad Spend"),("Rs.110K","Revenue")],
     "quote":"Ab daily 30-40 orders aa rahe hain consistently!"},
]

TRANSLATIONS = {
    "en": {
        "nav_cta":"🚀 Book Free Consultation","badge":"Facebook & Instagram Ads Expert – Pakistan",
        "hero_h1":"7 Days|Real Results|Guarantee",
        "hero_sub":"Take your business to the next level with Meta Ads — Only <strong>Rs. 3,730</strong> for a powerful 1-week campaign!",
        "stat1":"Happy Clients","stat2":"Avg. ROAS","stat3":"Days Results",
        "hero_cta1":"📅 Book Appointment →","hero_cta2":"See Results",
        "p1label":"Service Cost","p2label":"Ad Budget (300/day)","p3label":"Tax","total_label":"Total – 1 Week",
        "why_tag":"Why Jeeyars?","why_h2":"We Run Only <span>Effective Ads</span>",
        "why_sub":"We don't just build campaigns — we design targeted strategies that bring real leads and sales.",
        "w":[("🎯","Targeted Audience","We precisely target your ideal customers — age, location, interests, behavior all considered."),
             ("📊","Daily Reporting","Daily WhatsApp updates on campaign performance — clicks, leads, spend, all transparent."),
             ("⚡","Fast Setup","Your ad goes live within 24 hours of payment — no delays, no excuses."),
             ("🔄","A/B Testing","We test multiple creatives to find the best performing ad and scale it efficiently."),
             ("💬","Free Consultation","We understand your business first, then build a custom strategy just for you."),
             ("✅","Results Guarantee","No leads in 7 days? We extend the campaign for free. That's our commitment.")],
        "cases_tag":"Case Studies","cases_h2":"Our <span>Real Results</span>",
        "cases_sub":"These aren't just numbers — real success stories of business owners who grew with Jeeyars.",
        "how_tag":"Process","how_h2":"How Does <span>Our Process Work?</span>",
        "how_sub":"Simple 5-step process — you just need to talk to us, we'll handle the rest.",
        "steps":[("Book Free Consultation","Fill the form and choose your preferred time slot (8PM–12AM)."),
                 ("Strategy Call","We discuss your business, target audience, and goals."),
                 ("Payment & Setup","Your ad campaign goes live within 24 hours — everything handled by us."),
                 ("Daily Updates","Performance report on WhatsApp every day — full transparency."),
                 ("Results & Scale","After 7 days we review and build a scaling plan.")],
        "book_tag":"Appointment","book_h2":"Book Your Slot <span>Right Now</span>",
        "book_sub":"Consultation is completely free — get your full ads plan in just 30 minutes.",
        "choose_date":"📅 Choose Date","choose_slot":"⏰ Choose Time Slot",
        "f_name":"Your Name *","f_phone":"Phone / WhatsApp *","f_biz":"Business Type *",
        "f_biz_ph":"Select business type","f_goal":"Your Goal",
        "biz_options":["Clothing / Fashion","Food / Restaurant","Real Estate","Education / Coaching",
                       "Beauty / Salon","Ecommerce Store","Services Business","Other"],
        "slot_warn":"⚠️ Please select date and time slot first!",
        "submit_btn":"🚀 Confirm Appointment – FREE",
        "form_note":"No spam. No hidden charges. 100% free consultation.",
        "success_title":"✅ Appointment Booked!","success_sub":"We'll send you a WhatsApp confirmation. Thank you! 🎉",
        "faq_tag":"FAQ","faq_h2":"Common <span>Questions</span>",
        "faqs":[("What's included in Rs. 3,730?","7-day full Meta Ads campaign (Facebook + Instagram), professional ad creative design, audience targeting setup, daily performance reports, and a dedicated account manager — all included."),
                ("Is there a results guarantee?","Yes! If no meaningful results in 7 days, we extend the campaign for free."),
                ("I don't have a Facebook page / Ad account?","No problem! We help you set up your Business Manager too."),
                ("How do I pay?","After consultation, pay via JazzCash, EasyPaisa, or bank transfer. Ad budget goes directly to Meta."),
                ("Why only 8PM – 12AM?","We manage existing client campaigns during the day. Evening slots are exclusively for consultations!")],
        "footer":"© 2024 Jeeyars. All rights reserved. | Made with ❤️ for Pakistani Businesses",
    },
    "ur": {
        "nav_cta":"🚀 مفت مشاورت بک کریں","badge":"فیس بک اور انسٹاگرام اشتہارات ماہر – پاکستان",
        "hero_h1":"7 دن|حقیقی نتائج|گارنٹی",
        "hero_sub":"میٹا اشتہارات کے ساتھ اپنے کاروبار کو آگے بڑھائیں — صرف <strong>Rs. 3,730</strong> میں ایک ہفتہ کی طاقتور مہم!",
        "stat1":"خوش گاہک","stat2":"اوسط ROAS","stat3":"دن نتائج",
        "hero_cta1":"📅 اپوائنٹمنٹ بک کریں →","hero_cta2":"نتائج دیکھیں",
        "p1label":"سروس چارج","p2label":"اشتہار بجٹ (300/دن)","p3label":"ٹیکس","total_label":"کل – 1 ہفتہ",
        "why_tag":"جیاارز کیوں؟","why_h2":"ہم صرف <span>مؤثر اشتہارات</span> چلاتے ہیں",
        "why_sub":"ہم صرف مہم نہیں بناتے — ہم ہدفی حکمت عملی ڈیزائن کرتے ہیں۔",
        "w":[("🎯","ہدفی سامعین","ہم آپ کے مثالی گاہکوں کو درست طور پر ہدف بناتے ہیں۔"),
             ("📊","روزانہ رپورٹ","روزانہ واٹس ایپ اپڈیٹ — مکمل شفافیت۔"),
             ("⚡","تیز سیٹ اپ","24 گھنٹوں میں آپ کا اشتہار لائیو۔"),
             ("🔄","A/B ٹیسٹنگ","بہترین اشتہار تلاش کرنے کے لیے متعدد کریٹیو ٹیسٹ۔"),
             ("💬","مفت مشاورت","پہلے آپ کا کاروبار سمجھتے ہیں، پھر حکمت عملی بناتے ہیں۔"),
             ("✅","نتائج گارنٹی","7 دن میں لیڈز نہیں؟ مہم مفت بڑھاتے ہیں۔")],
        "cases_tag":"کیس اسٹڈیز","cases_h2":"ہمارے <span>حقیقی نتائج</span>",
        "cases_sub":"یہ صرف نمبر نہیں — یہ حقیقی کامیابی کی کہانیاں ہیں۔",
        "how_tag":"عمل","how_h2":"ہمارا <span>عمل کیسے کام کرتا ہے؟</span>",
        "how_sub":"آسان 5 مرحلہ عمل — آپ کو صرف ہم سے بات کرنی ہے۔",
        "steps":[("مفت مشاورت بک کریں","فارم بھریں اور اپنا وقت منتخب کریں (رات 8 سے 12)۔"),
                 ("حکمت عملی کال","کاروبار، سامعین اور اہداف کے بارے میں بات کریں۔"),
                 ("ادائیگی اور سیٹ اپ","24 گھنٹوں میں مہم لائیو۔"),
                 ("روزانہ اپڈیٹس","واٹس ایپ پر روزانہ رپورٹ۔"),
                 ("نتائج اور اسکیلنگ","7 دن بعد نتائج جائزہ اور اسکیلنگ پلان۔")],
        "book_tag":"اپوائنٹمنٹ","book_h2":"ابھی <span>سلاٹ بک کریں</span>",
        "book_sub":"مشاورت مکمل مفت — صرف 30 منٹ میں پورا منصوبہ تیار۔",
        "choose_date":"📅 تاریخ منتخب کریں","choose_slot":"⏰ وقت سلاٹ منتخب کریں",
        "f_name":"آپ کا نام *","f_phone":"فون / واٹس ایپ *","f_biz":"کاروبار کی قسم *",
        "f_biz_ph":"کاروبار کی قسم منتخب کریں","f_goal":"آپ کا ہدف",
        "biz_options":["کپڑے / فیشن","کھانا / ریستوران","رئیل اسٹیٹ","تعلیم / کوچنگ",
                       "بیوٹی / سیلون","ای کامرس اسٹور","سروسز بزنس","دیگر"],
        "slot_warn":"⚠️ پہلے تاریخ اور وقت سلاٹ منتخب کریں!",
        "submit_btn":"🚀 اپوائنٹمنٹ کنفرم کریں – مفت",
        "form_note":"کوئی اسپام نہیں۔ 100% مفت مشاورت۔",
        "success_title":"✅ اپوائنٹمنٹ بک ہوگئی!","success_sub":"واٹس ایپ تصدیق بھیجیں گے۔ شکریہ! 🎉",
        "faq_tag":"سوالات","faq_h2":"عام <span>سوالات</span>",
        "faqs":[("Rs. 3,730 میں کیا شامل ہے؟","7 دن کی مکمل Meta Ads مہم، کریٹیو ڈیزائن، سامعین ہدف، روزانہ رپورٹس، اکاؤنٹ مینیجر — سب شامل۔"),
                ("نتائج کی گارنٹی؟","ہاں! 7 دن میں نتائج نہیں تو مہم مفت بڑھاتے ہیں۔"),
                ("فیس بک پیج نہیں؟","کوئی مسئلہ نہیں! بزنس مینیجر سیٹ اپ بھی کریں گے۔"),
                ("ادائیگی کیسے؟","جاز کیش، ایزی پیسہ یا بینک ٹرانسفر۔"),
                ("صرف رات کیوں؟","دن میں کلائنٹ مہمات مینیج ہوتی ہیں۔ شام کے سلاٹ صرف مشاورت کے لیے۔")],
        "footer":"© 2024 جیاارز۔ تمام حقوق محفوظ۔",
    },
    "ro": {
        "nav_cta":"🚀 Muft Mashwara Book Karein","badge":"Facebook & Instagram Ads Expert – Pakistan",
        "hero_h1":"7 Din|Asli Nataij|Guarantee",
        "hero_sub":"Meta Ads ke sath apna business aage badhayein — Sirf <strong>Rs. 3,730</strong> mein ek hafte ki zabardast campaign!",
        "stat1":"Khush Clients","stat2":"Avg. ROAS","stat3":"Din Nataij",
        "hero_cta1":"📅 Appointment Book Karein →","hero_cta2":"Nataij Dekhein",
        "p1label":"Service Charge","p2label":"Ad Budget (300/din)","p3label":"Tax","total_label":"Total – 1 Hafta",
        "why_tag":"Jeeyars Kyun?","why_h2":"Hum Sirf <span>Effective Ads</span> Chalate Hain",
        "why_sub":"Hum sirf campaign nahi banate — targeted strategy design karte hain.",
        "w":[("🎯","Targeted Audience","Ideal customers ko precisely target karte hain."),
             ("📊","Roz ki Report","Rozana WhatsApp update — poori transparency."),
             ("⚡","Jaldi Setup","Payment ke 24 ghante mein ad live."),
             ("🔄","A/B Testing","Multiple creatives test karke best ad dhundte hain."),
             ("💬","Muft Mashwara","Pehle business samajhte hain, phir strategy banate hain."),
             ("✅","Nataij Guarantee","7 din mein leads nahi? Campaign muft extend.")],
        "cases_tag":"Case Studies","cases_h2":"Hamare <span>Asli Nataij</span>",
        "cases_sub":"Yeh sirf numbers nahi — asli success stories hain.",
        "how_tag":"Process","how_h2":"Hamara <span>Process Kaise Kaam Karta Hai?</span>",
        "how_sub":"Seedha 5-qadam process.",
        "steps":[("Muft Mashwara Book Karein","Form bharein aur time slot chunein (raat 8-12)."),
                 ("Strategy Call","Business, target audience aur goals discuss karein."),
                 ("Payment & Setup","24 ghante mein campaign live."),
                 ("Roz ki Updates","WhatsApp par rozana report."),
                 ("Nataij & Scaling","7 din baad results review aur scaling plan.")],
        "book_tag":"Appointment","book_h2":"Abhi <span>Slot Book Karein</span>",
        "book_sub":"Mashwara bilkul muft — sirf 30 minute mein poora plan.",
        "choose_date":"📅 Taareekh Chunein","choose_slot":"⏰ Time Slot Chunein",
        "f_name":"Aapka Naam *","f_phone":"Phone / WhatsApp *","f_biz":"Business ki Qisam *",
        "f_biz_ph":"Business type chunein","f_goal":"Aapka Goal",
        "biz_options":["Kapray / Fashion","Khana / Restaurant","Real Estate","Education / Coaching",
                       "Beauty / Salon","Ecommerce Store","Services Business","Doosra"],
        "slot_warn":"⚠️ Pehle date aur time slot chunein!",
        "submit_btn":"🚀 Appointment Confirm Karein – MUFT",
        "form_note":"Koi spam nahi. 100% muft mashwara.",
        "success_title":"✅ Appointment Book Ho Gayi!","success_sub":"WhatsApp confirmation bhejenge. Shukriya! 🎉",
        "faq_tag":"FAQ","faq_h2":"Aam <span>Sawalat</span>",
        "faqs":[("Rs. 3,730 mein kya shamil hai?","7-din ki poori Meta Ads campaign, creative design, targeting, roz ki reports, account manager — sab shamil."),
                ("Nataij ki guarantee?","Haan! 7 din mein nataij nahi toh campaign muft extend."),
                ("Facebook page nahi?","Koi masla nahi! Business Manager bhi setup karenge."),
                ("Payment kaise?","JazzCash, EasyPaisa ya bank transfer."),
                ("Sirf raat kyun?","Din mein existing campaigns manage hoti hain.")],
        "footer":"© 2024 Jeeyars. Tamam huqooq mahfooz.",
    }
}

# ══════════════════════════════════════════════════════
#  SESSION STATE
# ══════════════════════════════════════════════════════
for k,v in [("lang",None),("sel_date",None),("sel_slot",None),
            ("booked",False),("booked_name",""),("booked_date",""),("booked_slot",""),
            ("show_all",False),("admin_in",False)]:
    if k not in st.session_state:
        st.session_state[k] = v

# ══════════════════════════════════════════════════════
#  ROUTING
# ══════════════════════════════════════════════════════
page = st.query_params.get("page","main")

# ══════════════════════════════════════════════════════
#  GLOBAL CSS
# ══════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Nunito:wght@400;600;700;800;900&display=swap');
:root{--bl:#0a3d8f;--bd:#072d6e;--y:#f0e22a;--w:#fff;--g:#f4f6fb;--t:#1a1a2e;}
html,body,[data-testid="stApp"]{font-family:'Nunito',sans-serif!important;background:var(--w)!important;color:var(--t)!important;}
#MainMenu,footer,header{visibility:hidden!important;}[data-testid="stToolbar"]{display:none!important;}
.block-container{padding:0!important;max-width:100%!important;}
[data-testid="stVerticalBlock"]>[data-testid="stVerticalBlock"]{gap:0!important;}
.jy-nav{position:sticky;top:0;z-index:900;background:rgba(7,45,110,0.97);backdrop-filter:blur(10px);
  display:flex;align-items:center;justify-content:space-between;padding:14px 5%;border-bottom:3px solid var(--y);}
.ni{width:42px;height:42px;background:var(--y);border-radius:8px;display:inline-flex;align-items:center;
  justify-content:center;font-family:'Bebas Neue',sans-serif;font-size:22px;color:var(--bd);font-weight:900;}
.nb{font-family:'Bebas Neue',sans-serif;font-size:26px;color:var(--y);letter-spacing:2px;}
.nc{background:var(--y);color:var(--bd);font-weight:900;font-size:14px;padding:10px 20px;border-radius:50px;text-decoration:none;}
.jy-hero{min-height:90vh;background:linear-gradient(135deg,var(--bd) 0%,var(--bl) 60%,#1a56c4 100%);
  display:flex;align-items:center;padding:80px 5%;position:relative;overflow:hidden;}
.jy-hero::before{content:'';position:absolute;top:-100px;right:-100px;width:600px;height:600px;
  background:radial-gradient(circle,rgba(240,226,42,0.15) 0%,transparent 70%);border-radius:50%;}
.jb{display:inline-flex;align-items:center;gap:8px;background:rgba(240,226,42,0.15);
  border:1px solid rgba(240,226,42,0.4);color:var(--y);font-size:13px;font-weight:700;
  padding:8px 18px;border-radius:50px;margin-bottom:24px;}
.bd{width:8px;height:8px;background:var(--y);border-radius:50%;display:inline-block;}
.jh1{font-family:'Bebas Neue',sans-serif;font-size:clamp(52px,7vw,90px);color:var(--w);line-height:1.0;margin-bottom:12px;}
.jh1 span{color:var(--y);}
.jhs{font-size:clamp(16px,2.2vw,20px);color:rgba(255,255,255,0.85);font-weight:600;margin-bottom:32px;line-height:1.7;}
.sn{font-family:'Bebas Neue',sans-serif;font-size:40px;color:var(--y);line-height:1;}
.sl{font-size:12px;color:rgba(255,255,255,0.7);font-weight:600;text-transform:uppercase;letter-spacing:1px;}
.bp{background:var(--y);color:var(--bd);font-weight:900;font-size:18px;padding:18px 40px;border-radius:60px;
  text-decoration:none;display:inline-flex;align-items:center;gap:10px;box-shadow:0 8px 30px rgba(240,226,42,0.4);}
.bs{background:transparent;color:var(--w);font-weight:700;font-size:16px;padding:18px 32px;
  border-radius:60px;border:2px solid rgba(255,255,255,0.4);text-decoration:none;}
.ps{background:var(--y);padding:24px 5%;display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:24px;}
.pl{font-weight:700;font-size:14px;color:var(--bd);}
.pa{font-family:'Bebas Neue',sans-serif;font-size:28px;color:var(--bd);}
.pd{width:1px;height:40px;background:rgba(7,45,110,0.2);}
.pt{font-family:'Bebas Neue',sans-serif;font-size:44px;color:var(--bd);}
.ptl{font-size:13px;font-weight:800;color:var(--bl);text-transform:uppercase;}
.sec{padding:80px 5%;}.secg{background:var(--g);}
.tag{display:inline-block;background:rgba(10,61,143,0.08);color:var(--bl);font-weight:800;
  font-size:12px;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:50px;margin-bottom:16px;}
.h2{font-family:'Bebas Neue',sans-serif;font-size:clamp(36px,5vw,58px);color:var(--t);line-height:1.1;margin-bottom:16px;}
.h2 span{color:var(--bl);}
.sub{font-size:17px;color:#555;max-width:600px;line-height:1.7;margin-bottom:48px;}
.wg{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:24px;}
.wc{background:var(--w);border-radius:20px;padding:36px 28px;border:2px solid #eef1f8;transition:all 0.3s;}
.wc:hover{border-color:var(--bl);transform:translateY(-4px);box-shadow:0 20px 40px rgba(10,61,143,0.1);}
.wi{width:60px;height:60px;background:rgba(10,61,143,0.08);border-radius:16px;display:flex;
  align-items:center;justify-content:center;font-size:28px;margin-bottom:20px;}
.wc h3{font-size:20px;font-weight:800;margin-bottom:10px;}.wc p{font-size:15px;color:#666;line-height:1.6;}
.cc{background:var(--w);border-radius:24px;overflow:hidden;box-shadow:0 4px 20px rgba(0,0,0,0.07);margin-bottom:8px;}
.ch{background:linear-gradient(135deg,var(--bd),var(--bl));padding:24px 28px;color:var(--w);
  display:flex;align-items:flex-start;justify-content:space-between;}
.cn{font-size:13px;font-weight:700;opacity:0.7;text-transform:uppercase;letter-spacing:1px;margin-bottom:6px;}
.cm{font-size:22px;font-weight:800;}
.cbg{background:var(--y);color:var(--bd);font-size:12px;font-weight:900;padding:6px 14px;border-radius:50px;white-space:nowrap;}
.cb{padding:24px 28px;}
.mt{background:var(--g);border-radius:12px;padding:16px;text-align:center;}
.mn{font-family:'Bebas Neue',sans-serif;font-size:32px;color:var(--bl);line-height:1;}
.ml{font-size:12px;font-weight:700;color:#888;text-transform:uppercase;letter-spacing:0.5px;margin-top:4px;}
.cq{font-size:14px;color:#555;line-height:1.6;font-style:italic;border-left:3px solid var(--y);
  padding-left:14px;margin-top:16px;}
.st{display:flex;gap:24px;padding-bottom:36px;}
.stnum{width:50px;height:50px;min-width:50px;background:var(--bl);color:var(--y);
  font-family:'Bebas Neue',sans-serif;font-size:24px;border-radius:50%;display:flex;align-items:center;justify-content:center;}
.stc h3{font-size:20px;font-weight:800;margin-bottom:8px;}.stc p{font-size:15px;color:#666;line-height:1.6;}
.bbg{background:linear-gradient(135deg,#051d4d 0%,#0a3d8f 100%);padding:70px 5% 80px;}
.bbg .tag{background:rgba(255,255,255,0.12);color:var(--y);}
.bbg .h2{color:white;}.bbg .h2 span{color:var(--y);}.bbg .sub{color:rgba(255,255,255,0.65);}
.tb{background:rgba(240,226,42,0.08);border:1.5px solid rgba(240,226,42,0.25);border-radius:14px;
  padding:14px 18px;margin-bottom:20px;font-size:14px;font-weight:600;color:rgba(255,255,255,0.85);line-height:1.6;}
.tb strong{color:var(--y);}
.lbl{font-size:11px;font-weight:900;letter-spacing:2px;text-transform:uppercase;
  color:rgba(255,255,255,0.4);margin-bottom:10px;display:block;}
.fc{background:rgba(255,255,255,0.05);border:1.5px solid rgba(255,255,255,0.12);border-radius:22px;padding:28px 24px;}
.sb2{background:rgba(240,226,42,0.1);border:1.5px solid rgba(240,226,42,0.35);border-radius:12px;
  padding:11px 16px;color:var(--y);font-size:14px;font-weight:800;margin-bottom:14px;}
.wb{background:rgba(252,165,165,0.07);border:1.5px solid rgba(252,165,165,0.25);border-radius:12px;
  padding:11px 16px;color:#fca5a5;font-size:13px;font-weight:700;margin-bottom:14px;}
.sc2{text-align:center;padding:36px 16px;background:rgba(34,197,94,0.07);
  border:1.5px solid rgba(34,197,94,0.25);border-radius:22px;}
.jft{background:var(--bd);color:rgba(255,255,255,0.6);padding:40px 5%;text-align:center;font-size:14px;}
.jft strong{color:var(--y);}
.wa{position:fixed;bottom:28px;right:28px;z-index:800;background:#25d366;color:white;
  width:60px;height:60px;border-radius:50%;display:flex;align-items:center;justify-content:center;
  font-size:30px;box-shadow:0 8px 24px rgba(37,211,102,0.5);text-decoration:none;}

/* ─── BOOKING BUTTONS BASE ─── */
[data-testid="stButton"] button {
  background: rgba(255,255,255,0.08) !important;
  border: 2px solid rgba(255,255,255,0.2) !important;
  color: white !important; border-radius: 12px !important;
  font-weight: 800 !important; font-size: 13px !important;
  white-space: pre-line !important; line-height: 1.35 !important;
  transition: all 0.15s !important; width: 100% !important;
  padding: 10px 4px !important;
}
[data-testid="stButton"] button:hover {
  background: rgba(255,255,255,0.16) !important;
  border-color: rgba(255,255,255,0.5) !important;
  transform: translateY(-1px) !important;
}
[data-testid="stFormSubmitButton"] button {
  background: var(--y) !important; color: var(--bd) !important;
  border: none !important; border-radius: 50px !important;
  font-size: 17px !important; font-weight: 900 !important;
  padding: 16px 20px !important;
  box-shadow: 0 8px 28px rgba(240,226,42,0.35) !important;
}
[data-testid="stFormSubmitButton"] button:hover {
  box-shadow: 0 14px 40px rgba(240,226,42,0.5) !important;
  transform: translateY(-2px) !important;
}
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
[data-baseweb="select"]>div:first-child {
  background: rgba(255,255,255,0.07) !important;
  border: 1.5px solid rgba(255,255,255,0.18) !important;
  color: white !important; border-radius: 12px !important;
  font-size: 15px !important; font-weight: 600 !important;
}
[data-testid="stTextInput"] input::placeholder,
[data-testid="stTextArea"] textarea::placeholder{color:rgba(255,255,255,0.3)!important;}
[data-testid="stTextInput"] input:focus,[data-testid="stTextArea"] textarea:focus{border-color:var(--y)!important;}
[data-baseweb="select"] span,[data-baseweb="select"] div{color:white!important;}
label{color:rgba(255,255,255,0.55)!important;font-size:11px!important;
  font-weight:800!important;text-transform:uppercase!important;letter-spacing:1px!important;}

/* booking columns dark bg */
[data-testid="stHorizontalBlock"]{
  background:linear-gradient(135deg,#051d4d,#0a3d8f)!important;
  padding:4px 5%!important;
}
[data-testid="stHorizontalBlock"]>[data-testid="column"]{background:transparent!important;}
</style>
<a href="https://wa.me/923001234567" class="wa" target="_blank">💬</a>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════
#  ADMIN PANEL
# ══════════════════════════════════════════════════════
def show_admin():
    st.markdown("""
    <style>
    [data-testid="stApp"]{background:#0d1b3e!important;}
    [data-testid="stHorizontalBlock"]{background:transparent!important;padding:0!important;}
    [data-testid="stButton"] button{
      background:var(--y)!important;color:var(--bd)!important;
      border:none!important;border-radius:50px!important;
      font-weight:900!important;font-size:14px!important;padding:12px 20px!important;}
    .ah{background:linear-gradient(135deg,#072d6e,#0a3d8f);padding:18px 5%;
      border-bottom:3px solid #f0e22a;display:flex;align-items:center;justify-content:space-between;}
    .sc3{background:rgba(255,255,255,0.06);border:1.5px solid rgba(255,255,255,0.12);
      border-radius:18px;padding:24px 20px;text-align:center;}
    .sbi{font-family:'Bebas Neue',sans-serif;font-size:52px;line-height:1;}
    .sli{font-size:13px;font-weight:700;color:rgba(255,255,255,0.5);text-transform:uppercase;letter-spacing:1px;margin-top:6px;}
    table{width:100%;border-collapse:collapse;}
    th{background:rgba(240,226,42,0.1);color:#f0e22a;font-size:11px;font-weight:800;
      text-transform:uppercase;letter-spacing:1px;padding:13px 10px;text-align:left;
      border-bottom:1.5px solid rgba(240,226,42,0.2);}
    td{padding:12px 10px;font-size:13px;font-weight:600;color:rgba(255,255,255,0.82);
      border-bottom:1px solid rgba(255,255,255,0.05);}
    tr:hover td{background:rgba(255,255,255,0.025);}
    .xp{background:rgba(251,191,36,0.15);color:#fbbf24;padding:3px 10px;border-radius:50px;font-size:11px;font-weight:800;}
    .xc{background:rgba(34,197,94,0.15);color:#4ade80;padding:3px 10px;border-radius:50px;font-size:11px;font-weight:800;}
    .xx{background:rgba(239,68,68,0.15);color:#f87171;padding:3px 10px;border-radius:50px;font-size:11px;font-weight:800;}
    [data-testid="stSelectbox"]>div>div{background:rgba(255,255,255,0.08)!important;
      border:1.5px solid rgba(255,255,255,0.2)!important;color:white!important;border-radius:10px!important;}
    </style>""", unsafe_allow_html=True)

    if not st.session_state.admin_in:
        st.markdown("<div style='height:80px'></div>", unsafe_allow_html=True)
        _,c,_ = st.columns([1,1.2,1])
        with c:
            st.markdown("""
            <div style="background:rgba(255,255,255,0.06);border:1.5px solid rgba(255,255,255,0.14);
              border-radius:24px;padding:48px 36px;text-align:center;">
              <div style="width:64px;height:64px;background:#f0e22a;border-radius:16px;
                display:flex;align-items:center;justify-content:center;font-size:28px;font-weight:900;
                color:#072d6e;margin:0 auto 16px;">JY</div>
              <div style="font-size:28px;font-weight:900;color:#f0e22a;letter-spacing:3px;margin-bottom:4px;">JEEYARS</div>
              <div style="font-size:15px;color:rgba(255,255,255,0.4);margin-bottom:32px;">🔒 Admin Panel</div>
            </div>""", unsafe_allow_html=True)
            st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
            pwd = st.text_input("Password", type="password", placeholder="Enter admin password")
            st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)
            if st.button("🔓  Login to Admin Panel", use_container_width=True):
                if pwd == ADMIN_PASSWORD:
                    st.session_state.admin_in = True; st.rerun()
                else:
                    st.error("❌ Wrong password!")
        return

    bk = load_bookings()
    total     = len(bk)
    pending   = sum(1 for b in bk if b.get("status")=="Pending")
    confirmed = sum(1 for b in bk if b.get("status")=="Confirmed")
    cancelled = sum(1 for b in bk if b.get("status")=="Cancelled")

    st.markdown("""
    <div class="ah">
      <div style="display:flex;align-items:center;gap:12px;">
        <div style="width:40px;height:40px;background:#f0e22a;border-radius:8px;display:flex;
          align-items:center;justify-content:center;font-size:18px;font-weight:900;color:#072d6e;">JY</div>
        <span style="font-family:'Bebas Neue',sans-serif;font-size:24px;color:#f0e22a;letter-spacing:2px;">JEEYARS ADMIN</span>
      </div>
      <div style="display:flex;align-items:center;gap:14px;">
        <span style="font-size:13px;color:rgba(255,255,255,0.4);">Booking Dashboard</span>
        <a href="/" style="background:rgba(255,255,255,0.1);border:1px solid rgba(255,255,255,0.2);
          color:white;padding:7px 14px;border-radius:50px;text-decoration:none;font-size:13px;font-weight:700;">← Back to Site</a>
      </div>
    </div>""", unsafe_allow_html=True)

    st.markdown("<div style='padding:28px 5%;'>", unsafe_allow_html=True)

    c1,c2,c3,c4 = st.columns(4)
    for col,num,lbl,clr in [(c1,total,"Total Bookings","#f0e22a"),(c2,pending,"Pending","#fbbf24"),
                             (c3,confirmed,"Confirmed","#4ade80"),(c4,cancelled,"Cancelled","#f87171")]:
        with col:
            st.markdown(f'<div class="sc3"><div class="sbi" style="color:{clr};">{num}</div><div class="sli">{lbl}</div></div>', unsafe_allow_html=True)

    st.markdown("<div style='height:24px'></div>", unsafe_allow_html=True)
    st.markdown('<div style="font-size:20px;font-weight:900;color:white;margin-bottom:14px;">📋 All Appointments</div>', unsafe_allow_html=True)

    f1,f2,f3 = st.columns([2,1,1])
    with f1: srch = st.text_input("🔍 Search", placeholder="Name, phone or business...")
    with f2: fst  = st.selectbox("Status Filter", ["All","Pending","Confirmed","Cancelled"])
    with f3: fdt  = st.text_input("Date Filter", placeholder="e.g. 2025-03-07")

    filtered = [b for b in bk
                if (not srch or srch.lower() in b.get("name","").lower()
                    or srch in b.get("phone","") or srch.lower() in b.get("business","").lower())
                and (fst=="All" or b.get("status")==fst)
                and (not fdt or fdt in b.get("date",""))]

    st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

    if not filtered:
        st.markdown("""
        <div style="text-align:center;padding:60px 20px;background:rgba(255,255,255,0.02);
          border-radius:20px;border:1.5px dashed rgba(255,255,255,0.1);">
          <div style="font-size:48px;margin-bottom:14px;">📭</div>
          <div style="font-size:18px;font-weight:800;color:rgba(255,255,255,0.35);">No bookings yet</div>
          <div style="font-size:14px;color:rgba(255,255,255,0.2);margin-top:8px;">Appointments will appear here once clients book</div>
        </div>""", unsafe_allow_html=True)
    else:
        scls = {"Pending":"xp","Confirmed":"xc","Cancelled":"xx"}
        rows = ""
        for i,b in enumerate(reversed(filtered)):
            s  = b.get("status","Pending")
            ph = b.get("phone","").replace("0","",1).replace("-","").replace(" ","")
            rows += f"""<tr>
              <td style="color:rgba(255,255,255,0.3);font-size:11px;">{len(filtered)-i}</td>
              <td><strong style="color:white;">{b.get('name','—')}</strong></td>
              <td><a href="https://wa.me/92{ph}" target="_blank"
                style="color:#25d366;font-weight:700;text-decoration:none;">💬 {b.get('phone','—')}</a></td>
              <td>{b.get('business','—')}</td>
              <td>📅 {b.get('date','—')}</td>
              <td>⏰ {b.get('slot','—')}</td>
              <td style="max-width:150px;color:rgba(255,255,255,0.5);font-size:12px;">{b.get('goal','—')[:45]}{'…' if len(b.get('goal',''))>45 else ''}</td>
              <td style="font-size:11px;color:rgba(255,255,255,0.3);">{b.get('submitted_at','—')}</td>
              <td><span class="{scls.get(s,'xp')}">{s}</span></td>
            </tr>"""
        st.markdown(f"""
        <div style="overflow-x:auto;">
        <table><thead><tr>
          <th>#</th><th>Name</th><th>Phone</th><th>Business</th>
          <th>Date</th><th>Slot</th><th>Goal</th><th>Submitted</th><th>Status</th>
        </tr></thead><tbody>{rows}</tbody></table>
        </div>""", unsafe_allow_html=True)

        st.markdown("<div style='height:24px'></div>", unsafe_allow_html=True)
        st.markdown('<div style="font-size:17px;font-weight:900;color:white;margin-bottom:12px;">✏️ Update Booking Status</div>', unsafe_allow_html=True)
        u1,u2,u3 = st.columns([2,1,1])
        bnames = [f"{b['name']} | {b['date']} {b['slot']}" for b in filtered]
        with u1: sel_b = st.selectbox("Select Booking", bnames if bnames else ["—"])
        with u2: new_s = st.selectbox("New Status", ["Pending","Confirmed","Cancelled"])
        with u3:
            st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
            if st.button("✅ Update") and bnames and sel_b != "—":
                target = filtered[len(filtered)-1 - bnames.index(sel_b)]
                all_bk = load_bookings()
                for j,bkk in enumerate(all_bk):
                    if bkk["name"]==target["name"] and bkk["date"]==target["date"] and bkk["slot"]==target["slot"]:
                        all_bk[j]["status"] = new_s; break
                save_bookings(all_bk)
                st.success(f"✅ Updated to {new_s}"); st.rerun()

    st.markdown('<hr style="border:1px solid rgba(255,255,255,0.07);margin:22px 0;">', unsafe_allow_html=True)
    _,lc,_ = st.columns([3,1,3])
    with lc:
        if st.button("🚪 Logout"):
            st.session_state.admin_in = False; st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown('<div style="text-align:center;padding:16px;font-size:11px;color:rgba(255,255,255,0.15);">Jeeyars Admin — Internal Use Only</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════
#  MAIN SITE
# ══════════════════════════════════════════════════════
def show_main():
    # ── LANGUAGE SELECTION ──
    if st.session_state.lang is None:
        st.markdown("""
        <style>
        [data-testid="stApp"]{background:#0d1b3e!important;}
        [data-testid="stHorizontalBlock"]{background:transparent!important;padding:0!important;}
        [data-testid="stButton"] button{
          background:rgba(255,255,255,0.08)!important;border:1.5px solid rgba(255,255,255,0.18)!important;
          color:white!important;border-radius:14px!important;padding:16px 20px!important;
          font-size:16px!important;font-weight:800!important;width:100%!important;white-space:normal!important;}
        [data-testid="stButton"] button:hover{background:#f0e22a!important;color:#072d6e!important;border-color:#f0e22a!important;}
        </style>""", unsafe_allow_html=True)
        st.markdown("<div style='height:60px'></div>", unsafe_allow_html=True)
        _,cc,_ = st.columns([1,2,1])
        with cc:
            st.markdown("""
            <div style="background:rgba(255,255,255,0.07);border:1.5px solid rgba(255,255,255,0.13);
              border-radius:28px;padding:44px 40px 28px;text-align:center;">
              <div style="width:64px;height:64px;background:#f0e22a;border-radius:16px;display:flex;
                align-items:center;justify-content:center;font-size:28px;font-weight:900;
                color:#072d6e;margin:0 auto 16px;">JY</div>
              <div style="font-size:34px;font-weight:900;color:#f0e22a;letter-spacing:4px;margin-bottom:8px;">JEEYARS</div>
              <p style="font-size:17px;color:rgba(255,255,255,0.9);font-weight:800;margin-bottom:4px;">🌐 Select Your Language</p>
              <p style="font-size:13px;color:rgba(255,255,255,0.4);margin-bottom:28px;">زبان منتخب کریں | Apni Zaban Chunein</p>
            </div>""", unsafe_allow_html=True)
            st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
            if st.button("🇬🇧  English — Continue in English", key="le", use_container_width=True):
                st.session_state.lang="en"; st.rerun()
            st.markdown("<div style='height:5px'></div>", unsafe_allow_html=True)
            if st.button("🇵🇰  اردو — اردو میں جاری رکھیں", key="lu", use_container_width=True):
                st.session_state.lang="ur"; st.rerun()
            st.markdown("<div style='height:5px'></div>", unsafe_allow_html=True)
            if st.button("✍️  Roman Urdu — Roman mein continue karein", key="lr", use_container_width=True):
                st.session_state.lang="ro"; st.rerun()
        st.stop()

    T = TRANSLATIONS[st.session_state.lang]

    with st.sidebar:
        st.markdown("### 🌐 Language")
        lo={"en":"English 🇬🇧","ur":"اردو 🇵🇰","ro":"Roman Urdu ✍️"}
        ch=st.radio("",list(lo.values()),index=list(lo.keys()).index(st.session_state.lang),label_visibility="collapsed")
        nl=[k for k,v in lo.items() if v==ch][0]
        if nl!=st.session_state.lang:
            st.session_state.lang=nl; st.rerun()

    # ── NAVBAR ──
    st.markdown(f"""
    <div class="jy-nav">
      <div style="display:flex;align-items:center;gap:10px;">
        <span class="ni">JY</span><span class="nb">JEEYARS</span>
      </div>
      <a href="#booking" class="nc">{T['nav_cta']}</a>
    </div>""", unsafe_allow_html=True)

    # ── HERO ──
    h=T["hero_h1"].split("|")
    st.markdown(f"""
    <div class="jy-hero" id="top">
      <div style="max-width:650px;z-index:2;position:relative;">
        <div class="jb"><span class="bd"></span> {T['badge']}</div>
        <div class="jh1">{h[0]}<br><span>{h[1]}</span><br>{h[2]}</div>
        <div class="jhs">{T['hero_sub']}</div>
        <div style="display:flex;gap:32px;margin-bottom:40px;flex-wrap:wrap;">
          <div><div class="sn">150+</div><div class="sl">{T['stat1']}</div></div>
          <div><div class="sn">4.8x</div><div class="sl">{T['stat2']}</div></div>
          <div><div class="sn">7</div><div class="sl">{T['stat3']}</div></div>
        </div>
        <div style="display:flex;gap:16px;flex-wrap:wrap;">
          <a href="#booking" class="bp">{T['hero_cta1']}</a>
          <a href="#cases" class="bs">{T['hero_cta2']}</a>
        </div>
      </div>
    </div>""", unsafe_allow_html=True)

    # ── PRICING ──
    st.markdown(f"""
    <div class="ps">
      <div><div class="pl">{T['p1label']}</div><div class="pa">1,000/-</div></div>
      <div class="pd"></div>
      <div><div class="pl">{T['p2label']}</div><div class="pa">2,100/-</div></div>
      <div class="pd"></div>
      <div><div class="pl">{T['p3label']}</div><div class="pa">630/-</div></div>
      <div class="pd"></div>
      <div><div class="ptl">{T['total_label']}</div><div class="pt">Rs. 3,730</div></div>
    </div>""", unsafe_allow_html=True)

    # ── WHY ──
    wc="".join([f'<div class="wc"><div class="wi">{ic}</div><h3>{tt}</h3><p>{pp}</p></div>' for ic,tt,pp in T["w"]])
    st.markdown(f"""
    <div class="sec" id="why">
      <span class="tag">{T['why_tag']}</span>
      <div class="h2">{T['why_h2']}</div>
      <div class="sub">{T['why_sub']}</div>
      <div class="wg">{wc}</div>
    </div>""", unsafe_allow_html=True)

    # ── CASES ──
    st.markdown(f"""
    <div class="sec secg" id="cases">
      <span class="tag">{T['cases_tag']}</span>
      <div class="h2">{T['cases_h2']}</div>
      <div class="sub">{T['cases_sub']}</div>
    </div>""", unsafe_allow_html=True)
    visible=CASE_STUDIES if st.session_state.show_all else CASE_STUDIES[:3]
    cols=st.columns(3)
    for i,c in enumerate(visible):
        with cols[i%3]:
            mh="".join([f'<div class="mt"><div class="mn">{m[0]}</div><div class="ml">{m[1]}</div></div>' for m in c["metrics"]])
            st.markdown(f"""
            <div class="cc">
              <div class="ch"><div><div class="cn">{c['niche']}</div><div class="cm">{c['name']}</div></div>
              <span class="cbg">{c['badge']}</span></div>
              <div class="cb">
                <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:16px;">{mh}</div>
                <div class="cq">"{c['quote']}"</div>
              </div>
            </div>""", unsafe_allow_html=True)
    st.markdown("<div style='background:#f4f6fb;padding:0 0 36px;text-align:center;'>", unsafe_allow_html=True)
    _,mc,_=st.columns([2,1,2])
    with mc:
        lbl="🔼 Show Less" if st.session_state.show_all else "👁 See More Cases"
        if st.button(lbl,use_container_width=True):
            st.session_state.show_all=not st.session_state.show_all; st.rerun()
    st.markdown("</div>",unsafe_allow_html=True)

    # ── STEPS ──
    sh="".join([f'<div class="st"><div class="stnum">{i+1}</div><div class="stc"><h3>{s[0]}</h3><p>{s[1]}</p></div></div>' for i,s in enumerate(T["steps"])])
    st.markdown(f"""
    <div class="sec" id="how">
      <span class="tag">{T['how_tag']}</span>
      <div class="h2">{T['how_h2']}</div>
      <div class="sub">{T['how_sub']}</div>
      <div style="max-width:700px;">{sh}</div>
    </div>""", unsafe_allow_html=True)

    # ══════════════════════════════════════════
    #  BOOKING
    # ══════════════════════════════════════════
    st.markdown(f"""
    <div class="bbg" id="booking">
      <span class="tag">{T['book_tag']}</span>
      <div class="h2">{T['book_h2']}</div>
      <div class="sub">{T['book_sub']}</div>
    </div>""", unsafe_allow_html=True)

    today=datetime.today()
    dates=[(today+timedelta(days=i)) for i in range(7)]

    book_left, book_right = st.columns([1,1], gap="large")

    with book_left:
        st.markdown(f"""
        <div class="tb">
          🕗 &nbsp;Sessions available: <strong>8:00 PM – 12:00 AM</strong><br>
          Each session is <strong>30 minutes</strong>.
        </div>
        <span class="lbl">{T['choose_date']}</span>""", unsafe_allow_html=True)

        # ── DATE BUTTONS — pure st.button with inline CSS per active state ──
        dc = st.columns(4)
        for i,d in enumerate(dates):
            is_sel = st.session_state.sel_date == d.strftime("%Y-%m-%d")
            with dc[i%4]:
                # inject yellow style for this specific button position when active
                if is_sel:
                    st.markdown(f"""<style>
                    [data-testid="stHorizontalBlock"]:nth-of-type(1) [data-testid="column"]:nth-child({(i%4)+1}) button,
                    [data-testid="stHorizontalBlock"] [data-testid="column"]:nth-child({(i%4)+1}) [data-testid="stButton"] button
                    {{ background:#f0e22a!important;color:#072d6e!important;border:2px solid #f0e22a!important;
                       font-weight:900!important;box-shadow:0 4px 16px rgba(240,226,42,0.45)!important; }}
                    </style>""", unsafe_allow_html=True)
                if st.button(f"{d.strftime('%b %d')}\n{d.strftime('%a')}", key=f"d{i}", use_container_width=True):
                    st.session_state.sel_date = d.strftime("%Y-%m-%d")
                    st.session_state.sel_slot = None
                    st.rerun()

        st.markdown(f'<span class="lbl" style="margin-top:16px;">{T["choose_slot"]}</span>', unsafe_allow_html=True)

        # ── SLOT BUTTONS ──
        sc = st.columns(2)
        for i,slot in enumerate(SLOTS):
            is_sel = st.session_state.sel_slot == slot
            with sc[i%2]:
                if is_sel:
                    st.markdown(f"""<style>
                    [data-testid="stHorizontalBlock"] [data-testid="column"]:nth-child({(i%2)+1}) [data-testid="stButton"] button
                    {{ background:#f0e22a!important;color:#072d6e!important;border:2px solid #f0e22a!important;
                       font-weight:900!important;font-size:14px!important;padding:13px 6px!important;
                       box-shadow:0 4px 16px rgba(240,226,42,0.4)!important; }}
                    </style>""", unsafe_allow_html=True)
                if st.button(slot, key=f"s{i}", use_container_width=True):
                    st.session_state.sel_slot = slot
                    st.rerun()

    with book_right:
        st.markdown('<div class="fc">', unsafe_allow_html=True)
        if st.session_state.booked:
            st.markdown(f"""
            <div class="sc2">
              <div style="font-size:56px;margin-bottom:12px;">🎉</div>
              <div style="font-size:22px;font-weight:900;color:#4ade80;margin-bottom:14px;">{T['success_title']}</div>
              <div style="background:rgba(255,255,255,0.06);border:1.5px solid rgba(255,255,255,0.12);
                border-radius:14px;padding:14px 16px;margin:0 0 14px;color:white;font-size:15px;font-weight:700;line-height:1.8;">
                👤 &nbsp;{st.session_state.booked_name}<br>
                📅 &nbsp;{st.session_state.booked_date} &nbsp;⏰ {st.session_state.booked_slot}
              </div>
              <p style="color:rgba(255,255,255,0.6);font-size:14px;line-height:1.7;">{T['success_sub']}</p>
            </div>""", unsafe_allow_html=True)
        else:
            if st.session_state.sel_date and st.session_state.sel_slot:
                st.markdown(f'<div class="sb2">📅 &nbsp;{st.session_state.sel_date} &nbsp;&nbsp;⏰ &nbsp;{st.session_state.sel_slot}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="wb">⚠️ &nbsp;{T["slot_warn"]}</div>', unsafe_allow_html=True)

            with st.form("bform", clear_on_submit=True):
                name  = st.text_input(T["f_name"],  placeholder="Full Name")
                phone = st.text_input(T["f_phone"], placeholder="03XX-XXXXXXX")
                biz   = st.selectbox(T["f_biz"], [T["f_biz_ph"]]+T["biz_options"])
                goal  = st.text_area(T["f_goal"], placeholder="What do you want to achieve?", height=88)
                sub   = st.form_submit_button(T["submit_btn"], use_container_width=True)
                st.markdown(f'<p style="text-align:center;font-size:12px;color:rgba(255,255,255,0.28);margin-top:8px;">{T["form_note"]}</p>', unsafe_allow_html=True)
                if sub:
                    if not name or not phone or biz==T["f_biz_ph"] or not st.session_state.sel_date or not st.session_state.sel_slot:
                        st.error(T["slot_warn"])
                    else:
                        new_booking = {
                            "name":name,"phone":phone,"business":biz,"goal":goal,
                            "date":st.session_state.sel_date,"slot":st.session_state.sel_slot,
                            "submitted_at":datetime.now().strftime("%Y-%m-%d %H:%M"),"status":"Pending"
                        }
                        all_bk = load_bookings()
                        all_bk.append(new_booking)
                        save_bookings(all_bk)
                        st.session_state.booked=True
                        st.session_state.booked_name=name
                        st.session_state.booked_date=st.session_state.sel_date
                        st.session_state.booked_slot=st.session_state.sel_slot
                        st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    # ── FAQ ──
    st.markdown(f"""
    <div class="sec" id="faq">
      <span class="tag">{T['faq_tag']}</span>
      <div class="h2">{T['faq_h2']}</div>
    </div>""", unsafe_allow_html=True)
    _,fc,_=st.columns([1,2,1])
    with fc:
        for q,a in T["faqs"]:
            with st.expander(q):
                st.markdown(f'<p style="font-size:15px;color:#555;line-height:1.7;">{a}</p>', unsafe_allow_html=True)

    # ── FOOTER ──
    st.markdown(f"""
    <div class="jft">
      <p><strong>Jeeyars</strong> — Facebook & Instagram Ads Specialists</p>
      <p style="margin-top:8px;">{T['footer']}</p>
      <p style="margin-top:14px;font-size:12px;opacity:0.25;">
        <a href="?page=admin" style="color:#f0e22a;text-decoration:none;">🔒 Admin Panel</a>
      </p>
    </div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════
#  ROUTER
# ══════════════════════════════════════════════════════
if page == "admin":
    show_admin()
else:
    show_main()
