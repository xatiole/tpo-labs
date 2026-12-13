from threading import Thread

import pytest

from run import make_server


@pytest.fixture(scope="session")
def site_url():
    with make_server(0) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}"
        finally:
            server.shutdown()
            thread.join()


@pytest.fixture(scope="session")
def chrome_service_path():
    import os
    from pathlib import Path
    from webdriver_manager.chrome import ChromeDriverManager

    os.environ.setdefault("WDM_LOCAL", "1")
    override = os.getenv("TPO_CHROMEDRIVER")
    return str(Path(override).resolve()) if override else ChromeDriverManager().install()


@pytest.fixture
def browser(chrome_service_path):
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service

    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1280,900")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--headless=new")
    driver = webdriver.Chrome(service=Service(chrome_service_path), options=options)
    driver.set_page_load_timeout(20)
    try:
        yield driver
    finally:
        driver.quit()
