
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.models.role import Role
from app.schemas.user import UserCreate, UserUpdate
from app.core.security import hash_password


# Create User
async def create_user(
    db: AsyncSession,
    user_data: UserCreate
):
    # Check email
    result = await db.execute(
        select(User).where(User.email == user_data.email)
    )

    if result.scalar_one_or_none():
        raise ValueError("Email already exists")

    # Check phone
    if user_data.phone:
        result = await db.execute(
            select(User).where(User.phone == user_data.phone)
        )

        if result.scalar_one_or_none():
            raise ValueError("Phone already exists")

    # Check role
    result = await db.execute(
        select(Role).where(Role.id == user_data.role_id)
    )

    role = result.scalar_one_or_none()

    if not role:
        raise ValueError("Role not found")

    # Hash password
    user = User(
        full_name=user_data.full_name,
        email=user_data.email,
        phone=user_data.phone,
        hashed_password=hash_password(user_data.password),
        role_id=role.id
    )

    try:
        db.add(user)
        await db.commit()
        await db.refresh(user)

        return user

    except Exception:
        await db.rollback()
        raise


# Get All Users
async def get_all_users(db: AsyncSession):
    result = await db.execute(
        select(User).order_by(User.id)
    )

    return result.scalars().all()


# Get Single User
async def get_user_by_id(
    db: AsyncSession,
    user_id: int
):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )

    return result.scalar_one_or_none()


# Update User
async def update_user(
    db: AsyncSession,
    user_id: int,
    user_data: UserUpdate
):
    user = await get_user_by_id(db, user_id)

    if not user:
        return None

    update_data = user_data.model_dump(exclude_unset=True)

    # Check role
    if update_data.get("role_id") is not None:
        result = await db.execute(
            select(Role).where(
                Role.id == update_data["role_id"]
            )
        )

        if not result.scalar_one_or_none():
            raise ValueError("Role not found")

    # Check phone
    if update_data.get("phone"):
        result = await db.execute(
            select(User).where(
                User.phone == update_data["phone"],
                User.id != user_id
            )
        )

        if result.scalar_one_or_none():
            raise ValueError("Phone already exists")

    # Update fields
    for key, value in update_data.items():
        setattr(user, key, value)

    try:
        await db.commit()
        await db.refresh(user)

        return user

    except Exception:
        await db.rollback()
        raise


# Deactivate User
async def deactivate_user(
    db: AsyncSession,
    user_id: int
):
    user = await get_user_by_id(db, user_id)

    if not user:
        return None

    user.is_active = False

    try:
        await db.commit()
        await db.refresh(user)

        return user

    except Exception:
        await db.rollback()
        raise
