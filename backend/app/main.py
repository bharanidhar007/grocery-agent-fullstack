from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from .agent import GroceryAgent
from .datasource import MockDataSource

app = FastAPI(title='Grocery Agent API')

class BasketItem(BaseModel):
    name: str
    qty: int = 1

class BasketRequest(BaseModel):
    zip_code: Optional[str] = None
    items: List[BasketItem]

agent = GroceryAgent(datasource=MockDataSource())

@app.post('/process_basket')
async def process_basket(req: BasketRequest):
    result = agent.process_basket(req.dict())
    return result
