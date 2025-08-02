from uuid import uuid4
from functools import cached_property, lru_cache

from .models import Expansion, Player, PlayerCard

from httpx import Client


class PokeZoneAPI:
    def __init__(self):
        self._client = Client(base_url="https://www.pokemon-zone.com", headers={"User-Agent": "PokeTracker/0.0.0", "x-csrftoken": str(uuid4())})

    @cached_property
    def game_data(self):
        return self._client.get("/api/game/game-data/").json()['data']

    @cached_property
    def expansions(self) -> list[Expansion]:
        return [Expansion.from_api(e) for e in self.game_data['expansions']]

    def card(self, i: str):
        return next((c for c in self.game_data['cards'] if c['cardId'] == i), None)

    @lru_cache
    def player(self, code: str) -> Player | None:
        d = self._client.get(f"/api/players/{code.replace('-', '')}/").json()['data']
        if d is None: return d
        return Player(d)

