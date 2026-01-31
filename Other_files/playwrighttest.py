from playwright.sync_api import sync_playwright


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.gettyimages.in/search/more-like-this/2228275773?family=editorial&assettype=image&phrase=twice")
    image_url = page.query_selector('img').get_attribute('src')
    print(image_url)