"""Command-line interface for LinkedIn Scraper."""
import argparse
import json
import sys
from pathlib import Path
from typing import Optional

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from .config import load_config, get_config
from .logger import setup_logger, get_logger
from .exceptions import LinkedInScraperException
from .person import Person
from .company import Company
from .jobs import Job
from .job_search import JobSearch
from .actions import login


def setup_driver(config):
    """Set up Chrome WebDriver with configuration."""
    options = Options()
    
    if config.headless:
        options.add_argument("--headless")
    
    # Add common options for stability
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    
    # Add user-defined options
    for key, value in config.browser_options.items():
        if value is True:
            options.add_argument(f"--{key}")
        else:
            options.add_argument(f"--{key}={value}")
    
    service = Service(config.chromedriver_path) if config.chromedriver_path else None
    
    if service:
        driver = webdriver.Chrome(service=service, options=options)
    else:
        driver = webdriver.Chrome(options=options)
    
    return driver


def scrape_person(url: str, driver=None, authenticate: bool = True):
    """Scrape a LinkedIn person profile."""
    logger = get_logger()
    config = get_config()
    
    close_driver = driver is None
    
    try:
        if driver is None:
            logger.info("Setting up WebDriver...")
            driver = setup_driver(config)
        
        if authenticate:
            logger.info("Authenticating with LinkedIn...")
            if config.use_cookies and config.cookies_file:
                # TODO: Implement cookie authentication
                pass
            else:
                login(driver, config.linkedin_email, config.linkedin_password)
        
        logger.info(f"Scraping person profile: {url}")
        person = Person(url, driver=driver, close_on_complete=False)
        person.scrape()
        
        return person
        
    finally:
        if close_driver and driver:
            driver.quit()


def scrape_company(url: str, driver=None, authenticate: bool = True):
    """Scrape a LinkedIn company profile."""
    logger = get_logger()
    config = get_config()
    
    close_driver = driver is None
    
    try:
        if driver is None:
            logger.info("Setting up WebDriver...")
            driver = setup_driver(config)
        
        if authenticate:
            logger.info("Authenticating with LinkedIn...")
            if config.use_cookies and config.cookies_file:
                # TODO: Implement cookie authentication
                pass
            else:
                login(driver, config.linkedin_email, config.linkedin_password)
        
        logger.info(f"Scraping company profile: {url}")
        company = Company(url, driver=driver, close_on_complete=False)
        company.scrape()
        
        return company
        
    finally:
        if close_driver and driver:
            driver.quit()


def scrape_job(url: str, driver=None, authenticate: bool = True):
    """Scrape a LinkedIn job posting."""
    logger = get_logger()
    config = get_config()
    
    close_driver = driver is None
    
    try:
        if driver is None:
            logger.info("Setting up WebDriver...")
            driver = setup_driver(config)
        
        if authenticate:
            logger.info("Authenticating with LinkedIn...")
            if config.use_cookies and config.cookies_file:
                # TODO: Implement cookie authentication
                pass
            else:
                login(driver, config.linkedin_email, config.linkedin_password)
        
        logger.info(f"Scraping job posting: {url}")
        job = Job(url, driver=driver, close_on_complete=False)
        job.scrape()
        
        return job
        
    finally:
        if close_driver and driver:
            driver.quit()


def search_jobs(query: str, location: Optional[str] = None, driver=None, authenticate: bool = True):
    """Search for jobs on LinkedIn."""
    logger = get_logger()
    config = get_config()
    
    close_driver = driver is None
    
    try:
        if driver is None:
            logger.info("Setting up WebDriver...")
            driver = setup_driver(config)
        
        if authenticate:
            logger.info("Authenticating with LinkedIn...")
            if config.use_cookies and config.cookies_file:
                # TODO: Implement cookie authentication
                pass
            else:
                login(driver, config.linkedin_email, config.linkedin_password)
        
        logger.info(f"Searching jobs: query={query}, location={location}")
        job_search = JobSearch(driver=driver, close_on_complete=False)
        jobs = job_search.search(query, location=location)
        
        return jobs
        
    finally:
        if close_driver and driver:
            driver.quit()


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="LinkedIn Scraper - Extract data from LinkedIn profiles, companies, and jobs",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    # Global options
    parser.add_argument(
        "--config",
        help="Path to configuration file (JSON format)"
    )
    parser.add_argument(
        "--log-level",
        choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
        default="INFO",
        help="Logging level"
    )
    parser.add_argument(
        "--log-file",
        help="Path to log file"
    )
    parser.add_argument(
        "--headless",
        action="store_true",
        help="Run browser in headless mode"
    )
    parser.add_argument(
        "--output",
        "-o",
        help="Output file (JSON format)"
    )
    
    # Subcommands
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Person scraping
    person_parser = subparsers.add_parser("person", help="Scrape a person's profile")
    person_parser.add_argument("url", help="LinkedIn profile URL")
    person_parser.add_argument("--no-auth", action="store_true", help="Skip authentication")
    
    # Company scraping
    company_parser = subparsers.add_parser("company", help="Scrape a company profile")
    company_parser.add_argument("url", help="LinkedIn company URL")
    company_parser.add_argument("--no-auth", action="store_true", help="Skip authentication")
    
    # Job scraping
    job_parser = subparsers.add_parser("job", help="Scrape a job posting")
    job_parser.add_argument("url", help="LinkedIn job URL")
    job_parser.add_argument("--no-auth", action="store_true", help="Skip authentication")
    
    # Job search
    search_parser = subparsers.add_parser("search", help="Search for jobs")
    search_parser.add_argument("query", help="Search query")
    search_parser.add_argument("--location", help="Job location")
    search_parser.add_argument("--limit", type=int, default=10, help="Maximum number of results")
    search_parser.add_argument("--no-auth", action="store_true", help="Skip authentication")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    # Load configuration
    config = load_config(args.config)
    
    # Override config with CLI arguments
    if args.log_level:
        config.log_level = args.log_level
    if args.log_file:
        config.log_file = args.log_file
    if args.headless:
        config.headless = True
    
    # Setup logging
    logger = setup_logger(
        level=config.log_level,
        log_file=config.log_file
    )
    
    try:
        result = None
        authenticate = not getattr(args, 'no_auth', False)
        
        if args.command == "person":
            result = scrape_person(args.url, authenticate=authenticate)
        elif args.command == "company":
            result = scrape_company(args.url, authenticate=authenticate)
        elif args.command == "job":
            result = scrape_job(args.url, authenticate=authenticate)
        elif args.command == "search":
            results = search_jobs(
                args.query,
                location=args.location,
                authenticate=authenticate
            )
            result = {"jobs": results[:args.limit]}
        
        # Output results
        if result:
            if args.output:
                output_path = Path(args.output)
                output_path.parent.mkdir(parents=True, exist_ok=True)
                
                # Convert to dict if possible
                if hasattr(result, 'to_dict'):
                    result_dict = result.to_dict()
                elif hasattr(result, '__dict__'):
                    result_dict = result.__dict__
                else:
                    result_dict = result
                
                with open(output_path, 'w') as f:
                    json.dump(result_dict, f, indent=2, default=str)
                logger.info(f"Results saved to {output_path}")
            else:
                # Print to console
                if hasattr(result, 'to_dict'):
                    print(json.dumps(result.to_dict(), indent=2, default=str))
                elif hasattr(result, '__dict__'):
                    print(json.dumps(result.__dict__, indent=2, default=str))
                else:
                    print(json.dumps(result, indent=2, default=str))
        
    except LinkedInScraperException as e:
        logger.error(f"Scraping error: {e}")
        sys.exit(1)
    except Exception as e:
        logger.exception(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()