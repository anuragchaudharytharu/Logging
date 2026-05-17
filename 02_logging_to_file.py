import logging

# NOTE: Do this only 1 time and typically at the beginning of the program
logging.basicConfig(
    level=logging.INFO,
    filename="log01.log",
    filemode="w",
    format="%(asctime)s - %(levelname)s - %(message)s"
)

x = 2

logging.debug("debug")
logging.info("INFO")

logging.warning(f"The value of x is: {x}")

logging.error("ERROR")
logging.critical("critical")