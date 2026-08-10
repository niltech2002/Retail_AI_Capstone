from fastapi import APIRouter

from app.api.v1.endpoints import chat, comparisons, feedback, health, insights, products, recommendations

api_router = APIRouter()
api_router.include_router(health.router, tags=["system"])
api_router.include_router(products.router, prefix="/products", tags=["products"])
api_router.include_router(recommendations.router, prefix="/recommendations", tags=["recommendations"])
api_router.include_router(comparisons.router, prefix="/comparisons", tags=["comparisons"])
api_router.include_router(chat.router, prefix="/chat", tags=["chat"])
api_router.include_router(insights.router, prefix="/insights", tags=["insights"])
api_router.include_router(feedback.router, prefix="/feedback", tags=["feedback"])
