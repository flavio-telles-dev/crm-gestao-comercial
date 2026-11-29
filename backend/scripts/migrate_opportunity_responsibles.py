
import asyncio

from bson import ObjectId

from app.database.connection import (
    connect_to_mongodb,
    close_mongodb_connection,
    database,
)


async def migrate_opportunity_responsibles():
    opportunities_collection = database["opportunities"]
    clients_collection = database["clients"]
    users_collection = database["users"]

    cursor = opportunities_collection.find({
        "responsible_user_id": {"$exists": False}
    })

    migrated = 0
    skipped = 0

    async for opportunity in cursor:
        client_id = opportunity.get("client_id")

        if not client_id or not ObjectId.is_valid(client_id):
            print(
                f"IGNORADA: oportunidade {opportunity['_id']} "
                "- ID de cliente inválido."
            )
            skipped += 1
            continue

        client = await clients_collection.find_one({
            "_id": ObjectId(client_id)
        })

        if not client:
            print(
                f"IGNORADA: oportunidade {opportunity['_id']} "
                "- cliente não encontrado."
            )
            skipped += 1
            continue

        owner_id = client.get("owner_id")

        if not owner_id or not ObjectId.is_valid(owner_id):
            print(
                f"IGNORADA: oportunidade {opportunity['_id']} "
                "- responsável do cliente inválido."
            )
            skipped += 1
            continue

        salesperson = await users_collection.find_one({
            "_id": ObjectId(owner_id),
            "role": "salesperson",
            "is_active": True,
        })

        if not salesperson:
            print(
                f"IGNORADA: oportunidade {opportunity['_id']} "
                "- cliente não pertence a um vendedor ativo."
            )
            skipped += 1
            continue

        result = await opportunities_collection.update_one(
            {
                "_id": opportunity["_id"],
                "responsible_user_id": {"$exists": False},
            },
            {
                "$set": {
                    "responsible_user_id": str(salesperson["_id"])
                }
            },
        )

        if result.modified_count == 1:
            print(
                f"MIGRADA: oportunidade {opportunity['_id']} "
                f"-> vendedor {salesperson['email']}"
            )
            migrated += 1

    print("\n--- RESUMO DA MIGRAÇÃO ---")
    print(f"Oportunidades migradas: {migrated}")
    print(f"Oportunidades ignoradas: {skipped}")


async def main():
    await connect_to_mongodb()

    try:
        await migrate_opportunity_responsibles()
    finally:
        await close_mongodb_connection()


if __name__ == "__main__":
    asyncio.run(main())
