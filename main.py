import asyncio
from models import init_db, async_session, Product, PriceSnapshot
from scraper import scrape_product

async def main():
    # 1. Initialize the SQLite database tables
    print("Initializing Database...")
    await init_db()
    
    # 2. Target URL to scrape
    target_url = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
    
    # 3. Run scraper
    scraped_data = await scrape_product(target_url)
    
    # 4. Save/Update database
    async with async_session() as session:
        async with session.begin():
            # Check if product exists
            from sqlalchemy import select
            result = await session.execute(select(Product).where(Product.url == target_url))
            product = result.scalar_one_or_none()
            
            if not product:
                product = Product(
                    title=scraped_data["title"],
                    url=target_url,
                    target_price=50.0  # Example target price limit
                )
                session.add(product)
                await session.flush() # Populate product.id
            
            # Record a price snapshot (hardcoded sample price for demo)
            snapshot = PriceSnapshot(
                product_id=product.id,
                price=51.77,
                in_stock=True
            )
            session.add(snapshot)
            
    print("Scraped data and snapshot saved to database successfully!")

if __name__ == "__main__":
    asyncio.run(main())
