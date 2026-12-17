from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.infra.database import get_session
from app.modules.product.service import ProductService
from app.modules.product.schemas import ProductResponse

router = APIRouter(prefix="/api/v1/products", tags=["产品管理的相关接口"])

def get_product_service(session: AsyncSession = Depends(get_session)):
    service = ProductService(session)
    yield service

@router.get("",response_model=list[ProductResponse])
async def list_products(
        category: str | None = None,
        service: ProductService = Depends(get_product_service)
)->list[ProductResponse]:
    # 2.执行查询
    return await service.list_products(category)

