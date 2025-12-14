# agents.py -- lightweight orchestration using simple function calls
from .ingestion import ingest_location
from .risk import compute_risk
from .routing import download_graph_for_bbox, find_nearest_shelter_route
from .db import save_reading

# Example agent flows

async def data_ingestion_agent(location_name, lat, lon):
    rec = await ingest_location(location_name, lat, lon)
    save_reading(rec)
    return rec

async def risk_analysis_agent(rec):
    # rec is the reading dict
    risk = compute_risk(rec)
    return {**rec, **risk}

async def route_optimizer_agent(lat, lon, shelters, bbox):
    north, south, east, west = bbox
    G = download_graph_for_bbox(north, south, east, west)
    return find_nearest_shelter_route(G, (lat, lon), shelters)