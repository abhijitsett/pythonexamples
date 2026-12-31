import logging

logging.basicConfig(level=logging.DEBUG)

try:
    age=int(input("Enter age"))
except Exception as obj:
    #logging.error("Exception details ",exc_info=True)
    logging.exception("Exception details ",exc_info=True)