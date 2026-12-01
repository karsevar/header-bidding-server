import random
from uuid import uuid4

from shared.ortb.request.bid_request import BidRequest
from shared.ortb.response.bid import Bid
from shared.ortb.response.bid_response import BidResponse
from shared.ortb.response.seat_bid import SeatBid
from mock_dsp.config import DSPConfig


VIDEO_DURATION_SECONDS = 5
VAST_PROTOCOLS = {3: "3.0", 2: "2.0"}
VIDEO_URL = "https://mdn.github.io/shared-assets/videos/flower.mp4"


def video_markup(version: str) -> str:
    return f"""<VAST version="{version}">
  <Ad id="mock_video_001">
    <InLine>
      <AdSystem>Mock DSP</AdSystem>
      <AdTitle>Mock Video Advertisement</AdTitle>
      <Impression/>
      <Creatives>
        <Creative>
          <Linear>
            <Duration>00:00:05</Duration>
            <MediaFiles>
              <MediaFile delivery="progressive" type="video/mp4" width="960" height="540">{VIDEO_URL}</MediaFile>
            </MediaFiles>
          </Linear>
        </Creative>
      </Creatives>
    </InLine>
  </Ad>
</VAST>"""


def generate_bid_response(
    request: BidRequest,
    config: DSPConfig,
) -> BidResponse | None:

    bids = []

    for imp in request.imp:
        if imp.bidfloorcur != config.currency:
            continue

        protocol = None
        if imp.banner is not None and "banner" in config.supported_formats:
            creative_id = "mock_banner_001"
            markup = "<div>Mock DSP Advertisement</div>"
            width, height = imp.banner.w, imp.banner.h
        elif imp.video is not None and "video" in config.supported_formats:
            video = imp.video
            if (
                "video/mp4" not in video.mimes
                or video.linearity not in (None, 1)
                or (video.minduration or 0) > VIDEO_DURATION_SECONDS
                or (video.maxduration is not None and video.maxduration < VIDEO_DURATION_SECONDS)
            ):
                continue
            protocol = next(
                (value for value in VAST_PROTOCOLS if video.protocols is None or value in video.protocols),
                None,
            )
            if protocol is None:
                continue
            creative_id = "mock_video_001"
            markup = video_markup(VAST_PROTOCOLS[protocol])
            width, height = 960, 540
        else:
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
                crid=creative_id,
                adomain=["example.com"],
                adm=markup,
                w=width,
                h=height,
                protocol=protocol,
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
