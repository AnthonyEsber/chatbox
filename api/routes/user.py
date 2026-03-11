from fastapi import APIRouter

router = APIRouter(prefix='/users')

@router.post("/")
def register():
    pass

@router.get("/")
def get_all_users():
    pass

@router.get("/{id}")
def get_user_by_id():
    pass

@router.patch("/{id}")
def update_user_by_id():
    pass

@router.delete("/{id}")
def delete_user_by_id():
    pass