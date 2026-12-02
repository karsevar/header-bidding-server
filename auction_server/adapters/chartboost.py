from tornado.httpclient import HTTPRequest

from shared.ortb.request.bid_request import BidRequest

from .openrtb import OpenRTBAdapter


class ChartboostAdapter(OpenRTBAdapter):

    def build_request(
        self,
        bid_request: BidRequest,
        timeout: float,
    ) -> HTTPRequest:
        request = bid_request.model_copy(
            deep=True
        )

        for imp in request.imp:
            imp.ext = {
                **(imp.ext or {}),
                "chartboost": {
                    "app_id": self.config.params.get(
                        "app_id"
                    )
                }
            }

        return super().build_request(
            request,
            timeout,
        )