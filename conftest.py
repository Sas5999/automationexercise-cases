from __future__ import annotations

import re
from pathlib import Path
from typing import Generator

import allure
import pytest
from playwright.sync_api import Browser, BrowserContext, Page, Playwright, sync_playwright

from utils.config_reader import get_settings
from utils.logger import configure_logging, get_logger
from utils.test_data_loader import build_test_user, get_checkout_data

PROJECT_ROOT = Path(__file__).resolve().parent
ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"
SCREENSHOTS_DIR = ARTIFACTS_DIR / "screenshots"
DOWNLOADS_DIR = ARTIFACTS_DIR / "downloads"
LOGS_DIR = ARTIFACTS_DIR / "logs"

LOGGER = get_logger(__name__)


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption("--env", action="store", default="dev", help="Config environment name.")


def pytest_configure(config: pytest.Config) -> None:
    for directory in (ARTIFACTS_DIR, SCREENSHOTS_DIR, DOWNLOADS_DIR, LOGS_DIR):
        directory.mkdir(parents=True, exist_ok=True)

    configure_logging(LOGS_DIR / "test-run.log")

    config.addinivalue_line("markers", "ui: UI automation tests")
    config.addinivalue_line("markers", "auth: authentication scenarios")
    config.addinivalue_line("markers", "cart: cart scenarios")
    config.addinivalue_line("markers", "checkout: checkout scenarios")
    config.addinivalue_line("markers", "products: product browsing scenarios")
    config.addinivalue_line("markers", "smoke: important smoke scenarios")


@pytest.fixture(scope="session")
def settings(pytestconfig: pytest.Config) -> dict:
    env_name = pytestconfig.getoption("--env")
    settings = get_settings(env_name)

    override_base_url = getattr(pytestconfig.option, "base_url", None)
    override_browser = getattr(pytestconfig.option, "browser", None)
    headed = getattr(pytestconfig.option, "headed", False)

    if override_base_url:
        settings["base_url"] = override_base_url
    if override_browser:
        settings["browser"] = override_browser

    settings["headless"] = not headed
    return settings


@pytest.fixture(scope="session")
def playwright_instance() -> Generator[Playwright, None, None]:
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="function")
def browser(playwright_instance: Playwright, settings: dict) -> Generator[Browser, None, None]:
    browser_type = getattr(playwright_instance, settings["browser"])
    browser = browser_type.launch(headless=settings["headless"])
    LOGGER.info("Launched %s in %s mode", settings["browser"], "headless" if settings["headless"] else "headed")
    yield browser
    browser.close()


@pytest.fixture(scope="function")
def context(browser: Browser) -> Generator[BrowserContext, None, None]:
    context = browser.new_context(
        viewport={"width": 1536, "height": 960},
        accept_downloads=True,
        ignore_https_errors=True,
    )
    yield context
    context.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext, settings: dict, request: pytest.FixtureRequest) -> Generator[Page, None, None]:
    page = context.new_page()
    page.goto(settings["base_url"], wait_until="domcontentloaded")
    page.set_default_timeout(15_000)
    request.node._page = page
    LOGGER.info("Opened %s for %s", settings["base_url"], request.node.nodeid)
    yield page
    page.close()


@pytest.fixture(scope="session")
def base_url(settings: dict) -> str:
    return settings["base_url"]


@pytest.fixture(scope="function")
def test_user() -> dict:
    return build_test_user()


@pytest.fixture(scope="session")
def checkout_data() -> dict:
    return get_checkout_data()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call" or report.passed:
        return

    page: Page | None = getattr(item, "_page", None)
    if page is None:
        return

    safe_name = re.sub(r"[^a-zA-Z0-9_.-]+", "_", item.nodeid)
    screenshot_path = SCREENSHOTS_DIR / f"{safe_name}.png"

    try:
        page.screenshot(path=str(screenshot_path), full_page=True)
        allure.attach.file(
            str(screenshot_path),
            name="failure-screenshot",
            attachment_type=allure.attachment_type.PNG,
        )
        LOGGER.error("Test failed: %s", item.nodeid)
    except Exception as error:  # pragma: no cover - defensive failure hook
        LOGGER.error("Unable to capture failure artifact for %s: %s", item.nodeid, error)
