
# WhatMobile Pakistan - Mobile Phones Scraper

A Python-based web scraping project that extracts mobile phone information and detailed technical specifications from WhatMobile Pakistan.

## Features

- Extracts mobile phone names.
- Collects user ratings.
- Extracts prices in PKR and USD.
- Collects individual mobile phone URLs.
- Extracts complete HTML specifications.
- Supports multiple mobile phone categories.

## Technologies Used

- Python
- Scrapy
- BeautifulSoup
- Regular Expressions
- CSS Selectors

## Dataset Information

- Total Records: 1,341
- Source: WhatMobile Pakistan
- Columns: 7

## Extracted Fields

| Field | Description |
|---|---|
| mobile_name | Mobile phone name |
| ratings | Average user rating |
| price_pkr | Price in Pakistani Rupees |
| price_usd | Price in US Dollars |
| url | Mobile detail page URL |
| fulltext | Complete specifications HTML |
| seed_url | Starting URL |

## Installation

Clone the repository:

```bash
git clone https://github.com/Waqar-Ahmad1/WhatMobile-Scraper.git
```

Navigate into the project:

```bash
cd WhatMobile-Scraper
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Configure the SEED_URL variable in the project settings.

## Run the Spider

```bash
scrapy crawl MobileScraper
```

## Data Source

https://www.whatmobile.com.pk/

## Disclaimer

This project is intended for educational and research purposes. Please respect the source website's terms of service and scraping policies.
