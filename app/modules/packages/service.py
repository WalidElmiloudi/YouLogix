from sqlalchemy.orm import Session

from app.modules.packages import repository
from app.modules.packages.schemas import PackageCreate, PackageUpdate

from fastapi import HTTPException, status


def create_package(
        db: Session,
        data: PackageCreate,
):
    package_data = data.model_dump()

    try:
        package = repository.create(db, package_data)

        db.commit()

        db.refresh(package)

        return package

    except Exception:
        db.rollback()
        raise


def update_package(
        db: Session,
        data: PackageUpdate,
        package_id: int
):
    package = repository.get_by_id(db, package_id)

    if not package:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="package not found !"
        )

    update_data = data.model_dump(exclude_unset=True)

    try:
        package = repository.update(db, package, update_data)

        db.commit()
        db.refresh(package)

        return package
    except Exception:
        db.rollback()
        raise


def get_package_by_id(
        db: Session,
        package_id: int
):
    package = repository.get_by_id(db, package_id)

    if not package:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Package not found"
        )

    return package

def get_package_by_tracking_number(
        db: Session,
        tracking_number : str
):
    package = repository.get_by_tracking_number(db, tracking_number)

    if not package:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Package not found"
        )

    return package

def get_package_by_sender(
        db: Session,
        sender_id : int
):
    return repository.get_by_sender_id(db, sender_id)

def get_package_by_recipient(
        db: Session,
        recipient_id : int
):
    return repository.get_by_recipient_id(db, recipient_id)

def get_package_by_area(
        db: Session,
        area_id : int
):
    return repository.get_by_area_id(db, area_id)

def get_package_by_status(
        db: Session,
        status : str
):
    return repository.get_by_status(db, status)


def get_all_packages(
        db: Session
):
    return repository.get_all(db)
