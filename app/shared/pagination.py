from typing import Annotated

from fastapi import Query

from app.core.config import settings

Skip = Annotated[int , Query(ge = 0)]
Limit = Annotated[int , Query(ge = 1 , le = settings.MAX_PAGE_SIZE)]
