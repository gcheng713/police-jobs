"""Base scraper class with common functionality."""
from typing import Optional, Dict, Any, List
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time

from .logger import get_logger
from .config import get_config
from .exceptions import ScrapingError, ElementNotFoundError, TimeoutError


class BaseScraper:
    """Base class for all LinkedIn scrapers."""
    
    def __init__(
        self,
        driver: Optional[webdriver.Chrome] = None,
        close_on_complete: bool = True,
        timeout: int = 10
    ):
        """
        Initialize base scraper.
        
        Args:
            driver: Selenium WebDriver instance
            close_on_complete: Whether to close driver after scraping
            timeout: Default timeout for element waits
        """
        self.driver = driver
        self.close_on_complete = close_on_complete
        self.timeout = timeout
        self.logger = get_logger()
        self.config = get_config()
        
    def _wait_for_element(
        self,
        selector: str,
        by: By = By.CSS_SELECTOR,
        timeout: Optional[int] = None
    ):
        """
        Wait for element to be present.
        
        Args:
            selector: Element selector
            by: Selenium By strategy
            timeout: Custom timeout
            
        Returns:
            WebElement if found
            
        Raises:
            TimeoutError: If element not found within timeout
        """
        timeout = timeout or self.timeout
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((by, selector))
            )
            return element
        except TimeoutException:
            raise TimeoutError(f"Element '{selector}' not found within {timeout} seconds")
    
    def _find_element_safe(
        self,
        selector: str,
        by: By = By.CSS_SELECTOR,
        default: Any = None
    ):
        """
        Find element safely, returning default if not found.
        
        Args:
            selector: Element selector
            by: Selenium By strategy
            default: Default value if element not found
            
        Returns:
            Element or default value
        """
        try:
            return self.driver.find_element(by, selector)
        except NoSuchElementException:
            self.logger.debug(f"Element not found: {selector}")
            return default
    
    def _find_elements_safe(
        self,
        selector: str,
        by: By = By.CSS_SELECTOR
    ) -> List:
        """
        Find multiple elements safely.
        
        Args:
            selector: Element selector
            by: Selenium By strategy
            
        Returns:
            List of elements (empty if none found)
        """
        try:
            return self.driver.find_elements(by, selector)
        except NoSuchElementException:
            self.logger.debug(f"Elements not found: {selector}")
            return []
    
    def _get_text_safe(
        self,
        element,
        default: str = ""
    ) -> str:
        """
        Get text from element safely.
        
        Args:
            element: WebElement or None
            default: Default value if element is None
            
        Returns:
            Element text or default
        """
        if element:
            try:
                return element.text.strip()
            except Exception as e:
                self.logger.debug(f"Could not get text from element: {e}")
        return default
    
    def _scroll_to_element(self, element):
        """Scroll element into view."""
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        time.sleep(0.5)  # Wait for scroll to complete
    
    def _scroll_to_bottom(self):
        """Scroll to bottom of page."""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(self.config.scroll_pause_time)
    
    def _click_safe(self, element) -> bool:
        """
        Click element safely.
        
        Args:
            element: WebElement to click
            
        Returns:
            True if click successful, False otherwise
        """
        if not element:
            return False
            
        try:
            self._scroll_to_element(element)
            element.click()
            return True
        except Exception as e:
            self.logger.debug(f"Could not click element: {e}")
            # Try JavaScript click as fallback
            try:
                self.driver.execute_script("arguments[0].click();", element)
                return True
            except Exception:
                return False
    
    def _extract_data_safely(
        self,
        extraction_func,
        default: Any = None,
        error_msg: str = "Data extraction failed"
    ):
        """
        Safely extract data with error handling.
        
        Args:
            extraction_func: Function to extract data
            default: Default value on error
            error_msg: Error message to log
            
        Returns:
            Extracted data or default
        """
        try:
            return extraction_func()
        except Exception as e:
            self.logger.warning(f"{error_msg}: {e}")
            return default
    
    def navigate_to_url(self, url: str):
        """
        Navigate to URL with error handling.
        
        Args:
            url: URL to navigate to
            
        Raises:
            ScrapingError: If navigation fails
        """
        try:
            self.driver.get(url)
            time.sleep(2)  # Wait for initial page load
        except Exception as e:
            raise ScrapingError(f"Failed to navigate to {url}: {e}")
    
    def scrape(self) -> Dict[str, Any]:
        """
        Main scraping method to be implemented by subclasses.
        
        Returns:
            Scraped data as dictionary
        """
        raise NotImplementedError("Subclasses must implement scrape()")
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Convert scraped data to dictionary.
        
        Returns:
            Data as dictionary
        """
        raise NotImplementedError("Subclasses must implement to_dict()")
    
    def close(self):
        """Close the WebDriver if configured to do so."""
        if self.close_on_complete and self.driver:
            self.driver.quit()