import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("scraper.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logging.info("Scraper started successfully")
logging.warning("Some data may be missing")
logging.error("Failed to fetch a webpage")
logging.critical("Pipeline execution failed")