from sqlalchemy.orm import Session

from app.modules.deliverymen.models import Deliveryman
from app.modules.deliverymen import repository
from app.modules.users import repository as user_repository
from app.modules.areas import repository as area_repository
from app.modules.deliverymen.schemas import DeliverymanCreate , DeliverymanUpdate , DeliverymanAreaUpdate

from fastapi import HTTPException , status

def check_area_exists(db : Session , area_id : int) :
    if not area_repository.get_by_id(db , area_id) :
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Area not found !"
        )

def create_deliveryman(
        db : Session,
        data : DeliverymanCreate
) :
    if not user_repository.get_by_id(db , data.user_id) :
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "User not found !"
        )

    check_area_exists(db , data.assigned_area_id)

    existing_deliveryman = repository.get_by_user_id(db , data.user_id)

    if existing_deliveryman :
        raise HTTPException(
            status_code = status.HTTP_409_CONFLICT,
            detail = "This user already has a Deliveryman profile !"
        )

    deliveryman_data = data.model_dump()

    try :
        deliveryman = repository.create(db , deliveryman_data)

        db.commit()

        db.refresh(deliveryman)

        return deliveryman

    except Exception :
        db.rollback()
        raise

def update_deliveryman(
        db : Session,
        deliveryman_id : int,
        data : DeliverymanUpdate | DeliverymanAreaUpdate
) :
    deliveryman = repository.get_by_id(db ,deliveryman_id)

    if not deliveryman :
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Deliveryman not found !"
        )

    update_data = data.model_dump(exclude_unset=True, exclude_none=True)

    if "assigned_area_id" in update_data :
        check_area_exists(db , update_data["assigned_area_id"])

    try :
        deliveryman = repository.update(db , deliveryman , update_data)

        db.commit()
        db.refresh(deliveryman)

        return deliveryman
    except Exception :
        db.rollback()
        raise

def get_deliveryman_by_id(
        db : Session,
        deliveryman_id : int
) :
    deliveryman = repository.get_by_id(db , deliveryman_id)

    if not deliveryman :
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Deliveryman not found"
        )

    return deliveryman


def get_deliveryman_by_user_id(
        db: Session,
        user_id: int
):
    deliveryman = repository.get_by_user_id(db, user_id)

    if not deliveryman:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Deliveryman not found"
        )

    return deliveryman

def get_all_deliverymen(
        db : Session,
        skip : int = 0,
        limit : int = 100
) :
    return repository.get_all(db , skip , limit)

def get_deliverymen_by_area(
        db : Session,
        area_id : int
) :
    return repository.get_by_area_id(db , area_id)

def assign_deliveryman_to_area(
        db : Session,
        deliveryman_id : int,
        data : DeliverymanAreaUpdate
) :
    return update_deliveryman(db , deliveryman_id , data)