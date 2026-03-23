import selenium
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

def create_webdriver():
    service = Service(ChromeDriverManager().install())
    
    options = Options()
    options.add_argument("--start-maximized")
    
    return selenium.webdriver.Chrome(service=service, options=options)