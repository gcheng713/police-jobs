from setuptools import setup, find_packages
from pathlib import Path

# Read the contents of README file
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

# Read requirements
requirements = (this_directory / "requirements.txt").read_text().splitlines()

setup(
    name="linkedin_scraper",
    version="2.0.0",
    author="Joey Sham",
    author_email="sham.joey@gmail.com",
    description="A modern, well-structured Python library for scraping LinkedIn profiles, companies, and jobs",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/joeyism/linkedin_scraper",
    project_urls={
        "Bug Tracker": "https://github.com/joeyism/linkedin_scraper/issues",
        "Documentation": "https://github.com/joeyism/linkedin_scraper#readme",
        "Source Code": "https://github.com/joeyism/linkedin_scraper",
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Internet :: WWW/HTTP :: Browsers",
    ],
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=24.0.0",
            "isort>=5.13.0",
            "flake8>=7.0.0",
            "mypy>=1.8.0",
            "pre-commit>=3.5.0",
            "types-requests",
            "types-selenium",
        ],
    },
    entry_points={
        "console_scripts": [
            "linkedin-scraper=linkedin_scraper.cli:main",
        ],
    },
    zip_safe=False,
)

