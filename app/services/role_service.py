
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.role import Role
from app.schemas.role import RoleCreate, RoleUpdate


class RoleService:

    @staticmethod
    async def create_role(
        db: AsyncSession,
        role_data: RoleCreate
    ):
        # Check existing role
        result = await db.execute(
            select(Role).where(Role.name == role_data.name)
        )

        existing_role = result.scalar_one_or_none()

        if existing_role:
            raise ValueError("Role already exists")

        role = Role(**role_data.model_dump())

        db.add(role)
        await db.commit()
        await db.refresh(role)

        return role

    @staticmethod
    async def get_all_roles(db: AsyncSession):
        result = await db.execute(
            select(Role).order_by(Role.id)
        )

        return result.scalars().all()

    @staticmethod
    async def get_role_by_id(
        db: AsyncSession,
        role_id: int
    ):
        result = await db.execute(
            select(Role).where(Role.id == role_id)
        )

        return result.scalar_one_or_none()

    @staticmethod
    async def update_role(
        db: AsyncSession,
        role_id: int,
        role_data: RoleUpdate
    ):
        role = await RoleService.get_role_by_id(db, role_id)

        if not role:
            return None

        update_data = role_data.model_dump(exclude_unset=True)

        if "name" in update_data and update_data["name"] != role.name:
            result = await db.execute(
                select(Role).where(Role.name == update_data["name"])
            )

            if result.scalar_one_or_none():
                raise ValueError("Role name already exists")

        for key, value in update_data.items():
            setattr(role, key, value)

        await db.commit()
        await db.refresh(role)

        return role

    @staticmethod
    async def delete_role(
        db: AsyncSession,
        role_id: int
    ):
        role = await RoleService.get_role_by_id(db, role_id)

        if not role:
            return None

        await db.delete(role)
        await db.commit()

        return True
