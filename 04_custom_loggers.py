import logging

# create logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# # create handler
handler = logging.FileHandler("test.log")

# create formatter
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

# connect formatter to handler
handler.setFormatter(formatter)

# connect handler to logger
if not logger.handlers:
    logger.addHandler(handler)

# log message
logger.info("test custom logger")