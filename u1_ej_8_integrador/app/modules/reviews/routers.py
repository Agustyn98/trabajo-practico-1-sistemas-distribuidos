from fastapi import APIRouter, HTTPException, Path, Query, status
from typing import List
from . import schemas, services

router = APIRouter(prefix="/reviews", tags=["Reviews"])


# curl -X POST "http://localhost:8000/reviews/" -H "Content-Type: application/json" -d '{"title": "Great!", "rating": 2, "content": "no malisimo"}'
@router.post(
    "/", response_model=schemas.ReviewRead, status_code=status.HTTP_201_CREATED
)
def alta_review(review: schemas.ReviewCreate):
    try:
        return services.crear(review)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=str(e)
        )


# http://localhost:8000/reviews/
# http://localhost:8000/reviews/?skip=10&limit=20
@router.get(
    "/", response_model=List[schemas.ReviewRead], status_code=status.HTTP_200_OK
)
def listar_reviews(skip: int = Query(0, ge=0), limit: int = Query(10, le=50)):
    return services.obtener_todas(skip, limit)


# http://localhost:8000/reviews/42
@router.get("/{id}", response_model=schemas.ReviewRead, status_code=status.HTTP_200_OK)
def detalle_review(id: int = Path(..., gt=0)):
    review = services.obtener_por_id(id)
    if not review:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Review no encontrada"
        )
    return review


# curl -X PUT "http://localhost:8000/reviews/1" -H "Content-Type: application/json" -d '{"title": "Review actualizada", "rating": 4, "content": "..."}'
@router.put("/{id}", response_model=schemas.ReviewRead, status_code=status.HTTP_200_OK)
def actualizar_review(review: schemas.ReviewCreate, id: int = Path(..., gt=0)):
    actualizada = services.actualizar_total(id, review)
    if not actualizada:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Review no encontrada"
        )
    return actualizada


# curl -X DELETE "http://localhost:8000/reviews/1"
@router.delete(
    "/{id}",
    response_model=schemas.ReviewRead,
    status_code=status.HTTP_200_OK,
)
def borrar_review(id: int = Path(..., gt=0)):
    eliminada = services.eliminar(id)
    if not eliminada:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Review no encontrada"
        )
    return eliminada