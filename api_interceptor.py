import asyncio
import json
from playwright.async_api import async_playwright, Response

# Global variable or container to store intercepted payload data
captured_product_data = None

async def handle_response(response: Response):
    """
    Event handler that triggers on every HTTP response received by the browser.
    """
    global captured_product_data
    
    # Filter for target API endpoints using URL keywords/patterns
    # Example: Look for URLs containing "api/products", "inventory", "price", or specific query params
    if "api" in response.url or "json" in response.headers.get("content-type", ""):
        
        # Check if the HTTP status is successful (200 OK)
        if response.status == 200:
            try:
                # Parse response body directly as JSON
                json_data = await response.json()
                
                # Optional: Filter for the specific payload structure you need
                # Example: Check if key fields like 'price' or 'sku' exist in the JSON
                if isinstance(json_data, dict) and ("price" in json_data or "products" in json_data):
                    print(f"\n🎯 Successfully Intercepted Target API: {response.url}")
                    captured_product_data = json_data
            except Exception:
                # Skip non-JSON or unparseable responses
                pass

async def run_interceptor(target_url: str):
    global captured_product_data
    captured_product_data = None  # Reset state
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = await context.new_page()
        
        # 1. Attach network listener BEFORE navigating to the URL
        page.on("response", handle_response)
        
        print(f"Navigating to: {target_url}")
        
        # 2. Navigate to the page - page interactions trigger background XHR/Fetch requests
        await page.goto(target_url, wait_until="networkidle")
        
        # 3. Give additional buffer time if APIs load asynchronously after scroll/interaction
        await page.wait_for_timeout(3000)
        
        await browser.close()
        
        return captured_product_data

if __name__ == "__main__":
    # Example e-commerce listing / demo site that utilizes background JSON/API endpoints
    test_url = "https://dummyjson.com/products/1"  # Replace with target dynamic store page
    
    result = asyncio.run(run_interceptor(test_url))
    
    if result:
        print("\n--- Extracted Raw JSON Data ---")
        print(json.dumps(result, indent=2))
    else:
        print("\n❌ Target API response was not captured.")
