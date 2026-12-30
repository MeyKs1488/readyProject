from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from config import CHROME_PROFILE_PATH, PROFILE_NAME, USER_AGENT, PROXY_SERVER

def init_driver():
    chrome_options = Options()
    
    chrome_options.add_argument(f"--user-data-dir={CHROME_PROFILE_PATH}")
    chrome_options.add_argument(f"--profile-directory={PROFILE_NAME}")
    chrome_options.add_argument("--remote-debugging-port=9225")
    
    # НОМЕР 2: Проксі
    if PROXY_SERVER:
        chrome_options.add_argument(f'--proxy-server={PROXY_SERVER}')

    # НОМЕР 3: Стабільність (ігнорування помилок)
    chrome_options.add_argument("--ignore-certificate-errors")
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    chrome_options.add_argument(f"user-agent={USER_AGENT}")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option("useAutomationExtension", False)

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
        "source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
    })
    return driver