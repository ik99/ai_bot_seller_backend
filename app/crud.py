from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import Person, Organization, Client


async def get_or_create_person(db: AsyncSession, name: str):
    result = await db.execute(select(Person).where(Person.name == name))
    person = result.scalars().first()
    if not person:
        person = Person(name=name)
        db.add(person)
        await db.commit()
        await db.refresh(person)
    return person


async def get_or_create_org(db: AsyncSession, name: str):
    result = await db.execute(select(Organization).where(Organization.name == name))
    org = result.scalars().first()
    if not org:
        org = Organization(name=name)
        db.add(org)
        await db.commit()
        await db.refresh(org)
    return org


async def get_client_by_email(db: AsyncSession, email: str):
    result = await db.execute(select(Client).where(Client.email == email))
    return result.scalars().first()


async def create_client(db: AsyncSession, data):
    name = getattr(data.fields, "NAME", None)
    email = data.fields.EMAIL[0].VALUE
    phone = data.fields.PHONE[0].VALUE
    source = getattr(data.fields, "SOURCE_ID", "UNKNOWN")

    person = await get_or_create_person(db, name or "Неизвестно")
    org = await get_or_create_org(db, source or "UNKNOWN")

    new_client = Client(
        person_id=person.unique_id,
        organization_id=org.unique_id,
        email=email,
        phone_number=phone,
    )

    db.add(new_client)
    await db.commit()
    await db.refresh(new_client)
    return new_client
