"""Captura evidencias de la app real para la entrega académica."""
from pathlib import Path

from playwright.sync_api import sync_playwright

APP_URL = "http://127.0.0.1:8501"
PROJECT_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_DIR / "artifacts"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True, args=["--no-sandbox"])
        page = browser.new_page(
            viewport={"width": 1440, "height": 1000},
            device_scale_factor=1,
        )
        page.goto(APP_URL, wait_until="domcontentloaded", timeout=120_000)
        page.get_by_text("Resumen de tu búsqueda", exact=True).wait_for(timeout=120_000)
        page.wait_for_timeout(2500)
        page.screenshot(path=str(OUTPUT_DIR / "01-explorar-propiedades.png"), full_page=True)

        page.get_by_role("tab", name="Comparar el mercado").click()
        page.wait_for_timeout(1800)
        page.screenshot(path=str(OUTPUT_DIR / "02-comparar-mercado.png"), full_page=True)

        page.get_by_role("tab", name="Datos y metodología").click()
        page.wait_for_timeout(1800)
        page.screenshot(path=str(OUTPUT_DIR / "03-datos-metodologia.png"), full_page=True)
        browser.close()


if __name__ == "__main__":
    main()
