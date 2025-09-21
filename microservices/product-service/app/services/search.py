# microservices/product-service/app/services/search.py
from elasticsearch import AsyncElasticsearch
from typing import List, Dict, Any
from app.models import Product

class SearchService:
    def __init__(self, elasticsearch_url: str):
        self.es = AsyncElasticsearch([elasticsearch_url])
        self.index_name = "products"
    
    async def create_index(self):
        mapping = {
            "mappings": {
                "properties": {
                    "name": {
                        "type": "text",
                        "analyzer": "standard",
                        "fields": {
                            "keyword": {"type": "keyword"}
                        }
                    },
                    "description": {"type": "text"},
                    "categories": {"type": "keyword"},
                    "price": {"type": "float"},
                    "is_active": {"type": "boolean"},
                    "is_featured": {"type": "boolean"},
                    "created_at": {"type": "date"}
                }
            }
        }
        
        await self.es.indices.create(
            index=self.index_name,
            body=mapping,
            ignore=400  # ignore if index already exists
        )
    
    async def index_product(self, product: Product):
        doc = {
            "name": product.name,
            "description": product.description,
            "categories": [cat.name for cat in product.categories],
            "price": float(product.price),
            "is_active": product.is_active,
            "is_featured": product.is_featured,
            "created_at": product.created_at
        }
        
        await self.es.index(
            index=self.index_name,
            id=str(product.id),
            body=doc
        )
    
    async def search_products(
        self, 
        query: str = None,
        categories: List[str] = None,
        min_price: float = None,
        max_price: float = None,
        page: int = 1,
        size: int = 20
    ) -> Dict[str, Any]:
        
        search_body = {
            "query": {
                "bool": {
                    "must": [],
                    "filter": []
                }
            },
            "from": (page - 1) * size,
            "size": size,
            "sort": [{"created_at": {"order": "desc"}}]
        }
        
        # Text search
        if query:
            search_body["query"]["bool"]["must"].append({
                "multi_match": {
                    "query": query,
                    "fields": ["name^2", "description"],
                    "type": "best_fields",
                    "fuzziness": "AUTO"
                }
            })
        else:
            search_body["query"]["bool"]["must"].append({"match_all": {}})
        
        # Category filter
        if categories:
            search_body["query"]["bool"]["filter"].append({
                "terms": {"categories": categories}
            })
        
        # Price range filter
        price_range = {}
        if min_price is not None:
            price_range["gte"] = min_price
        if max_price is not None:
            price_range["lte"] = max_price
        
        if price_range:
            search_body["query"]["bool"]["filter"].append({
                "range": {"price": price_range}
            })
        
        # Only active products
        search_body["query"]["bool"]["filter"].append({
            "term": {"is_active": True}
        })
        
        result = await self.es.search(
            index=self.index_name,
            body=search_body
        )
        
        return result