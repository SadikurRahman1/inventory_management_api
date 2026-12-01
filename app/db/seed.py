
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.role import Role
from app.models.permission import Permission


ROLE_DATA = [
    {
        "name": "admin",
        "description": "Full system access"
    },
    {
        "name": "manager",
        "description": "Manage products, purchases and sales"
    },
    {
        "name": "salesman",
        "description": "Handle customer sales"
    },
]


PERMISSION_DATA = [
    {"name": "product_create", "description": "Create products"},
    {"name": "product_update", "description": "Update products"},
    {"name": "product_delete", "description": "Delete products"},
    {"name": "product_view", "description": "View products"},
    {"name": "sales_create", "description": "Create sales"},
    {"name": "sales_view", "description": "View sales"},
    {"name": "purchase_manage", "description": "Manage purchases"},
    {"name": "customer_manage", "description": "Manage customers"},
    {"name": "user_manage", "description": "Manage users"},
    {"name": "reports_view", "description": "View reports"},
]


ROLE_PERMISSION_MAP = {
    "admin": [
        "product_create",
        "product_update",
        "product_delete",
        "product_view",
        "sales_create",
        "sales_view",
        "purchase_manage",
        "customer_manage",
        "user_manage",
        "reports_view",
    ],

    "manager": [
        "product_create",
        "product_update",
        "product_view",
        "sales_create",
        "sales_view",
        "purchase_manage",
        "customer_manage",
        "reports_view",
    ],

    "salesman": [
        "product_view",
        "sales_create",
        "customer_manage",
    ],
}


async def seed_roles_and_permissions(db: AsyncSession):

    try:
        # 1. Fetch existing roles
        result = await db.execute(select(Role))

        existing_roles = {
            role.name: role
            for role in result.scalars().all()
        }

        # 2. Create missing roles
        for role_data in ROLE_DATA:

            if role_data["name"] not in existing_roles:
                db.add(Role(**role_data))

        await db.flush()

        # 3. Fetch existing permissions
        result = await db.execute(select(Permission))

        existing_permissions = {
            permission.name: permission
            for permission in result.scalars().all()
        }

        # 4. Create missing permissions
        for permission_data in PERMISSION_DATA:

            if permission_data["name"] not in existing_permissions:
                db.add(Permission(**permission_data))

        await db.flush()

        # 5. Reload all roles with permissions eagerly loaded
        result = await db.execute(
            select(Role)
            .options(selectinload(Role.permissions))
            .execution_options(populate_existing=True)
        )

        roles = {
            role.name: role
            for role in result.scalars().all()
        }

        # 6. Reload permissions
        result = await db.execute(select(Permission))

        permissions = {
            permission.name: permission
            for permission in result.scalars().all()
        }

        # 7. Assign permissions
        for role_name, permission_names in ROLE_PERMISSION_MAP.items():

            role = roles.get(role_name)

            if role is None:
                continue

            role.permissions = [
                permissions[name]
                for name in permission_names
                if name in permissions
            ]

        # 8. Commit
        await db.commit()

        print("Roles and permissions seeded successfully!")

    except Exception:
        await db.rollback()
        raise
