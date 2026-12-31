import logging

logging.basicConfig(filename='app.log',level=logging.DEBUG,filemode='w',
                    format="%(asctime)s:%(lineno)s:%(process)s:%(message)s:%(levelname)s:%(name)s",
                    datefmt='%d-%b-%y %M:%H:%S')

logging.debug("Debug message") # 10
logging.info("Info message") # 20
logging.warning("Warning message") # 30
logging.error("Error message") # 40
logging.critical("Critical message") # 50
