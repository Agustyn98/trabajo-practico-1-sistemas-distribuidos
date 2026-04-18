from typing import List, Optional
from .schemas import ReviewCreate, ReviewRead

# Simulamos algunos registros iniciales
db_reviews: List[ReviewRead] = [
    ReviewRead(id=1, product_id=1, user_id=101, rating=5, comment="Excelente producto", is_verified_purchase=True),
    ReviewRead(id=2, product_id=2, user_id=102, rating=4, comment="Buenardo, lo recomiendo", is_verified_purchase=False),
]
id_counter = 3


def crear(data: ReviewCreate) -> ReviewRead:
    global id_counter
    # chequear si ya existe una review para este producto de este usuario
    for r in db_reviews:
        if r.product_id == data.product_id and r.user_id == data.user_id:
            raise ValueError("El usuario ya ha dejado una reseña para este producto")
            
    nueva = ReviewRead(id=id_counter, **data.model_dump())
    db_reviews.append(nueva)
    id_counter += 1
    return nueva


def obtener_todas(skip: int = 0, limit: int = 10) -> List[ReviewRead]:
    return db_reviews[skip : skip + limit]


def obtener_por_id(id: int) -> Optional[ReviewRead]:
    for r in db_reviews:
        if r.id == id:
            return r
    return None


def actualizar_total(id: int, data: ReviewCreate) -> Optional[ReviewRead]:
    for index, r in enumerate(db_reviews):
        if r.id == id:
            actualizada = ReviewRead(id=id, **data.model_dump())
            db_reviews[index] = actualizada
            return actualizada
    return None


def eliminar(id: int) -> Optional[ReviewRead]:
    for index, r in enumerate(db_reviews):
        if r.id == id:
            eliminada = db_reviews.pop(index)
            return eliminada
    return None
