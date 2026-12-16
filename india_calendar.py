"""Published and calculated observances used to theme a selected Gregorian day in India."""

from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from functools import lru_cache

from faith_calendar import CALENDAR_YEARS, FAITH_SOURCES, MOON_SIGHTING, christian_dates, islamic_dates

IST = timezone(timedelta(hours=5, minutes=30))
CHRISTMAS_SAMPLE = date(2026, 12, 25)

CENTRAL_CALENDAR = "https://www.iirs.gov.in/holidaycalender/"
RESTRICTED_CALENDARS = {
    2026: "https://cag.gov.in/en/pages/single/page-defence-new-delhi-holidaylist",
    2027: "https://cdnbbsr.s3waas.gov.in/s3kv05c620bb840f3c37721275743f5e1a/uploads/2026/12/2026120276.pdf",
}

NAMES = {
    "new-year": ("New Year’s Day", "नव वर्ष"),
    "sankranti": ("Makar Sankranti", "मकर संक्रांति"),
    "pongal": ("Pongal / Magh Bihu", "पोंगल / माघ बिहू"),
    "republic-day": ("Republic Day", "गणतंत्र दिवस"),
    "basant-panchami": ("Basant Panchami", "बसंत पंचमी"),
    "shivratri": ("Maha Shivratri", "महाशिवरात्रि"),
    "holi": ("Holi", "होली"),
    "eid": ("Eid al-Fitr", "ईद-उल-फ़ित्र"),
    "ugadi": ("Ugadi / Gudi Padwa", "उगादी / गुड़ी पड़वा"),
    "ram-navami": ("Ram Navami", "राम नवमी"),
    "mahavir-jayanti": ("Mahavir Jayanti", "महावीर जयंती"),
    "good-friday": ("Good Friday", "गुड फ्राइडे"),
    "easter": ("Easter", "ईस्टर"),
    "vaisakhi": ("Vaisakhi / Vishu", "वैसाखी / विषु"),
    "bohag-bihu": ("Bohag Bihu", "बोहाग बिहू"),
    "buddha-purnima": ("Buddha Purnima", "बुद्ध पूर्णिमा"),
    "bakrid": ("Eid al-Adha", "ईद-उल-अज़हा"),
    "muharram": ("Ashura (Muharram)", "आशूरा (मुहर्रम)"),
    "rath-yatra": ("Rath Yatra", "रथ यात्रा"),
    "independence-day": ("Independence Day", "स्वतंत्रता दिवस"),
    "milad": ("Milad-un-Nabi", "मीलाद-उन-नबी"),
    "onam": ("Onam", "ओणम"),
    "raksha-bandhan": ("Raksha Bandhan", "रक्षा बंधन"),
    "janmashtami": ("Janmashtami", "जन्माष्टमी"),
    "ganesh-chaturthi": ("Ganesh Chaturthi", "गणेश चतुर्थी"),
    "gandhi-jayanti": ("Gandhi Jayanti", "गांधी जयंती"),
    "durga-puja": ("Durga Puja", "दुर्गा पूजा"),
    "dussehra": ("Dussehra", "दशहरा"),
    "diwali": ("Diwali", "दिवाली"),
    "bhai-dooj": ("Bhai Dooj", "भाई दूज"),
    "chhath": ("Chhath Puja", "छठ पूजा"),
    "guru-nanak-jayanti": ("Guru Nanak Jayanti", "गुरु नानक जयंती"),
    "christmas": ("Christmas", "क्रिसमस"),
    "epiphany": ("Epiphany", "प्रभु प्रकाश पर्व"),
    "orthodox-christmas": ("Orthodox Christmas (Old Calendar)", "ऑर्थोडॉक्स क्रिसमस (पुराना कैलेंडर)"),
    "candlemas": ("Candlemas", "प्रभु के समर्पण का पर्व"),
    "saint-joseph": ("Feast of Saint Joseph", "संत जोसेफ का पर्व"),
    "annunciation": ("Annunciation", "प्रभु के जन्म की घोषणा का पर्व"),
    "nativity-john-baptist": ("Birth of Saint John the Baptist", "संत योहन बपतिस्ता का जन्म पर्व"),
    "saints-peter-paul": ("Feast of Saints Peter and Paul", "संत पेत्रुस और पौलुस का पर्व"),
    "saint-thomas": ("Feast of Saint Thomas the Apostle", "संत थोमस प्रेरित का पर्व"),
    "assumption": ("Assumption of Mary", "मरियम के स्वर्गारोहण का पर्व"),
    "nativity-mary": ("Nativity of Mary", "माता मरियम का जन्म पर्व"),
    "holy-cross": ("Feast of the Holy Cross", "पवित्र क्रूस का पर्व"),
    "all-saints": ("All Saints’ Day", "सभी संतों का पर्व"),
    "all-souls": ("All Souls’ Day", "मृत आत्माओं का स्मरण दिवस"),
    "saint-francis-xavier": ("Feast of Saint Francis Xavier", "संत फ्रांसिस जेवियर का पर्व"),
    "immaculate-conception": ("Immaculate Conception", "मरियम के निष्कलंक गर्भागमन का पर्व"),
    "christmas-eve": ("Christmas Eve", "क्रिसमस की पूर्व संध्या"),
    "saint-stephen": ("Saint Stephen’s Day", "संत स्टीफन का पर्व"),
    "ash-wednesday": ("Ash Wednesday", "राख बुधवार"),
    "palm-sunday": ("Palm Sunday", "खजूर रविवार"),
    "maundy-thursday": ("Maundy Thursday", "पवित्र गुरुवार"),
    "holy-saturday": ("Holy Saturday", "पवित्र शनिवार"),
    "easter-monday": ("Easter Monday", "ईस्टर सोमवार"),
    "divine-mercy": ("Divine Mercy Sunday", "दिव्य दया रविवार"),
    "ascension": ("Ascension Day", "प्रभु के स्वर्गारोहण का पर्व"),
    "pentecost": ("Pentecost", "पिन्तेकोस्त"),
    "trinity-sunday": ("Trinity Sunday", "पवित्र त्रिएक रविवार"),
    "corpus-christi": ("Corpus Christi", "प्रभु के पवित्र शरीर और रक्त का पर्व"),
    "sacred-heart": ("Sacred Heart of Jesus", "येसु के पवित्र हृदय का पर्व"),
    "christ-the-king": ("Christ the King Sunday", "ख्रीस्त राजा रविवार"),
    "advent": ("First Sunday of Advent", "आगमन काल का पहला रविवार"),
    "orthodox-clean-monday": ("Orthodox Clean Monday", "ऑर्थोडॉक्स उपवास का पहला सोमवार"),
    "orthodox-palm-sunday": ("Orthodox Palm Sunday", "ऑर्थोडॉक्स खजूर रविवार"),
    "orthodox-holy-thursday": ("Orthodox Holy Thursday", "ऑर्थोडॉक्स पवित्र गुरुवार"),
    "orthodox-good-friday": ("Orthodox Good Friday", "ऑर्थोडॉक्स गुड फ्राइडे"),
    "orthodox-holy-saturday": ("Orthodox Holy Saturday", "ऑर्थोडॉक्स पवित्र शनिवार"),
    "orthodox-easter": ("Orthodox Easter", "ऑर्थोडॉक्स ईस्टर"),
    "orthodox-bright-monday": ("Orthodox Bright Monday", "ऑर्थोडॉक्स ईस्टर सोमवार"),
    "orthodox-ascension": ("Orthodox Ascension", "ऑर्थोडॉक्स प्रभु का स्वर्गारोहण पर्व"),
    "orthodox-pentecost": ("Orthodox Pentecost", "ऑर्थोडॉक्स पिन्तेकोस्त"),
    "islamic-new-year": ("Islamic New Year", "इस्लामी नव वर्ष"),
    "arbaeen": ("Arbaeen / Chehlum", "अरबईन / चेहल्लुम"),
    "hazrat-ali": ("Hazrat Ali’s Birthday", "हज़रत अली का जन्मदिन"),
    "shab-e-miraj": ("Shab-e-Miraj", "शब-ए-मेराज"),
    "shab-e-barat": ("Shab-e-Barat", "शब-ए-बरात"),
    "ramadan": ("Ramadan", "रमज़ान"),
    "ramadan-ongoing": ("Ramadan", "रमज़ान"),
    "laylat-al-qadr": ("Laylat al-Qadr (27th night)", "लैलतुल क़द्र (27वीं रात)"),
    "jamat-ul-vida": ("Jamat-ul-Vida", "जमात-उल-विदा"),
    "hajj-begins": ("Start of Hajj", "हज की शुरुआत"),
    "arafah": ("Day of Arafah", "अरफ़ा का दिन"),
}

FIXED_DATES = {
    "01-01": ("new-year",),
    "01-26": ("republic-day",),
    "08-15": ("independence-day",),
    "10-02": ("gandhi-jayanti",),
    "12-25": ("christmas",),
}

# Published dates may differ between regional traditions and local moon sightings.
MOVABLE_DATES = {
    2026: {
        "01-03": ("hazrat-ali",), "01-14": ("sankranti", "pongal"), "01-23": ("basant-panchami",), "02-15": ("shivratri",),
        "03-04": ("holi",), "03-19": ("ugadi",), "03-20": ("jamat-ul-vida",), "03-21": ("eid",), "03-26": ("ram-navami",),
        "03-31": ("mahavir-jayanti",), "04-03": ("good-friday",), "04-05": ("easter",),
        "04-14": ("vaisakhi",), "04-15": ("bohag-bihu",), "05-01": ("buddha-purnima",),
        "05-27": ("bakrid",), "06-26": ("muharram",), "07-16": ("rath-yatra",),
        "08-26": ("onam", "milad"), "08-28": ("raksha-bandhan",), "09-04": ("janmashtami",),
        "09-14": ("ganesh-chaturthi",), "10-18": ("durga-puja",), "10-19": ("durga-puja",),
        "10-20": ("dussehra", "durga-puja"), "11-08": ("diwali",), "11-11": ("bhai-dooj",),
        "11-15": ("chhath",), "11-24": ("guru-nanak-jayanti",), "12-23": ("hazrat-ali",),
    },
    2027: {
        "01-14": ("sankranti",), "01-15": ("pongal",), "02-11": ("basant-panchami",),
        "03-05": ("jamat-ul-vida",), "03-06": ("shivratri",), "03-10": ("eid",), "03-23": ("holi",), "03-26": ("good-friday",),
        "03-28": ("easter",), "04-07": ("ugadi",), "04-14": ("vaisakhi",),
        "04-15": ("ram-navami", "bohag-bihu"), "04-19": ("mahavir-jayanti",), "05-17": ("bakrid",),
        "05-20": ("buddha-purnima",), "06-16": ("muharram",), "07-05": ("rath-yatra",),
        "08-15": ("milad",), "08-17": ("raksha-bandhan",), "08-25": ("janmashtami",),
        "09-04": ("ganesh-chaturthi",), "09-12": ("onam",), "10-06": ("durga-puja",),
        "10-07": ("durga-puja",), "10-08": ("durga-puja",), "10-09": ("dussehra",),
        "10-29": ("diwali",), "10-31": ("bhai-dooj",), "11-04": ("chhath",),
        "11-14": ("guru-nanak-jayanti",), "12-12": ("hazrat-ali",),
    },
}


def today_in_india() -> date:
    return datetime.now(IST).date()


def observance_info(key: str) -> dict:
    english, hindi = NAMES[key]
    return {"id": key, "en-IN": english, "hi-IN": hindi,
            "tentative": key in MOON_SIGHTING or key == "ramadan-ongoing"}


@lru_cache(maxsize=32)
def dates_for_year(year: int) -> dict[date, tuple[str, ...]]:
    days: dict[date, list[str]] = {}
    published: dict[str, list[date]] = {}
    for dates in (FIXED_DATES, MOVABLE_DATES.get(year, {})):
        for month_day, keys in dates.items():
            day = date.fromisoformat(f"{year:04d}-{month_day}")
            days.setdefault(day, []).extend(keys)
            for key in keys:
                if key in MOON_SIGHTING:
                    published.setdefault(key, []).append(day)
    if year in CALENDAR_YEARS:
        for day, key in (*christian_dates(year), *islamic_dates(year, published)):
            days.setdefault(day, []).append(key)
    return {day: tuple(dict.fromkeys(keys)) for day, keys in days.items()}


def events_for(day: date) -> tuple[str, ...]:
    return dates_for_year(day.year).get(day, ())


def indian_calendar(year: int) -> dict:
    dates = dates_for_year(year)
    events = [{"date": day.isoformat(), **observance_info(key)} for day in sorted(dates) for key in dates[day]]
    sources = [CENTRAL_CALENDAR, RESTRICTED_CALENDARS[year]] if year in RESTRICTED_CALENDARS else []
    return {"year": year, "events": events, "movable_dates": year in MOVABLE_DATES, "sources": sources,
            "faith_sources": FAITH_SOURCES if year in CALENDAR_YEARS else {}}


@dataclass(frozen=True)
class PlanDay:
    date: date
    occasion: str | None

    @classmethod
    def select(cls, day: date, theme: str = "auto") -> "PlanDay":
        events = events_for(day)
        if theme == "regular":
            return cls(day, None)
        if theme == "auto":
            return cls(day, events[0] if events else None)
        if theme in events:
            return cls(day, theme)
        raise ValueError("The selected observance is not listed for this date")

    def info(self) -> dict | None:
        return observance_info(self.occasion) if self.occasion else None
