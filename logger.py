import logging

# Configure logging
logging.basicConfig(
    filename="data/logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ✅ Function must exist
def log_info(message):
    logging.info(message)

def log_error(message):
    logging.error(message)