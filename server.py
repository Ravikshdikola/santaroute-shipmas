"""FastAPI entry point for SantaRoute's typed and voice planning flows."""

import logging
import os
from contextlib import asynccontextmanager
from datetime import date
from pathlib import Path
from typing import Annotated

import httpx
from fastapi import FastAPI, File, Form, Query, Request, UploadFile
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from starlette.types import Receive, Scope, Send

from india_calendar import CHRISTMAS_SAMPLE, PlanDay, indian_calendar, today_in_india
from planner import Intent, Locale, Location, Party, Planner, ServiceError, canonical_city, known_locality, request_json, secret
from sample_routes import plan_with_city_fallback, sample_plan

WEB = Path(__file__).resolve().parent / "web"
SARVAM = "https://api.sarvam.ai"
MAX_AUDIO_BYTES = 4 * 1024 * 1024
AUDIO_TYPES = {
    "audio/webm": "webm", "video/webm": "webm", "audio/mp4": "mp4", "video/mp4": "mp4",
    "audio/ogg": "ogg", "audio/wav": "wav", "audio/x-wav": "wav", "audio/mpeg": "mp3",
    "audio/aac": "aac", "audio/flac": "flac", "audio/x-m4a": "m4a",
}
logger = logging.getLogger("santaroute.web")


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with httpx.AsyncClient(timeout=httpx.Timeout(30, connect=6)) as client:
        app.state.planner = Planner(client)
        app.state.chat_agent = None
        seed = os.getenv("AGENT_SEED", "").strip()
        public_url = os.getenv("RENDER_EXTERNAL_URL", "").rstrip("/")
        endpoint = os.getenv("AGENT_ENDPOINT", "").strip() or (f"{public_url}/submit" if public_url else "")
        if seed and endpoint:
            from agent import hosted_agent

            async with hosted_agent(seed, endpoint) as chat_agent:
                app.state.chat_agent = chat_agent
                yield
        else:
            yield


app = FastAPI(title="SantaRoute", lifespan=lifespan)
app.mount("/assets", StaticFiles(directory=WEB / "assets"), name="assets")


class ChatTransport:
    async def __call__(self, scope: Scope, receive: Receive, send: Send):
        chat_agent = scope["app"].state.chat_agent
        if chat_agent is None:
            await JSONResponse({"error": "chat_agent_offline"}, status_code=503)(scope, receive, send)
            return
        if scope["method"] == "POST":
            length = Request(scope).headers.get("content-length", "")
            if not length.isdecimal() or int(length) > 65_536:
                await JSONResponse({"error": "invalid_envelope_size"}, status_code=413)(scope, receive, send)
                return
        await chat_agent._server(scope, receive, send)


app.add_route("/submit", ChatTransport(), methods=["HEAD", "POST"], include_in_schema=False)


@app.get("/agent_info", include_in_schema=False)
async def agent_info(request: Request):
    chat_agent = request.app.state.chat_agent
    if chat_agent is None:
        raise ServiceError("chat_agent_offline", 503)
    return chat_agent.info


@app.exception_handler(ServiceError)
async def service_error(_request: Request, exc: ServiceError):
    return JSONResponse({"error": exc.code}, status_code=exc.status, headers={"Cache-Control": "no-store"})


@app.middleware("http")
async def limit_plan_upload(request: Request, call_next):
    if request.method == "POST" and request.url.path == "/api/plan":
        length = request.headers.get("content-length", "")
        if not length.isdecimal():
            return JSONResponse({"error": "invalid_audio"}, status_code=411)
        if int(length) > MAX_AUDIO_BYTES + 16_384:
            return JSONResponse({"error": "invalid_audio"}, status_code=413)
        response = await call_next(request)
        response.headers["Cache-Control"] = "no-store"
        return response
    return await call_next(request)


@app.get("/", include_in_schema=False)
async def index():
    return FileResponse(WEB / "index.html")


@app.get("/api/sample")
async def sample(
    party: Party = "solo",
    visit_date: Annotated[date | None, Query(alias="date")] = None,
    theme: Annotated[str, Query(max_length=40)] = "auto",
):
    day = select_day(visit_date, theme)
    return {"en-IN": sample_plan(party, "en-IN", day), "hi-IN": sample_plan(party, "hi-IN", day)}


@app.get("/api/calendar")
async def calendar(year: Annotated[int, Query(ge=1, le=9999)]):
    return indian_calendar(year)


def select_day(visit_date: date | None, theme: str) -> PlanDay:
    today = today_in_india()
    if visit_date is None:
        visit_date = max(CHRISTMAS_SAMPLE, today)
    if visit_date < today:
        raise ServiceError("past_date", 422)
    try:
        return PlanDay.select(visit_date, theme)
    except ValueError as exc:
        raise ServiceError("invalid_theme", 422) from exc


async def transcribe(planner: Planner, audio: UploadFile, headers: dict[str, str]) -> tuple[str, str]:
    mime = (audio.content_type or "").split(";")[0].lower()
    extension = AUDIO_TYPES.get(mime)
    try:
        data = await audio.read(MAX_AUDIO_BYTES + 1)
    finally:
        await audio.close()
    if not extension or not data or len(data) > MAX_AUDIO_BYTES:
        raise ServiceError("invalid_audio", 400)
    heard = await request_json(
        planner.client, "stt_unavailable", "POST", f"{SARVAM}/speech-to-text", headers=headers,
        files={"file": (f"request.{extension}", data, mime)},
        data={"model": os.getenv("SARVAM_STT_MODEL", "saaras:v3"), "language_code": "unknown", "mode": "codemix"},
    )
    transcript = heard.get("transcript", "").strip()
    if not transcript:
        raise ServiceError("no_speech", 422)
    return transcript, heard.get("language_code") or ""


@app.post("/api/plan")
async def plan(
    request: Request,
    audio: Annotated[UploadFile | None, File()] = None,
    language: Annotated[Locale, Form()] = "en-IN",
    destination: Annotated[str, Form(max_length=120)] = "",
    party: Annotated[Party | None, Form()] = None,
    latitude: Annotated[float | None, Form(ge=-90, le=90)] = None,
    longitude: Annotated[float | None, Form(ge=-180, le=180)] = None,
    nearby_city: Annotated[str, Form(max_length=100)] = "",
    nearby_area: Annotated[str, Form(max_length=100)] = "",
    nearby_country: Annotated[str, Form(max_length=100)] = "",
    ip_city: Annotated[str, Form(max_length=100)] = "",
    ip_country: Annotated[str, Form(max_length=100)] = "",
    visit_date: Annotated[date | None, Form(alias="date")] = None,
    theme: Annotated[str, Form(max_length=40)] = "auto",
):
    destination = destination.strip()
    canonical_destination = known_locality(destination)
    if canonical_destination is None and canonical_city(destination) == "Bengaluru":
        canonical_destination = Location("Bengaluru", "India")
    ip_city = ip_city.strip()
    if (latitude is None) != (longitude is None):
        raise ServiceError("invalid_location", 400)
    if audio is None and not destination and latitude is None and not ip_city:
        raise ServiceError("say_city", 422)
    day = select_day(visit_date, theme) if visit_date else None

    planner: Planner = request.app.state.planner
    transcript, language_hint = "", language
    if audio is not None:
        transcript, language_hint = await transcribe(planner, audio, {"api-subscription-key": secret("SARVAM_API_KEY")})
    if audio is not None or (destination and canonical_destination is None):
        intent = await planner.interpret(
            transcript, language_hint, canonical_destination.label if canonical_destination else destination, visit_date,
        )
    else:
        intent = Intent(city="", country_or_region="", neighborhood="",
                        language="hindi" if language == "hi-IN" else "english", preferences="")
    if day is None:
        day = select_day(intent.plan_date, theme)
    if party is not None:
        intent.party = party

    location, location_source = None, ""
    if canonical_destination:
        location, location_source = canonical_destination, "typed"
    elif intent.city.strip():
        location = Location(intent.city.strip(), intent.country_or_region.strip(), intent.neighborhood.strip())
        location_source = "typed" if destination else "voice"
    elif destination:
        location = Location(destination)
        location_source = "typed"
    elif intent.neighborhood.strip():
        location = Location(intent.neighborhood.strip(), intent.country_or_region.strip())
        location_source = "voice"
    elif latitude is not None and longitude is not None:
        location_source = "gps"
        if nearby_city.strip():
            location = Location(nearby_city.strip(), nearby_country.strip(), nearby_area.strip())
        else:
            try:
                location = await planner.reverse_geocode(latitude, longitude)
            except ServiceError:
                logger.info("Reverse geocoding unavailable")
    if location is None and ip_city:
        location = Location(ip_city, ip_country.strip())
        location_source = "ip"
    if location is None:
        raise ServiceError("say_city", 422)

    voice_language: Locale = language if audio is None else intent.preferred_response or (
        "hi-IN" if language == "hi-IN" or intent.language in {"hindi", "hinglish"} else "en-IN"
    )
    visual_plan, spoken_script = await plan_with_city_fallback(planner, location, intent, language, voice_language, day)

    audio_base64, audio_error = None, None
    try:
        speech = await request_json(
            planner.client, "tts_unavailable", "POST", f"{SARVAM}/text-to-speech",
            headers={"api-subscription-key": secret("SARVAM_API_KEY")},
            json={"text": spoken_script, "language_code": voice_language, "model": "bulbul:v3",
                  "speaker": "shubh", "output_audio_codec": "mp3"},
        )
        audio_base64 = speech["audios"][0]
        if not isinstance(audio_base64, str) or not audio_base64:
            raise ValueError("Missing TTS audio")
    except (ServiceError, KeyError, IndexError, TypeError, ValueError):
        audio_base64, audio_error = None, "tts_unavailable"
        logger.info("TTS unavailable for completed route")

    return {
        "visual_plan": visual_plan, "spoken_script": spoken_script, "transcript": transcript,
        "detected_language": intent.language, "voice_language": voice_language,
        "location_source": location_source, "audio_base64": audio_base64,
        "audio_mime": "audio/mpeg", "audio_error": audio_error,
    }
