import asyncio

import pytest

from cogs.station_prefix import StationPrefixCog
from helpers.config import config

CID = 1111111

# Not the real IDs, so the test fails if the cog stops reading them from the feed
C1_ID, SUP_ID, ADM_ID = 105, 111, 112
RATINGS = [
    {'id': C1_ID, 'short': 'C1', 'long': 'Enroute Controller'},
    {'id': SUP_ID, 'short': 'SUP', 'long': 'Supervisor'},
    {'id': ADM_ID, 'short': 'ADM', 'long': 'Administrator'},
]


class FakeFeed:
    """Stands in for both the HTTP session and its response."""

    status = 200

    def __init__(self, data: dict) -> None:
        self.data = data

    def get(self, url: str) -> 'FakeFeed':
        return self

    async def __aenter__(self) -> 'FakeFeed':
        """Open the fake response."""
        return self

    async def __aexit__(self, *args: object) -> None:
        """Close the fake response."""

    async def json(self) -> dict:
        return self.data


class FakeVoiceMember:
    id = 42
    name = 'tester'
    nick = f'Test Person - {CID}'

    async def edit(self, nick: str, reason: str) -> None:
        self.nick = nick


def controller(callsign: str, facility: int, rating: int) -> dict:
    return {
        'cid': CID,
        'callsign': callsign,
        'facility': facility,
        'rating': rating,
    }


SUP = controller('RZ_SUP', 0, SUP_ID)
ADM = controller('VATGOV7', 0, ADM_ID)
CTR = controller('ENOS_CTR', 6, C1_ID)
APP = controller('ENGM_WW_APP', 5, C1_ID)
LONG_APP = controller('ENGM_WWW_APP', 5, C1_ID)
PILOT = {'cid': CID, 'callsign': 'SAS418'}


@pytest.mark.parametrize(
    ('controllers', 'pilots', 'show_pilots', 'expected'),
    [
        ([SUP], [], True, f'RZ SUP | Test Person - {CID}'),
        ([ADM], [], True, f'VATGOV7 | Test Person - {CID}'),
        ([SUP], [PILOT], True, f'SUP | SAS418 | Test P… - {CID}'),
        ([ADM], [PILOT], True, f'ADM | SAS418 | Test P… - {CID}'),
        ([SUP], [PILOT], False, f'RZ SUP | Test Person - {CID}'),
        ([SUP, CTR], [], True, f'SUP | ENOS | Test Per… - {CID}'),
        ([CTR, SUP], [], True, f'SUP | ENOS | Test Per… - {CID}'),
        ([SUP, APP], [], True, f'SUP | ENGM WW APP | T… - {CID}'),
        ([SUP, LONG_APP], [], True, f'SUP | ENGM WWW APP | … - {CID}'),
        ([controller('ENOS_CTR', 6, SUP_ID)], [], True, f'ENOS | Test Person - {CID}'),
        ([controller('XX_OBS', 0, C1_ID)], [], True, None),
        ([], [PILOT], False, None),
    ],
)
def test_prefix_from_feed(monkeypatch, controllers, pilots, show_pilots, expected):
    monkeypatch.setattr(config, 'STATION_PREFIX_SHOW_PILOTS', show_pilots)
    # Skip __init__, which opens a real session and starts the update loop
    cog = StationPrefixCog.__new__(StationPrefixCog)
    cog._callsign_separator = '|'
    cog._session = FakeFeed(
        {'ratings': RATINGS, 'controllers': controllers, 'pilots': pilots}
    )
    member = FakeVoiceMember()

    callsign = asyncio.run(cog._fetch_online_stations()).get(CID)
    if expected is None:
        assert callsign is None
        return

    assert callsign is not None
    asyncio.run(cog._set_member_nickname(member, callsign, 'Test Person', CID))
    assert member.nick == expected
    assert len(member.nick) <= 32
