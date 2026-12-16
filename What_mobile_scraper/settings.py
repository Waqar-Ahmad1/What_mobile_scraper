BOT_NAME = "What_mobile_scraper"

SPIDER_MODULES = ["What_mobile_scraper.spiders"]
NEWSPIDER_MODULE = "What_mobile_scraper.spiders"

ROBOTSTXT_OBEY = False
SEED_URL = "https://www.whatmobile.com.pk/"

TWISTED_REACTOR = "twisted.internet.asyncioreactor.AsyncioSelectorReactor"
FEED_EXPORT_ENCODING = "utf-8"
