from enum import IntEnum


class AuctionType(IntEnum):
    FIRST_PRICE = 1
    SECOND_PRICE = 2



class DeviceType(IntEnum):
    MOBILE_TABLET = 1
    PERSONAL_COMPUTER = 2
    CONNECTED_TV = 3
    PHONE = 4
    TABLET = 5
    CONNECTED_DEVICE = 6
    SET_TOP_BOX = 7


class ConnectionType(IntEnum):
    UNKNOWN = 0
    ETHERNET = 1
    WIFI = 2
    CELLULAR_UNKNOWN = 3
    CELLULAR_2G = 4
    CELLULAR_3G = 5
    CELLULAR_4G = 6


class AdPosition(IntEnum):
    UNKNOWN = 0
    ABOVE_THE_FOLD = 1
    DEPRECATED = 2
    BELOW_THE_FOLD = 3
    HEADER = 4
    FOOTER = 5
    SIDEBAR = 6
    FULLSCREEN = 7


class VideoProtocol(IntEnum):
    VAST_1 = 1
    VAST_2 = 2
    VAST_3 = 3
    VAST_1_WRAPPER = 4
    VAST_2_WRAPPER = 5
    VAST_3_WRAPPER = 6
    VAST_4 = 7
    VAST_4_WRAPPER = 8


class VideoPlacement(IntEnum):
    IN_STREAM = 1
    IN_BANNER = 2
    IN_ARTICLE = 3
    IN_FEED = 4
    INTERSTITIAL = 5


class VideoLinearity(IntEnum):
    LINEAR = 1
    NON_LINEAR = 2


class NoBidReason(IntEnum):
    UNKNOWN = 0
    TECHNICAL_ERROR = 1
    INVALID_REQUEST = 2
    KNOWN_WEB_SPIDER = 3
    SUSPECTED_NON_HUMAN_TRAFFIC = 4
    CLOUD_DATACENTER_PROXY = 5
    UNSUPPORTED_DEVICE = 6
    BLOCKED_PUBLISHER = 7
    UNMATCHED_USER = 8
    DAILY_READER_CAP = 9
    DAILY_DOMAIN_CAP = 10