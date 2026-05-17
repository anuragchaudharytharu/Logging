import logging

# NOTE: Do this only 1 time and typically at the beginning of the program
logging.basicConfig(
    level=logging.INFO,
    filename="log02.log",
    filemode="w",
    format="%(asctime)s - %(levelname)s - %(message)s"
)

x = 2

try:
    1/0
except ZeroDivisionError as e:
    logging.error("ZeroDivisionError\n", exc_info=True)
    logging.exception("ZeroDivisionError")

logging.critical("critical")