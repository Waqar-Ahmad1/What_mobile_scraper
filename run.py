
from scrapy.cmdline import execute
execute([
    "scrapy",
    "crawl",
    "MobileScraper",
    "-O",
    "output.json"
])
