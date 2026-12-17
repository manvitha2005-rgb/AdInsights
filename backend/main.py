from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from database import get_connection

app = FastAPI(title="AdInsights API")


class Campaign(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    impressions: int = Field(ge=0)
    clicks: int = Field(ge=0)
    conversions: int = Field(ge=0)
    spend: float = Field(ge=0)


def fetch_campaigns():
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM campaigns ORDER BY id")
            rows = cursor.fetchall()
    finally:
        connection.close()

    for row in rows:
        row["spend"] = float(row["spend"])
    return rows


@app.get("/")
def home():
    return {"message": "Welcome to AdInsights!"}


@app.get("/campaigns")
def get_campaigns():
    return {"campaigns": fetch_campaigns()}


@app.get("/campaigns/metrics")
def get_campaign_metrics():
    results = []
    for c in fetch_campaigns():
        impressions, clicks = c["impressions"], c["clicks"]
        conversions, spend = c["conversions"], c["spend"]
        results.append({
            "campaign_name": c["name"],
            "impressions": impressions,
            "clicks": clicks,
            "conversions": conversions,
            "spend": spend,
            "CTR": round(clicks / impressions * 100, 2) if impressions else 0,
            "CPC": round(spend / clicks, 2) if clicks else 0,
            "conversion_rate": round(conversions / clicks * 100, 2) if clicks else 0
        })
    return {"campaign_metrics": results}


@app.post("/campaigns", status_code=201)
def add_campaign(campaign: Campaign):
    connection = get_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """INSERT INTO campaigns
                   (name, impressions, clicks, conversions, spend)
                   VALUES (%s, %s, %s, %s, %s)""",
                (campaign.name, campaign.impressions, campaign.clicks,
                 campaign.conversions, campaign.spend)
            )
            new_id = cursor.lastrowid
        connection.commit()
    finally:
        connection.close()

    return {"message": "Campaign added", "id": new_id}


@app.get("/dashboard")
def dashboard():
    return FileResponse(Path(__file__).parent / "dashboard.html")