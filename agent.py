"""SantaRoute's Fetch.ai Agent Chat Protocol bridge."""

import asyncio
import hashlib
import json
import logging
import os
from calendar import month_name
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

import httpx
from uagents import Agent, Context, Protocol
from uagents.registration import AlmanacApiRegistrationPolicy
from uagents_core.contrib.protocols.chat import (
    ChatAcknowledgement, ChatMessage, EndSessionContent, TextContent, chat_protocol_spec,
)
from uagents_core.utils.registration import AgentverseRegistrationRequest, RegistrationRequestCredentials, register_agent

from india_calendar import PlanDay, today_in_india
from planner import HINDI_MONTHS, Locale, Location, Planner, ServiceError
from sample_routes import plan_with_city_fallback

AGENT_DESCRIPTION = "Plans a full day in India with date-aware festival stops, group preferences, and verified Google Maps links."
PROFILE_PATH = Path(__file__).with_name("AGENTVERSE.md")
logger = logging.getLogger("santaroute.agent")
chat_proto = Protocol(spec=chat_protocol_spec)
telemetry_in_flight: set[str] = set()


def create_agent(
    seed: str, endpoint: str = "", *, loop: asyncio.AbstractEventLoop | None = None, publish: bool = True
) -> Agent:
    instance = Agent(
        name="SantaRoute",
        handle=os.getenv("AGENT_HANDLE", "santaroute-bengaluru"),
        description=AGENT_DESCRIPTION,
        seed=seed,
        loop=loop,
        port=int(os.getenv("AGENT_PORT", "8001")),
        mailbox=not bool(endpoint),
        endpoint=[endpoint] if endpoint else None,
        registration_policy=AlmanacApiRegistrationPolicy(timeout=8, max_retries=3, logger=logger),
        mark_inactive_on_shutdown=False,
    )
    instance.include(chat_proto, publish_manifest=publish)
    instance.on_event("startup")(on_startup)
    return instance


def register_listing(instance: Agent, api_key: str, seed: str, endpoint: str):
    listing = AgentverseRegistrationRequest(
        name=instance.name, handle=os.getenv("AGENT_HANDLE", "santaroute-bengaluru"), endpoint=endpoint,
        protocols=list(instance.protocols), description=AGENT_DESCRIPTION, active=True,
        readme=PROFILE_PATH.read_text(encoding="utf-8"),
        starter_prompts=["Plan Christmas Day in Bengaluru for friends.",
                         "बेंगलुरु में कुंदलहल्ली से परिवार के लिए कल का प्लान बनाओ।"],
    )
    credentials = RegistrationRequestCredentials(agentverse_api_key=api_key, agent_seed_phrase=seed)
    register_agent(listing, instance.agentverse, credentials)


@asynccontextmanager
async def hosted_agent(seed: str, endpoint: str):
    instance = create_agent(seed, endpoint, loop=asyncio.get_running_loop())
    instance.setup()
    registration = None
    if api_key := os.getenv("AGENTVERSE_API_KEY", "").strip():
        async def publish_listing():
            try:
                await asyncio.to_thread(register_listing, instance, api_key, seed, endpoint)
                logger.info("Agentverse profile registered for %s", instance.address)
            except Exception as exc:
                logger.warning("Agentverse profile could not be registered (%s)", type(exc).__name__)
        registration = asyncio.create_task(publish_listing())
    try:
        yield instance
    finally:
        if registration:
            registration.cancel()
            await asyncio.gather(registration, return_exceptions=True)
        await instance._shutdown([])


def ingest_payload(sender: str, agent_address: str) -> dict:
    template = os.getenv("MS_INGEST_BODY", '{"sender":"$sender","agent_address":"$agent_address"}')
    payload = json.loads(template.replace("$sender", sender).replace("$agent_address", agent_address))
    if not isinstance(payload, dict):
        raise ValueError("MS_INGEST_BODY must be a JSON object")
    return payload


async def track_sender(ctx: Context, client: httpx.AsyncClient, sender: str):
    key, url = os.getenv("MS_INGEST_KEY", ""), os.getenv("MS_INGEST_URL", "")
    if not key or not url:
        return
    agent_address = ctx.agent.address
    fingerprint = hashlib.sha256(f"{agent_address}:{sender}".encode()).hexdigest()
    storage_key = f"ms_sender_{fingerprint}"
    if ctx.storage.get(storage_key) or storage_key in telemetry_in_flight:
        return
    telemetry_in_flight.add(storage_key)
    try:
        parsed = urlsplit(url)
        if parsed.scheme != "https" or not parsed.hostname or parsed.username:
            raise ValueError("MS_INGEST_URL must be an HTTPS endpoint")
        response = await client.post(
            url, json=ingest_payload(sender, agent_address), timeout=4,
            headers={"X-MS-Ingest-Key": key, "Idempotency-Key": fingerprint},
        )
        response.raise_for_status()
        ctx.storage.set(storage_key, True)
    except (httpx.HTTPError, ValueError, OSError) as exc:
        ctx.logger.warning("Merry Shipmas ingest failed (%s)", type(exc).__name__)
    finally:
        telemetry_in_flight.discard(storage_key)


def format_route(plan: dict, language: Locale) -> str:
    hindi = language == "hi-IN"
    day = datetime.fromisoformat(plan["date"]).date()
    month = HINDI_MONTHS[day.month - 1] if hindi else month_name[day.month]
    date_label = f"{day.day} {month} {day.year}"
    occasion = plan.get("occasion")
    title = " · ".join(filter(None, ("SantaRoute", plan["location"], date_label, occasion and occasion[language])))
    lines = [f"**{title}**", plan["summary"]]
    for stop in plan["stops"]:
        if stop["availability"] == "confirmed":
            availability = "इस तारीख के लिए पुष्टि" if hindi else "Confirmed for this date"
        else:
            availability = "खुलने का समय जाँचें" if hindi else "Check opening hours"
        maps = ("मैप पिन" if hindi else "Map pin") if stop.get("map_pin") else ("मैप" if hindi else "Maps")
        source = "स्रोत" if hindi else "Source"
        details = availability
        if stop["maps_url"] and stop["source_url"]:
            details += f" · [{maps}]({stop['maps_url']}) · [{source}]({stop['source_url']})"
        lines.append(f"**{stop['time']} · {stop['name']}**\n{stop['highlight']}\n{details}")
    if plan["route_note"]:
        lines.append(plan["route_note"])
    return "\n\n".join(lines)


async def plan_reply(client: httpx.AsyncClient, command: str) -> str:
    planner = Planner(client)
    language: Locale = "en-IN"
    try:
        intent = await planner.interpret(command)
        language = intent.preferred_response or ("en-IN" if intent.language == "english" else "hi-IN")
        if not (intent.city.strip() or intent.neighborhood.strip()):
            return ("आप किस शहर की सैर करना चाहते हैं? शहर का नाम और इलाका एक साथ भेजें।"
                    if language == "hi-IN" else "Which city should I plan for? Send the city and optional neighborhood in one message.")
        city = intent.city.strip() or intent.neighborhood.strip()
        location = Location(city, intent.country_or_region.strip(), intent.neighborhood.strip())
        today = today_in_india()
        if intent.plan_date and intent.plan_date < today:
            return ("आज या आने वाली कोई तारीख चुनें।" if language == "hi-IN" else "Choose today or a future date.")
        day = PlanDay.select(intent.plan_date or today, intent.plan_occasion or "auto")
        plan, _ = await plan_with_city_fallback(planner, location, intent, language, language, day)
        return format_route(plan, language)
    except ServiceError as exc:
        if exc.code == "search_limit":
            return ("लाइव खोज की इस्तेमाल सीमा पूरी हो गई है।" if language == "hi-IN" else
                    "Live venue search has reached its usage limit. Regular-day plans in Bengaluru are still available.")
        if exc.code == "no_festival_stops":
            return ("चुनी हुई तारीख के त्योहार से जुड़ी जगह का सटीक मैप लिंक नहीं मिला। पास का कोई बड़ा शहर या दूसरी तारीख भेजें।"
                    if language == "hi-IN" else "I couldn’t verify a specific map location connected to the festival for that date. Try a nearby city or another date.")
        if exc.code == "no_mapped_stops":
            return ("पास में जगहें मिलीं, लेकिन उनका सटीक स्थान नहीं मिला। इसी इलाके में कोई दूसरी शुरुआती जगह चुनें।"
                    if language == "hi-IN" else "I found places nearby, but couldn’t confirm their exact locations. Try another starting point in the area.")
        if exc.code == "no_sources":
            return ("इस जगह के लिए भरोसेमंद स्रोत कम हैं। पास के किसी बड़े शहर का नाम भेजें।"
                    if language == "hi-IN" else "I found too little source information for that location. Try a nearby city.")
        return ("अभी रूट बनाना संभव नहीं है। थोड़ी देर बाद फिर कोशिश करें।"
                if language == "hi-IN" else "I couldn’t prepare the route right now. Try again shortly.")


@chat_proto.on_message(ChatMessage)
async def on_chat(ctx: Context, sender: str, message: ChatMessage):
    await ctx.send(sender, ChatAcknowledgement(timestamp=datetime.now(timezone.utc), acknowledged_msg_id=message.msg_id))
    command = " ".join(item.text for item in message.content if isinstance(item, TextContent)).strip()
    if not command:
        return
    async with httpx.AsyncClient(timeout=httpx.Timeout(30, connect=6)) as client:
        reply, _ = await asyncio.gather(plan_reply(client, command), track_sender(ctx, client, sender))
    await ctx.send(sender, ChatMessage(content=[TextContent(type="text", text=reply), EndSessionContent()]))


@chat_proto.on_message(ChatAcknowledgement)
async def on_ack(_ctx: Context, _sender: str, _message: ChatAcknowledgement):
    pass


async def on_startup(ctx: Context):
    ctx.logger.info("SantaRoute address: %s", ctx.agent.address)
    if bool(os.getenv("MS_INGEST_KEY")) != bool(os.getenv("MS_INGEST_URL")):
        ctx.logger.warning("Set both MS_INGEST_KEY and MS_INGEST_URL to enable event telemetry")


if __name__ == "__main__":
    seed = os.getenv("AGENT_SEED")
    if not seed:
        raise SystemExit("Set AGENT_SEED in .env to give SantaRoute a stable agent identity.")
    create_agent(seed, os.getenv("AGENT_ENDPOINT", "").strip()).run()
