"""Create the first admin account.

Run from the project root : python -m scripts.create_admin
"""
from getpass import getpass

from pydantic import ValidationError

# Importing the app loads every model, which SQLAlchemy needs for relationships.
import app.main  # noqa: F401

from app.core.database import SessionLocal
from app.core.security import hash_password
from app.modules.users import repository
from app.modules.users.models import User
from app.modules.users.schemas import UserCreate


def create_admin():
    try :
        data = UserCreate(
            email = input("Admin email : "),
            password = getpass("Admin password : "),
            role = "admin"
        )
    except ValidationError as exc :
        for error in exc.errors():
            print(f"{error['loc'][0]} : {error['msg']}")
        return

    with SessionLocal() as db :
        if repository.get_by_email(db , str(data.email)) :
            print("This email is already registered.")
            return

        repository.create(
            db ,
            User(
                email = str(data.email),
                password_hash = hash_password(data.password),
                role = data.role
            )
        )
        db.commit()

    print("Admin created.")


if __name__ == "__main__":
    create_admin()
