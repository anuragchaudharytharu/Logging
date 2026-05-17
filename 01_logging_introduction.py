import logging

'''
    Logging
    
    Logging has five level. It goes from least important to most important.
    
    degbug() is the 1st least important
    info() is the 2nd least important
    warning() is the 3rd least important
    error() is the 4th least important
    critical() is the most important
    
    By Default, when we used logging module, we only get output that is at warning() level and above if no important value or info is given
    

'''

logging.debug("debug")
logging.info("INFO")
logging.warning("warning")
logging.error("ERROR")
logging.critical("critical")