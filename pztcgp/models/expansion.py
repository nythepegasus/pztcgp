
# dict_keys(['expansionId', 'name', 'logoAssetUrl', 'packSetAssetUrl', 'slug', 'displayName', 'cardCount', 'isPromo', 'url', 'sortOrderPriority', 'packIds', 'bgColorLeft', 'bgColorRight', 'displaySchedule'])
class Expansion:
    def __init__(self, eid: str, name: str, count: int, packs: list[str]):
        self.eid = eid
        self.name = name
        self.count = count
        self.packs = packs

    def __repr__(self):
        return f"{self.__class__.__name__}({self.eid!r}, {self.name!r}, {self.count!r})"

    @classmethod
    def from_api(cls, d: dict):
        return cls(
            d['expansionId'],
            d['displayName'],
            int(d['cardCount']) if d['expansionId'] != 'PROMO-A' else 100,
            d['packIds'],
        )

