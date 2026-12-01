import random 
from uuid import uuid4

from shared.ortb.request.bid_request import BidRequest
from shared.ortb.response.bid import Bid
from shared.ortb.response.bid_response import BidResponse
from shared.ortb.response.seat_bid import SeatBid
from mock_dsp.config import DSPConfig


def generate_bid_response(
    request: BidRequest,
    config: DSPConfig,
) -> BidResponse | None:

    bids = []

    for imp in request.imp:
        if imp.banner is None:
            continue

        if "banner" not in config.supported_formats:
            continue

        if imp.bidfloorcur != config.currency:
            continue

        price = round(
            random.uniform(
                config.min_cpm,
                config.max_cpm,
            ),
            4,
        )

        if price < (imp.bidfloor or 0):
            continue

        bids.append(
            Bid(
                id=str(uuid4()),
                impid=imp.id,
                price=price,
                crid="mock_banner_001",
                adomain=["example.com"],
                adm="<div>Mock DSP Advertisement</div>",
                w=imp.banner.w,
                h=imp.banner.h,
            )
        )

    if not bids:
        return None

    return BidResponse(
        id=request.id,
        bidid=str(uuid4()),
        cur=config.currency,
        seatbid=[
            SeatBid(
                seat=config.seat_id,
                bid=bids,
            )
        ]
    )