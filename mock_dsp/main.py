import asyncio
import random
from os import getenv

import uvicorn
from fastapi import FastAPI, HTTPException, Response

from shared.ortb.request.bid_request import BidRequest
from shared.ortb.response.bid_response import BidResponse
from mock_dsp.config import DSP_CONFIGS
from mock_dsp.bidding import generate_bid_response


mock_dsp_id = getenv("MOCK_DSP_ID")
if mock_dsp_id is not None and mock_dsp_id not in DSP_CONFIGS:
    raise ValueError(f"Unknown MOCK_DSP_ID: {mock_dsp_id}")

app = FastAPI()

exchange = getenv("EXCHANGE", mock_dsp_id or "chartboost")


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/bid", response_model=BidResponse)
async def bid(request: BidRequest):
    config = DSP_CONFIGS.get(exchange)

    if config is None or (mock_dsp_id is not None and exchange != mock_dsp_id):
        raise HTTPException(
            status_code=404,
            detail="DSP Not Found"
        )

    # Simulate network and processing latency.
    latency = random.randint(
        config.min_latency_ms,
        config.max_latency_ms,
    )

    await asyncio.sleep(latency / 1000)

    # Simulate internal DSP errors.
    if random.random() < config.error_rate:
        raise HTTPException(
            status_code=500,
            detail="Simulated DSP failure"
        )

    # Simulate a DSP choosing not to bid
    if random.random() >= config.bid_rate:
        return Response(status_code=204)

    bid_response = generate_bid_response(
        request, config
    )

    if bid_response is None:
        return Response(status_code=204)

    return bid_response


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0" if getenv("SERVER_PORT") else "127.0.0.1",
                port=int(getenv("SERVER_PORT", "8081")))
