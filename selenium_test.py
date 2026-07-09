from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options

# Set up Firefox options
options = Options()
options.add_argument("--headless")  # Runs without opening a visible window

try:
    # This automatically searches for geckodriver in your system PATH
    driver = webdriver.Firefox(options=options)
    
    print("Success! Firefox is compatible and reachable.")
    print(f"Browser version: {driver.capabilities['browserVersion']}")
    
    driver.quit()
except Exception as e:
    print(f"Connection failed: {e}")
