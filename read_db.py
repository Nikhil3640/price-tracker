import asyncio
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from models import async_session, Product, PriceSnapshot

async def read_database():
    async with async_session() as session:
        # Fetch products along with their price snapshots
        result = await session.execute(
            select(Product).options(selectinload(Product.snapshots))
        )
        products = result.scalars().all()

        print("\n================ DATABASE CONTENTS ================")
        if not products:
            print("No records found in the database.")
            return

        for p in products:
            print(f"\n📦 Product [ID {p.id}]: {p.title}")
            print(f"   URL: {p.url}")
            print(f"   Target Price: ${p.target_price}")
            print(f"   Created At: {p.created_at}")
            print("   --- Price History Snapshots ---")
            
            for snap in p.snapshots:
                stock = "In Stock" if snap.in_stock else "Out of Stock"
                print(f"   • [{snap.timestamp.strftime('%Y-%m-%d %H:%M:%S')}] Price: ${snap.price:.2f} ({stock})")
        
        print("\n===================================================\n")

if __name__ == "__main__":
    asyncio.run(read_database())
