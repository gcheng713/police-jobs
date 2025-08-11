"""Configuration management for LinkedIn Scraper."""
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Optional
import json


@dataclass
class ScraperConfig:
    """Configuration for LinkedIn scraper."""
    
    # Browser settings
    chromedriver_path: Optional[str] = None
    headless: bool = False
    browser_options: dict = None
    
    # LinkedIn credentials
    linkedin_email: Optional[str] = None
    linkedin_password: Optional[str] = None
    use_cookies: bool = False
    cookies_file: Optional[str] = None
    
    # Scraping settings
    scroll_pause_time: float = 1.0
    max_retries: int = 3
    timeout: int = 10
    rate_limit_delay: float = 2.0
    
    # Logging
    log_level: str = "INFO"
    log_file: Optional[str] = None
    
    def __post_init__(self):
        """Validate and set defaults."""
        if self.browser_options is None:
            self.browser_options = {}
            
        # Try to get chromedriver from environment if not set
        if not self.chromedriver_path:
            self.chromedriver_path = os.environ.get("CHROMEDRIVER")
            
        # Try to get LinkedIn credentials from environment
        if not self.linkedin_email:
            self.linkedin_email = os.environ.get("LINKEDIN_EMAIL")
        if not self.linkedin_password:
            self.linkedin_password = os.environ.get("LINKEDIN_PASSWORD")
    
    @classmethod
    def from_file(cls, config_file: str) -> "ScraperConfig":
        """Load configuration from JSON file."""
        with open(config_file, 'r') as f:
            config_data = json.load(f)
        return cls(**config_data)
    
    @classmethod
    def from_env(cls) -> "ScraperConfig":
        """Create configuration from environment variables."""
        return cls(
            chromedriver_path=os.environ.get("CHROMEDRIVER"),
            headless=os.environ.get("HEADLESS", "false").lower() == "true",
            linkedin_email=os.environ.get("LINKEDIN_EMAIL"),
            linkedin_password=os.environ.get("LINKEDIN_PASSWORD"),
            use_cookies=os.environ.get("USE_COOKIES", "false").lower() == "true",
            cookies_file=os.environ.get("COOKIES_FILE"),
            scroll_pause_time=float(os.environ.get("SCROLL_PAUSE_TIME", "1.0")),
            max_retries=int(os.environ.get("MAX_RETRIES", "3")),
            timeout=int(os.environ.get("TIMEOUT", "10")),
            rate_limit_delay=float(os.environ.get("RATE_LIMIT_DELAY", "2.0")),
            log_level=os.environ.get("LOG_LEVEL", "INFO"),
            log_file=os.environ.get("LOG_FILE")
        )
    
    def to_dict(self) -> dict:
        """Convert configuration to dictionary."""
        return {
            "chromedriver_path": self.chromedriver_path,
            "headless": self.headless,
            "browser_options": self.browser_options,
            "linkedin_email": self.linkedin_email,
            "linkedin_password": "***" if self.linkedin_password else None,
            "use_cookies": self.use_cookies,
            "cookies_file": self.cookies_file,
            "scroll_pause_time": self.scroll_pause_time,
            "max_retries": self.max_retries,
            "timeout": self.timeout,
            "rate_limit_delay": self.rate_limit_delay,
            "log_level": self.log_level,
            "log_file": self.log_file
        }


# Global configuration instance
_config: Optional[ScraperConfig] = None


def get_config() -> ScraperConfig:
    """Get the global configuration instance."""
    global _config
    if _config is None:
        _config = ScraperConfig.from_env()
    return _config


def set_config(config: ScraperConfig) -> None:
    """Set the global configuration instance."""
    global _config
    _config = config


def load_config(config_file: Optional[str] = None) -> ScraperConfig:
    """Load configuration from file or environment."""
    if config_file and Path(config_file).exists():
        config = ScraperConfig.from_file(config_file)
    else:
        config = ScraperConfig.from_env()
    
    set_config(config)
    return config