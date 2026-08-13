import asyncio
from playwright.async_api import async_playwright

async def scrape_product(url: str):
    """
    Launches a headless browser, navigates to the e-commerce page,
    and extracts dynamic product information.
    """
    async with async_playwright() as p:
        # Launch browser in non-headless mode (headless=False) so you can watch it visually.
        # Set headless=True in production.
        browser = await p.chromium.launch(headless=False)
        
        # Emulate a real desktop browser context
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            viewport={"width": 1280, "height": 800}
        )
        
        page = await context.new_page()
        print(f"Navigating to {url}...")
        
        # Navigate to page and wait until DOM content is loaded
        await page.goto(url, wait_until="domcontentloaded")
        
        # Wait specifically for elements to load (replaces fixed sleep timers)
        # Example target selectors (Adjust these selectors based on your target website)
        try:
            title_element = await page.wait_for_selector("h1", timeout=5000)
            title = await title_element.inner_text() if title_element else "Unknown Title"
        except Exception:
            title = "Title Not Found"

        # Print extracted data
        print(f"--- Scraped Product ---")
        print(f"Title: {title.strip()}")
        print(f"URL: {url}")
        
        await browser.close()
        return {
            "title": title.strip(),
            "url": url
        }

# For testing this file independently
if __name__ == "__main__":
    # Test with a public demo site
    test_url = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
    asyncio.run(scrape_product(test_url))
