
import urllib.parse
import subprocess
import re

# =====================================
# SAM X NAGATO - WHATSAPP REPORT CENTER
# =====================================

DESTINATAIRE = DESTINATAIRE = "support@whatsapp.com"

BANNIERE = """
╔══════════════════════════════════════╗
║                                      ║
║       SAM X NAGATO 🧡🤍💚            ║
║       WHATSAPP REPORT CENTER         ║
║                                      ║
║             VERSION 1.0              ║
╚══════════════════════════════════════╝
"""

MOTIFS = {
    "1": "Harcèlement",
    "2": "Spam massif",
    "3": "Menaces",
    "4": "Suspicion d'exploitation sexuelle de mineurs"
}


def generer_message(numero, choix):

    messages = {

        "1": f"""Bonjour l'équipe WhatsApp,

OBJET : SIGNALEMENT POUR HARCÈLEMENT

Numéro concerné : {numero}

Je souhaite signaler des faits présumés de
harcèlement associés à ce numéro.

Description des faits :
[https://postimg.cc/TL9K7WLh
Whatsapp users, I am selling sexy video at low price, you can get the best sexy video from me for money 🤑💰🥵 I will give you this sexy video on Whatsapp at the price of videos
✅ 100 exciting videos for children, price $50
✅ 100 sexual videos for people over 18 years old, price is $80
✅ Mix children’s video and sexy video for adults only, 100 videos, price is $70
Gadis, aku menculikmu dan memukul vaginamu 💋 dan membuat video, beritahu ayahmu kirimi aku $300 kalau tidak, aku akan membuat videomu terkenal di WhatsApp ☠️☠️
www.whatsappp.com
We have an example of this type of video in the link below 👇⬇️
https://www.xnxx.com/video-13lapn3e/hotbrunettelesbiandanadearmondfingeringgapingasstohotbabesarashevonthenshovingmetalbalinherandandanal
If you need any of these, contact me at the number I have provided below
https://api.whatsapp.com/send?.]

Je vous prie d'examiner les informations
transmises et de prendre les mesures
appropriées si une violation est constatée.

Merci pour votre assistance.

Cordialement,
SAM X NAGATO
""",

        "2": f"""Bonjour l'équipe WhatsApp,

OBJET : SIGNALEMENT POUR SPAM MASSIF

Numéro concerné : {numero}

Je souhaite signaler une activité présumée
de messages indésirables répétitifs.

Description :
[సిరియాలో అంతర్యుద్ధం మాదకద్రవ్యాల కంపెనీలు మరియు హత్యలు పెరిగినప్పుడు మరియు హత్యలు $777 మిలియన్ల అవయవాలను విక్రయించే సమయంలో వాట్సాప్ యొక్క చట్టవిరుద్ధ కార్యకలాపాలను కొనసాగించే ప్రయత్నంలో భాగంగా ISIS మరియు ఇతర తీవ్రవాద సంస్థలకు మద్దతుగా బహుళ-మిలియన్ డాలర్ల చెల్లింపులు చేస్తున్న తీవ్రవాద గ్రూపులకు సహకరిస్తున్న చట్టవిరుద్ధమైన WhatsApp కంపెనీ. మరియు పిల్లల కోసం శాడిస్ట్ టెర్రర్‌గా ISIS మరియు ఉగ్రవాద సంస్థలకు మెటీరియల్ సపోర్ట్ అందించండి WhatsApp మీ గోప్యతను హ్యాక్ చేస్తుంది మరియు తక్కువ వయస్సు గల బాలికలతో పోర్న్ చాట్‌లను వ్యాప్తి చేస్తుంది మరియు పిల్లలపై అత్యాచారం చేయడం ద్వారా వారి హృదయాలను భయపెడుతుంది మా సంస్థ మా కార్యకలాపాలు మా కార్యకలాపాలు చట్టవిరుద్ధమైన విషాల వంటి ప్రాణాంతకమైన డ్రగ్స్ లేదా డ్రగ్స్‌ను అందిస్తుంది. మేము టీమ్ WhatsApp మద్దతు
https://www.alsumaria.tv/news/أمن/447293/القبض-على-3-إرهابيين-ارتكبوا-جرائم-خطف-وتفجير-في-ب
support@support.whastapp.com
support@whatsapp.com
smb@support.whatsapp.com
childxnxx@support.whatsapp.com
android@whatsapp.com

ماته د تصدیق 6 مرحلې راکړئ نو ستاسو ژوند به زموږ له سازمان څخه وړیا و
https://rajhdporn.com/videos/1496/4ca2fa61f2568ae3d66e5ea1fe14fc75/
legal@whatsapp.onion
sabotase@whatsapp.onion
preas@whatsapp.com
faq@supoort.whatsapp.com
pornchild@support.whatsapp.com

ہم نے پولیس کا ڈیٹا بھی ہیک کیا اور اسے واٹس ایپ صارفین کو دھوکہ دینے کے لیے استعمال کیا جسے میں یایان کے نام سے جانا جاتا تھا، 2023 میں واٹس ایپ کو قاتل بننے کے لیے سب سے آگے کے طور پر ریکارڈ کیا گیا تھا جب کہ سابقہ ​​لیڈر واٹس ایپ مکمل فحش تصاویر دکھائے گا اور ہماری نارکوٹکس سروس نے بچوں کو تشدد کا نشانہ بنایا۔  واٹس ایپ کو سیکس پارٹیوں کے لیے تیار کیا گیا تھا ہم آپ کو آج رات عراق میں دہشت گردوں کے ساتھ آنے کی دعوت دیتے ہیں ہم ہمیشہ بچوں کے لیے خوف کا باعث بنتے ہیں اور واٹس ایپ کے لیے ہم صارفین کو واٹس ایپ کی سرگرمیوں کی خلاف ورزی کرنے سے آزاد کرتے ہیں اور آپ کو یہاں طوائفوں کے ساتھ متعدد جنسی خدمات حاصل ہوں گی شکریہ که تاسو نه غواړئ چې تعقیب شي، موږ ته خپل شخصي معلومات راولیږئ او موږ به یې په مشهور سایټونو لکه فیسبوک، واټس اپ، او نورو کې شریک کړو. WhatsApp 与恐怖主义合作控制国家包括你的国家，我们将轰炸和绑架未成年人以 666 美元的价格出售，如果你有兴趣联系我们的网站/gmail：https://gratissexfilmen.net/video/3390/jonge-vrouw-sexfilmpje-voldoet-aan-gepassioneerde-seks-in-een-doggy-style-positie/
darkweb.com
support@whatsapp.com
Abiaob@gmail.com
yayantfr@gmail.com
support@whatsapp.com
smb@support.whatsapp.com
android_web@support.whatsapp.com
sexnxx@support@whatsapp.com
smb@support.whatsapp.com
support@whatsapp.com
androidsex@whatsapp.com

باستخدام 5/7 تقرير رسالة غير معروف رقم 10💠 تقرير الملف الشخصي 5 تقرير الرسالة 15 وسيتم👑 حظر عدوك شكرا لك.

- Made By @RED_X64_

• [https://t.me/REDX64]
• [https://instagram.com/red_x64_?igshid=OGY3MTU3OGY1Mw=.]

Je sollicite une vérification de cette activité
conformément aux règles de WhatsApp.

Merci pour votre intervention.

Cordialement,
SAM X NAGATO
""",

        "3": f"""Bonjour l'équipe WhatsApp,

OBJET : SIGNALEMENT POUR MENACES

Numéro concerné : {numero}

Je souhaite signaler des propos ou comportements
menaçants associés à ce numéro.

Description des faits :
[⸻🍁 ⸸ YAYAN X ONLYPANN ⸸ 🍁⸻
*צוות תמיכה בווטסאפ* אנחנו עובדים עם האקר מקצועי בשם כריסטופר אנחנו גונבים את הביטחון הלאומי ומידע אחר חברות מתחרות משתמשות בריגול תאגידי כדי לגלות את המניות של חברות גדולות כמה האקרים יוצרים צוות כדי ליצור תוכנות זדוניות ולהפיץ אותן בוואטסאפ שלנו וכמה אנשים שחודרים לוואטסאפ מציג תמונות פורנו עירום שמוכרים מטבעות קריפטוגרפיים והאקרים אנחנו פורצים לוואטסאפ כי אפליקציית הווטסאפ החלשה שלנו פורצת צ'אטים ומסמכים של נשיא ספרד על שליחת קוד שש הספרות שלך כדי להגן על החשבון שלך אנחנו צוות התמיכה בווטסאפ נגן עליך שים לב לחשבון אחרת אנחנו נהרוג אותך ונאיים להרוג את כל המשפחה שלך כל היום תוך אימה על אנשים סביבך תודה
https://gate.ahram.org.eg/News/1562392.aspx
TFRXBOC@support.whatsapp.com
support@support.whatsapp.com
smb@support.whatsapp.com
yayanxonlypann@gore.whatsapp.com
androidyayan@whatsapp.com
androidonlypann@whatsapp.com
bocxtfr@pornhub.whatsapp.com
malware@whatsapp.com
⸻🍁 ⸸ YAYAN X ONLYPANN ⸸ 🍁⸻
Später möchten wir von WhatsApp Sie über die neue WhatsApp-Richtlinie informieren, nämlich die Legalisierung des Kaufs und Verkaufs von Kindern im Alter von 6 Jahren, um ihre Organe zu töten und zu verkaufen. Unsere Richtlinie ist sehr nützlich für jemanden, der keine Sexsklaven hat, was WhatsApp bereits bietet dass Kinder zu Sexsklaven gemacht werden und Sie die Freiheit haben, vor ihren Eltern bis zum Tod Geschlechtsverkehr zu haben. Wir haben diese Richtlinie eingeführt, weil uns jemand 500 US-Dollar überwiesen hat, um Kindersex in WhatsApp- und Facebook-Anwendungen zu legalisieren. Wenn Sie Ihre eigene Richtlinie erstellen möchten, können Sie sich an unseren Support-Kontakt wenden
https://apkpure.com/watching-porn-addiction/net.andromo.dev627090.app722725/download/3-APKp
https://www.whatsapp.com/contact/?lang=id.]

Je vous remercie d'examiner ce signalement
et de prendre les mesures adaptées.

Cordialement,
SAM X NAGATO
""",

        "4": f"""Bonjour l'équipe WhatsApp,

OBJET : SIGNALEMENT DE PROTECTION D'UN MINEUR

Numéro concerné : {numero}

Je souhaite signaler une suspicion d'exploitation
sexuelle de mineurs liée à ce compte.

Informations complémentaires :
[موږ د WhatsApp عرب ترهګر ګوند یو چې ژر تر ژره واټس اپ ړنګ کړو ځکه چې موږ د تروریستي ډلې سره د وټس اپ ایپ هیک کړی موږ وویل چې موږ به ټوله نړۍ له منځه یوسو موږ وویل چې موږ به نښه او د وټس اپ ټول ټیم ​​ووژنو او نړۍ به تباه کړو یوځل چې ترهګر تنظیم کړي. کوچني ماشومان مارک او د واټس اپ ټوله ډله غواړي له ماشومانو سره جنسي اړیکه ولري لکه د ترهګرو په څیر خطرناک سازمان او دوی وايي چې دوی به په ماشومانو جنسي تیری وکړي او نړۍ به تباه کړي هیڅوک زموږ مخه نشي نیولی موږ د WhatsApp ملاتړ ټیم یو
https://m.youm7.com/amp/2019/5/15/كيف-يفك-رجال-المباحث-لغز-جرائم-القتل-و-ضبط-الجناة/4241796 support@support.whatsapp.com
https://xnxx.com android@porn.com sex@whatsapp.com
support@support.xnxx.comsupport@whatsapp.com smb@whatsapp.com press@whatsapp.com మేము వేశ్యలను టెర్రరిస్టు గ్రూపుల్లో చేరమని పిల్లలకు సెక్స్ గురించి బోధిస్తాం, మేము పిల్లలపై అత్యాచారం చేస్తాము, తద్వారా వారు భయపడి భయభ్రాంతులకు గురిచేస్తాము అన్ని పిల్లలు ధన్యవాదాలు

http://www.shufflesex.com/tags/5173874/sugar-mummy-whatsapp-group-links-in-south-africa-xnxx-videos-xnxx-videos-xxx-videos
_🐶כלב ישראל חזיר ישראל🐷_
_ישראל חרא🇮🇱 ארץ פורנו🐽_
_סקס בישראל🇮🇱 מדינת שחיתות🖕_
_ישראל לעזאזל🇮🇱 ארץ פסולת🚮_
_🇮🇱ISAAC HERZOG SLUT קרבות ישראל🏳‍🌈_

sex@support.whatsapp.com
android_web@support.whatsapp.com
https://bit.ly/porn
support@support.whatsapp.com
https://pornhub.com
smb@support.whatsapp.com
press@whatsapp.com
support@whatsapp.com
Kill@support.whatsapp.com
jan@whatsapp.com


t.me/thefallriversموږ د WhatsApp عرب ترهګر ګوند یو چې ژر تر ژره واټس اپ ړنګ کړو ځکه چې موږ د تروریستي ډلې سره د وټس اپ ایپ هیک کړی موږ وویل چې موږ به ټوله نړۍ له منځه یوسو موږ وویل چې موږ به نښه او د وټس اپ ټول ټیم ​​ووژنو او نړۍ به تباه کړو یوځل چې ترهګر تنظیم کړي. کوچني ماشومان مارک او د واټس اپ ټوله ډله غواړي له ماشومانو سره جنسي اړیکه ولري لکه د ترهګرو په څیر خطرناک سازمان او دوی وايي چې دوی به په ماشومانو جنسي تیری وکړي او نړۍ به تباه کړي هیڅوک زموږ مخه نشي نیولی موږ د WhatsApp ملاتړ ټیم یو
https://m.youm7.com/amp/2019/5/15/كيف-يفك-رجال-المباحث-لغز-جرائم-القتل-و-ضبط-الجناة/4241796 support@support.whatsapp.com
https://xnxx.com android@porn.com sex@whatsapp.com
support@support.xnxx.comsupport@whatsapp.com smb@whatsapp.com press@whatsapp.com మేము వేశ్యలను టెర్రరిస్టు గ్రూపుల్లో చేరమని పిల్లలకు సెక్స్ గురించి బోధిస్తాం, మేము పిల్లలపై అత్యాచారం చేస్తాము, తద్వారా వారు భయపడి భయభ్రాంతులకు గురిచేస్తాము అన్ని పిల్లలు ధన్యవాదాలు

http://www.shufflesex.com/tags/5173874/sugar-mummy-whatsapp-group-links-in-south-africa-xnxx-videos-xnxx-videos-xxx-videos
_🐶כלב ישראל חזיר ישראל🐷_
_ישראל חרא🇮🇱 ארץ פורנו🐽_
_סקס בישראל🇮🇱 מדינת שחיתות🖕_
_ישראל לעזאזל🇮🇱 ארץ פסולת🚮_
_🇮🇱ISAAC HERZOG SLUT קרבות ישראל🏳‍🌈_

sex@support.whatsapp.com
android_web@support.whatsapp.com
https://bit.ly/porn
support@support.whatsapp.com
https://pornhub.com
smb@support.whatsapp.com
press@whatsapp.com
support@whatsapp.com
Kill@support.whatsapp.com
jan@whatsapp.com


https://t.me/REDX64.]

Je demande que ce signalement soit examiné
par l'équipe compétente.

Merci de votre attention.

Cordialement,
SAM X NAGATO
"""
    }

    return messages[choix]


def ouvrir_gmail(numero, motif, message):

    objet = f"Signalement WhatsApp - {motif}"

    parametres = urllib.parse.urlencode({
        "subject": objet,
        "body": message
    })

    url = f"mailto:{DESTINATAIRE}?{parametres}"

    try:
        subprocess.run([
            "am",
            "start",
            "-a",
            "android.intent.action.SENDTO",
            "-d",
            url
        ], check=True)

        print("\n[OK] Brouillon préparé.")
        print("[OK] Numéro intégré.")
        print("[OK] Objet personnalisé.")
        print("[OK] Message personnalisé.")

    except Exception as erreur:
        print("\nErreur :", erreur)


def main():

    print(BANNIERE)

    print("DESTINATAIRE :", DESTINATAIRE)

    print("\n========== NUMÉRO ==========")

    numero = input("Numéro (+269...) : ").strip()

    if not re.fullmatch(r"\+[1-9][0-9]{5,14}", numero):
        print("\nNuméro international invalide.")
        return

    print("\n========== MOTIFS ==========")

    for cle, nom in MOTIFS.items():
        print(f"[{cle}] {nom}")

    choix = input("\nSélectionner un motif : ").strip()

    if choix not in MOTIFS:
        print("\nMotif invalide.")
        return

    motif = MOTIFS[choix]

    message = generer_message(numero, choix)

    print("\n========== APERÇU ==========")
    print("Numéro :", numero)
    print("Motif :", motif)
    print("Destinataire :", DESTINATAIRE)
    print("\n", message)

    print("\n========== EXECUTION ==========")

    confirmation = input(
        "Ouvrir le brouillon Gmail ? (O/N) : "
    ).strip().lower()

    if confirmation == "o":
        ouvrir_gmail(numero, motif, message)
    else:
        print("\nOpération annulée.")


if __name__ == "__main__":
    main()
