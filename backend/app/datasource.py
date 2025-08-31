import json
from typing import List, Dict, Any, Optional
from pathlib import Path

class DataSource:
    def search_item(self, name: str, zip_code: Optional[str]=None) -> List[Dict[str,Any]]:
        raise NotImplementedError()
    def name(self): raise NotImplementedError()

class MockDataSource(DataSource):
    def __init__(self, data_file: str = None):
        base = Path(__file__).parent
        file = data_file or (base / 'sample_data.json')
        with open(file,'r', encoding='utf-8') as f:
            self.products = json.load(f)

    def name(self):
        return 'mock'

    def search_item(self, name: str, zip_code: Optional[str]=None):
        # simple substring match in name + category
        name_low = name.lower()
        results = []
        for p in self.products:
            if name_low in p['name'].lower() or name_low in p.get('category','').lower():
                results.append(p)
        # if none, return products that share at least first token
        if not results:
            token = name_low.split()[0]
            for p in self.products:
                if token in p['name'].lower():
                    results.append(p)
        return results
