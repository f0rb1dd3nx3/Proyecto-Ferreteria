import requests
import signal
import sys


def def_handler(sig,frame):
    print('Exit....')
    sys.exit(1)

signal.signal(signal.SIGINT,def_handler)
