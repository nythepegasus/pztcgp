from datetime import datetime
from functools import cached_property, lru_cache

from .expansion import Expansion


# dict_keys(['cardId', 'expansionIds', 'firstReceivedAt', 'lastReceivedAt', 'amount', 'amountLang_JA', 'amountLang_EN', 'amountLang_CN', 'amountLang_FR', 'amountLang_IT', 'amountLang_DE', 'amountLang_ES', 'amountLang_BR', 'amountLang_KR'])
class PlayerCard:
    def __init__(
        self,
        cid: str,
        expansions: list[str],
        first_received: datetime,
        last_received: datetime,
        total: int,
        amounts: dict[str, int],
    ):
        self.cid = cid
        self.expansions = expansions
        self.first_received = first_received
        self.last_received = last_received
        self.total = total
        self.amounts = amounts

    def __repr__(self):
        return f"{self.__class__.__name__}({self.cid!r}, '{self.first_received:%Y-%m-%dT%H:%M:%S}', '{self.last_received:%Y-%m-%dT%H:%M:%S}', {self.total!r})"

    @classmethod
    def from_api(cls, d: dict):
        return cls(
            d['cardId'],
            d['expansionIds'],
            datetime.strptime(d['firstReceivedAt'], "%Y-%m-%dT%H:%M:%S"),
            datetime.strptime(d['lastReceivedAt'], "%Y-%m-%dT%H:%M:%S"),
            d['amount'],
            {
                'EN': d['amountLang_EN'],
                'JA': d['amountLang_JA'],
                'CN': d['amountLang_CN'],
                'FR': d['amountLang_FR'],
                'IT': d['amountLang_IT'],
                'DE': d['amountLang_DE'],
                'ES': d['amountLang_ES'],
                'BR': d['amountLang_BR'],
                'KR': d['amountLang_KR'],
            }
        )


class Player:
    def __init__(self, data: dict):
        self.data = data

    def __repr__(self):
        return f"{self.__class__.__name__}({self.data['player']['name']!r}, {self.data['player']['displayFriendId']!r})"

    @cached_property
    def name(self) -> str:
        return self.data['player']['name']

    @lru_cache
    def _cards(self, s: Expansion) -> list[PlayerCard]:
        return [PlayerCard.from_api(c) for c in self.data['cards'] if s.eid in c['expansionIds']]

    def cards(self, s: Expansion | list[Expansion]) -> list[PlayerCard]:
        if isinstance(s, list):
            ret = []
            for e in s: ret.extend(self._cards(e))
            return ret
        else:
            return self._cards(s)

    def oldest_pulled(self, s: Expansion | list[Expansion]) -> PlayerCard | None:
        pc = self.cards(s)
        lid = min(c.last_received for c in pc)
        return next((c for c in pc if c.last_received == lid), None)

    def newest_pulled(self, s: Expansion | list[Expansion]) -> PlayerCard | None:
        pc = self.cards(s)
        lid = max(c.last_received for c in pc)
        return next((c for c in pc if c.last_received == lid), None)

    def oldest_first(self, s: Expansion | list[Expansion]) -> PlayerCard | None:
        pc = self.cards(s)
        lid = min(c.first_received for c in pc)
        return next((c for c in pc if c.first_received == lid), None)

    def newest_first(self, s: Expansion | list[Expansion]) -> PlayerCard | None:
        pc = self.cards(s)
        lid = max(c.first_received for c in pc)
        return next((c for c in pc if c.first_received == lid), None)


