import unittest
from urllib.parse import quote

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from scraperHelpers import check_stock_zara


class ZaraSelectorTest(unittest.TestCase):
    def test_sizes_after_render(self):
        options = webdriver.ChromeOptions()
        options.add_argument("--headless=new")
        options.add_argument("--disable-gpu")
        import os
        if os.getenv("TEST_CHROME_NO_SANDBOX"):
            options.add_argument("--no-sandbox")
        with webdriver.Chrome(service=Service(os.getenv("CHROMEDRIVER")), options=options) as driver:
            html = """
            <script type="application/ld+json">
            {"@type":"Product","size":"XL","offers":{"availability":"OutOfStock"}}
            </script>
            <div class="size-selector product-detail-size-selector-std__size-selector">
            <ul class="size-selector-sizes"></ul></div>
            <script>
            window.clicked = false;
            document.onclick = () => window.clicked = true;
            setTimeout(() => {
              for (const size of ['XS', 'S', 'M', 'L', 'XL']) {
                const sold = ['XS', 'S'].includes(size);
                document.querySelector('ul').insertAdjacentHTML('beforeend', `
                  <li class="size-selector-sizes__size size-selector-sizes-size size-selector-sizes-size--enabled">
                    <button class="size-selector-sizes-size__button" data-qa-action="size-${sold ? 'out-of' : 'in'}-stock">
                      <div data-qa-qualifier="size-selector-sizes-size-label">${size}</div>
                      ${sold ? '<div>Ähnliche Produkte</div>' : ''}
                    </button>
                  </li>`);
              }
            }, 300);
            </script>"""
            driver.get("data:text/html;charset=utf-8," + quote(html))
            for size in ["XL", "XS", "S", "M", "L"]:
                expected = False if size in ("XS", "S") else size
                self.assertEqual(check_stock_zara(driver, [size]), expected)
            self.assertEqual(check_stock_zara(driver, ["S", "M"]), "M")
            self.assertFalse(driver.execute_script("return window.clicked"))
