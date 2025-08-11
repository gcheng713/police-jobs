# How to Run LinkedIn Scraper

## 1. Installation

```bash
# Install ChromeDriver (required)
# On Mac:
brew install chromedriver

# Set ChromeDriver path
export CHROMEDRIVER=/opt/homebrew/bin/chromedriver

# Install the package
pip install -e .

# Or install dependencies directly
pip install -r requirements.txt
```

## 2. Set LinkedIn Credentials

```bash
export LINKEDIN_EMAIL="your-email@example.com"
export LINKEDIN_PASSWORD="your-password"
```

## 3. Quick Start Examples

### Scrape a Person Profile

```python
from linkedin_scraper import Person
from selenium import webdriver
from linkedin_scraper.actions import login
import os

# Setup driver
driver = webdriver.Chrome()

# Login to LinkedIn
email = os.environ.get("LINKEDIN_EMAIL")
password = os.environ.get("LINKEDIN_PASSWORD")
login(driver, email, password)

# Scrape person profile
person = Person(
    "https://www.linkedin.com/in/example-profile",
    driver=driver,
    close_on_complete=False
)
person.scrape()

# Print results
print(f"Name: {person.name}")
print(f"About: {person.about}")
print(f"Company: {person.company}")
print(f"Job Title: {person.job_title}")

driver.quit()
```

### Scrape a Company

```python
from linkedin_scraper import Company
from selenium import webdriver
from linkedin_scraper.actions import login
import os

driver = webdriver.Chrome()
login(driver, os.environ.get("LINKEDIN_EMAIL"), os.environ.get("LINKEDIN_PASSWORD"))

company = Company(
    "https://www.linkedin.com/company/example",
    driver=driver,
    close_on_complete=False
)
company.scrape()

print(f"Company: {company.name}")
print(f"Industry: {company.industry}")
print(f"Website: {company.website}")

driver.quit()
```

### Search for Jobs

```python
from linkedin_scraper import JobSearch
from selenium import webdriver
from linkedin_scraper.actions import login
import os

driver = webdriver.Chrome()
login(driver, os.environ.get("LINKEDIN_EMAIL"), os.environ.get("LINKEDIN_PASSWORD"))

job_search = JobSearch(
    driver=driver,
    close_on_complete=False,
    scrape=False
)

# Search for jobs
jobs = job_search.search("software engineer")

for job in jobs:
    print(f"Title: {job.job_title}")
    print(f"Company: {job.company}")
    print(f"Location: {job.location}")
    print("---")

driver.quit()
```

## 4. Using CLI (if installed)

```bash
# Scrape a person
linkedin-scraper person "https://www.linkedin.com/in/example" -o person.json

# Scrape a company
linkedin-scraper company "https://www.linkedin.com/company/example" -o company.json

# Search for jobs
linkedin-scraper search "software engineer" --location "San Francisco" -o jobs.json
```

## 5. Run Example Scripts

```bash
# Run the basic usage example
python examples/basic_usage.py

# Or run individual functions
python -c "from examples.basic_usage import basic_person_scraping; basic_person_scraping()"
```

## Important Notes

1. **LinkedIn Account Must Be in English** - The scraper uses English CSS selectors
2. **Use `close_on_complete=False`** - Keep browser open for multiple scrapes
3. **Rate Limiting** - Don't scrape too frequently to avoid detection
4. **ChromeDriver Path** - Must be set correctly for Selenium to work