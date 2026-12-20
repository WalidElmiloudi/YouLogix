from sqlalchemy.orm import Session

from app.modules.areas import repository
from app.modules.areas.schemas import AreaCreate , AreaUpdate

from fastapi import HTTPException , status

def create_area(
        db : Session,
        data : AreaCreate,
) :

    area_data = data.model_dump()

    try :
        area = repository.create(db , area_data)

        db.commit()

        db.refresh(area)

        return area

    except Exception :
        db.rollback()
        raise

def update_area(
        db : Session,
        data : AreaUpdate,
        area_id : int
) :
    area = repository.get_by_id(db , area_id)

    if not area :
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Area not found !"
        )

    update_data = data.model_dump(exclude_unset=True)

    try :
        area = repository.update(db , area , update_data)

        db.commit()
        db.refresh(area)

        return area
    except Exception :
        db.rollback()
        raise

def get_area_by_id(
        db : Session,
        area_id : int
) :
    area = repository.get_by_id(db , area_id)

    if not area :
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Area not found"
        )

    return area

def get_all_areas(
        db : Session
) :
    return repository.get_all(db)

def get_active_areas(
        db : Session
) :
    return repository.get_active(db)
