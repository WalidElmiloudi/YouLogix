from sqlalchemy.orm import Session

from app.modules.deliverymen.models import Deliveryman
from app.modules.deliverymen import repository
from app.modules.users.models import User
from app.modules.deliverymen.schemas import DeliverymanCreate , DeliverymanUpdate

from fastapi import HTTPException , status

def create_deliveryman(
        db : Session,
        data : DeliverymanCreate,
        current_user : User
) :
    existing_deliveryman = repository.get_by_user_id(db , current_user.id)

    if existing_deliveryman :
        raise HTTPException(
            status_code = status.HTTP_409_CONFLICT,
            detail = "This user already has a Deliveryman profile !"
        )

    deliveryman_data = data.model_dump()

    deliveryman_data["user_id"] = current_user.id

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
        data : DeliverymanUpdate,
        deliveryman_id
) :
    deliveryman = repository.get_by_id(db ,deliveryman_id.id)

    if not deliveryman :
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Deliveryman not found !"
        )

    update_data = data.model_dump(exclude_unset=True)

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
        db : Session
) :
    return repository.get_all(db)

def get_deliverymen_by_area(
        db : Session,
        area_id : int
) :
    return repository.get_by_area_id(db , area_id)

def assign_deliveryman_to_area(
        db : Session,
        deliveryman_id,
        data : DeliverymanUpdate
) :
    return update_deliveryman(db , data , deliveryman_id)