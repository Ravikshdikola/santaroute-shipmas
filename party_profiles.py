"""Search topics and pacing for each kind of outing."""

from dataclasses import dataclass
from typing import Literal

Party = Literal["solo", "friends", "couple", "family"]


@dataclass(frozen=True)
class DayFocus:
    time: str
    query: str
    activity: str


@dataclass(frozen=True)
class PartyProfile:
    guidance: str
    activities: dict[str, DayFocus]


PARTY_PROFILES: dict[Party, PartyProfile] = {
    "solo": PartyProfile(
        "Make it a self-paced outing with independent drop-in activities, a meal that works for one, "
        "and a simple route back. Look for heritage, galleries, or a quiet performance.",
        {
            "morning": DayFocus("09:45", "self-guided heritage walk historic streets museum solo visit", "Self-guided heritage walk"),
            "lunch": DayFocus("12:45", "local bakery counter seating casual thali solo lunch", "Market lunch for one"),
            "afternoon": DayFocus("15:30", "art gallery small museum bookstore independent browsing", "Gallery or bookshop browse"),
            "evening": DayFocus("17:45", "quiet recital cultural performance gallery evening accessible transit", "A quiet performance or evening walk"),
        },
    ),
    "friends": PartyProfile(
        "Plan activities the group does together, shared food with space for several people, and a lively "
        "evening. Favor markets, group games, or live entertainment, with time to meet up.",
        {
            "morning": DayFocus("10:30", "local market group activities games photo spots friends", "Market photo challenge"),
            "lunch": DayFocus("13:15", "group lunch large tables food hall shareable platters", "Shared plates for the table"),
            "afternoon": DayFocus("15:45", "arcade bowling board game cafe group activities", "Group game break"),
            "evening": DayFocus("19:00", "live music market street food group evening events", "Live music and shared snacks"),
        },
    ),
    "couple": PartyProfile(
        "Give two people an unhurried route with a scenic stop, good time to talk over a meal, and a sunset "
        "or quiet lights walk. Favor views and relaxed settings over competitive or children's activities.",
        {
            "morning": DayFocus("10:15", "scenic lakeside walk botanical garden cafe brunch for two", "Slow breakfast and a scenic walk"),
            "lunch": DayFocus("13:00", "quiet bistro scenic restaurant table for two lunch", "A leisurely table for two"),
            "afternoon": DayFocus("16:15", "viewpoint golden hour promenade sunset scenic photo spot", "Golden-hour photos"),
            "evening": DayFocus("18:30", "quiet promenade dessert cafe dinner for two", "Evening stroll and dessert for two"),
        },
    ),
    "family": PartyProfile(
        "Prioritize all-ages activities, short walks, a predictable sit-down lunch, and time to rest. "
        "Look for verified child-friendly activities and a short early-evening stop. Avoid nightlife and long queues.",
        {
            "morning": DayFocus("09:00", "children crafts family activities kids morning tickets", "Kids’ craft or scavenger hunt"),
            "lunch": DayFocus("12:00", "family restaurants kids menu accessible seating lunch early", "Early sit-down lunch"),
            "afternoon": DayFocus("14:30", "family park playground interactive children's museum sheltered activities", "Playtime and a rest"),
            "evening": DayFocus("17:30", "family early evening walk children short route cafe ice cream", "An early-evening stroll and a treat"),
        },
    ),
}
