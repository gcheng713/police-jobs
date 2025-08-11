"""Custom exceptions for LinkedIn Scraper."""


class LinkedInScraperException(Exception):
    """Base exception for LinkedIn Scraper."""
    pass


class AuthenticationError(LinkedInScraperException):
    """Raised when authentication fails."""
    pass


class LoginError(AuthenticationError):
    """Raised when login fails."""
    pass


class CookieError(AuthenticationError):
    """Raised when cookie authentication fails."""
    pass


class ScrapingError(LinkedInScraperException):
    """Base exception for scraping errors."""
    pass


class ProfileNotFoundError(ScrapingError):
    """Raised when a LinkedIn profile is not found."""
    pass


class CompanyNotFoundError(ScrapingError):
    """Raised when a LinkedIn company is not found."""
    pass


class JobNotFoundError(ScrapingError):
    """Raised when a LinkedIn job is not found."""
    pass


class ElementNotFoundError(ScrapingError):
    """Raised when a required element is not found on the page."""
    pass


class TimeoutError(ScrapingError):
    """Raised when a scraping operation times out."""
    pass


class RateLimitError(LinkedInScraperException):
    """Raised when LinkedIn rate limit is hit."""
    pass


class WebDriverError(LinkedInScraperException):
    """Raised when there's an issue with the WebDriver."""
    pass


class ConfigurationError(LinkedInScraperException):
    """Raised when there's a configuration issue."""
    pass


class ValidationError(LinkedInScraperException):
    """Raised when input validation fails."""
    pass