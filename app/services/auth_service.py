
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.user import User
from app.models.role import Role
from app.schemas.auth import UserRegister, UserLogin
from app.core.security import hash_password, verify_password


class AuthService:

    @staticmethod
    async def register_user(
        db: AsyncSession,
        user_data: UserRegister
    ):
        # Check existing email
        result = await db.execute(
            select(User).where(User.email == user_data.email)
        )
        existing_email = result.scalar_one_or_none()

        if existing_email:
            raise ValueError("Email already registered")

        # Check existing phone
        if user_data.phone:
            result = await db.execute(
                select(User).where(User.phone == user_data.phone)
            )
            existing_phone = result.scalar_one_or_none()

            if existing_phone:
                raise ValueError("Phone number already registered")

        # Get default role
        result = await db.execute(
            select(Role).where(Role.name == "salesman")
        )
        default_role = result.scalar_one_or_none()

        if not default_role:
            raise ValueError("Default role not found. Run seed first.")

        # Create user
        user = User(
            full_name=user_data.full_name,
            email=user_data.email,
            phone=user_data.phone,
            hashed_password=hash_password(user_data.password),
            role=default_role
        )

        try:
            db.add(user)
            await db.commit()
            await db.refresh(user)

            return user

        except Exception:
            await db.rollback()
            raise

    @staticmethod
    async def login_user(
        db: AsyncSession,
        login_data: UserLogin
    ):
        result = await db.execute(
            select(User)
            .options(selectinload(User.role))
            .where(User.email == login_data.email)
        )

        user = result.scalar_one_or_none()

        if not user:
            return None

        if not verify_password(
            login_data.password,
            user.hashed_password
        ):
            return None

        if not user.is_active:
            return None

        return user
