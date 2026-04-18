from pydantic import BaseModel, Field
from typing import Optional


class ReviewBase(BaseModel):
    product_id: int = Field(
        ..., description="ID del producto el cual se le hizo una reseña"
    )
    user_id: int = Field(..., description="ID del usuario haciendo al review")
    rating: int = Field(..., ge=1, le=5, description="Rating de 1 a 5 estrellas")
    comment: Optional[str] = Field(
        None, description="Opcionalmente dejar un comentario", max_length=100
    )
    is_verified_purchase: bool = Field(
        default=False,
        description="Si la plataforma puede verificar que el usuario que dejo la review compro el producto",
    )


class ReviewCreate(ReviewBase):
    pass


class ReviewRead(ReviewBase):
    id: int
