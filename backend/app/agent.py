import difflib
from typing import List, Dict, Any
from .datasource import DataSource

class GroceryAgent:
    def __init__(self, datasource: DataSource):
        self.datasource = datasource

    def _match_item(self, name: str, zip_code: str = None):
        # search datasource for candidates
        candidates = self.datasource.search_item(name, zip_code=zip_code)
        if not candidates:
            return None
        # fuzzy match based on name closeness
        names = [c['name'] for c in candidates]
        close = difflib.get_close_matches(name, names, n=3, cutoff=0.4)
        # return best candidate (lowest price per unit among close matches)
        filtered = [c for c in candidates if c['name'] in close] if close else candidates
        filtered.sort(key=lambda x: x.get('price', 999999) / max(1, x.get('size_qty',1)))
        return filtered[0]

    def process_basket(self, request: Dict[str, Any]) -> Dict[str, Any]:
        zip_code = request.get('zip_code')
        items = request.get('items', [])
        matches = []
        substitutions = []
        total = 0.0
        for it in items:
            name = it['name']
            qty = it.get('qty',1)
            candidate = self._match_item(name, zip_code=zip_code)
            if candidate:
                matches.append({
                    'requested': name,
                    'matched_name': candidate['name'],
                    'store_id': candidate.get('store_id'),
                    'price': candidate.get('price'),
                    'size': candidate.get('size'),
                    'category': candidate.get('category'),
                    'qty': qty,
                    'line_total': round(candidate.get('price',0.0) * qty, 2)
                })
                total += candidate.get('price',0.0) * qty
            else:
                substitutions.append({
                    'requested': name,
                    'suggestions': []
                })
        return {
            'meta': {'datasource': self.datasource.name()},
            'matches': matches,
            'substitutions': substitutions,
            'total': round(total,2)
        }
