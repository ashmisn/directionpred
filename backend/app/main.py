from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

from .agents import (
    data_ingestion_agent,
    risk_analysis_agent,
    route_optimizer_agent
)
from .db import init_db

app = FastAPI(title="Disaster Response Agent")

# Initialize database on startup
init_db()


# ---------- Models ----------

class LocationIn(BaseModel):
    name: str
    lat: float
    lon: float


class ShelterIn(BaseModel):
    name: str
    lat: float
    lon: float


class RouteRequest(BaseModel):
    lat: float
    lon: float
    shelters: List[ShelterIn]
    north: float
    south: float
    east: float
    west: float


# ---------- Endpoints ----------

@app.post("/ingest")
async def ingest(loc: LocationIn):
    rec = await data_ingestion_agent(loc.name, loc.lat, loc.lon)
    return rec


@app.post("/analyze")
async def analyze(loc: LocationIn):
    rec = await data_ingestion_agent(loc.name, loc.lat, loc.lon)
    result = await risk_analysis_agent(rec)
    return result


@app.post("/route")
async def route(req: RouteRequest):
    bbox = (req.north, req.south, req.east, req.west)
    shelter_coords = [(s.lat, s.lon) for s in req.shelters]

    route = await route_optimizer_agent(
        req.lat,
        req.lon,
        shelter_coords,
        bbox
    )
    return route


@app.get("/health")
def health():
    return {"status": "ok"}
