import re
import scrapy
from What_mobile_scraper.settings import SEED_URL
from What_mobile_scraper.items import WhatMobileScraperItem
from bs4 import BeautifulSoup as bs

class MobileScraperSpider(scrapy.Spider):
    name = 'MobileScraper'
    allowed_domains = ['whatmobile.com.pk']

    def start_requests(self):
        yield scrapy.Request(
            SEED_URL,
            callback=self.parse,
            meta={
                'seed_url': SEED_URL
            }
        )

    def parse(self, response):
        listing_urls = response.css('section > h2.hdng a::attr(href)').getall()

        for listing_url in listing_urls:
            yield response.follow(
                listing_url,
                callback=self.parse_listing,
                meta={
                    'seed_url': response.meta['seed_url']
                }
            )

    def parse_listing(self, response):
        detailed_urls = response.css('td.BiggerText > a::attr(href)').getall()

        for detailed_url in detailed_urls:
            yield response.follow(
                detailed_url,
                callback=self.parse_detail,
                meta={
                    'seed_url': response.meta['seed_url']
                }
            )

    
    def parse_detail(self, response):
        mobile_name = response.css(
            'div > h1.hdng3::text, span > h1.hdng3::text'
        ).get()

        rating = response.css(
            'div > div.rateit::attr(data-rateit-value)'
        ).get()

        # Extract prices from both HTML structures
        price_text = response.css(
            'td.hdng3 > span.hdng::text, '
            'div.hdng3 > span.hdng::text, '
            'div.hdng::text'
        ).getall()

        price_text = ' '.join(price_text)

        # Extract Pakistani and US prices
        price_pkr = re.search(
            r'Rs\.\s*[\d,]+',
            price_text
        )

        price_usd = re.search(
            r'USD\s*\$\s*[\d,]+',
            price_text
        )

        # Handle missing prices safely
        price_pkr = price_pkr.group().strip() if price_pkr else ""
        price_usd = price_usd.group().strip() if price_usd else ""

        fulltext = self.extract_fulltext(response)

        yield {
            'mobile_name': mobile_name,
            'ratings': rating,
            'price_pkr': price_pkr,
            'price_usd': price_usd,
            'url': response.url,
            'fulltext': fulltext,
            'seed_url': response.meta['seed_url']
        }

    
    
    @staticmethod
    def extract_fulltext(response):
        soup = bs(response.text, 'html.parser')
        table = soup.select_one('table.specs')
        if table:
            section = table.find_parent('div', class_='Heading1')
        else:
            section = soup.select_one('div.Heading1:has(> table)')
        return str(section) if section else ""
