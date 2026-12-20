from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.modules.areas import repository
from app.modules.areas.models import Area
from app.modules.areas.schemas import AreaCreate, AreaUpdate


def create_area(db: Session, data: AreaCreate):
    # Check whether an area with the same postal code already exists.
    existing_area = repository.get_by_postal_code(
        db, data.postal_code
    )

    if existing_area:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="An area with this postal code already exists."
        )

    try:
        area = Area(**data.model_dump())

        area = repository.create(db, area)

        db.commit()
        db.refresh(area)

        return area

    except Exception:
        db.rollback()
        raise


def get_area_by_id(db: Session, area_id: int):
    area = repository.get_by_id(db, area_id)

    if not area:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Area not found."
        )

    return area


def get_all_areas(db: Session, skip: int = 0, limit: int = 100):
    return repository.get_all(db, skip, limit)


def get_active_areas(db: Session):
    return repository.get_active_areas(db)


def update_area(
    db: Session,
    area_id: int,
    data: AreaUpdate
):
    area = get_area_by_id(db, area_id)

    update_data = data.model_dump(exclude_unset=True, exclude_none=True)

    # Check postal code uniqueness if it is being changed.
    new_postal_code = update_data.get("postal_code")

    if new_postal_code and new_postal_code != area.postal_code:
        existing_area = repository.get_by_postal_code(
            db, new_postal_code
        )

        if existing_area:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="An area with this postal code already exists."
            )

    try:
        area = repository.update(db, area, update_data)

        db.commit()
        db.refresh(area)

        return area

    except Exception:
        db.rollback()
        raise


def activate_area(db: Session, area_id: int):
    area = get_area_by_id(db, area_id)

    if area.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Area is already active."
        )

    try:
        area = repository.activate(db, area)

        db.commit()
        db.refresh(area)

        return area

    except Exception:
        db.rollback()
        raise


def deactivate_area(db: Session, area_id: int):
    area = get_area_by_id(db, area_id)

    if not area.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Area is already inactive."
        )

    try:
        area = repository.deactivate(db, area)

        db.commit()
        db.refresh(area)

        return area

    except Exception:
        db.rollback()
        raise