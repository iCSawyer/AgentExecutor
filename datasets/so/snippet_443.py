from l3.Runtime import _l_
try:
    import logging
    _l_(2015)

except ImportError:
    pass

logging.basicConfig(filename="logfile.txt")
_l_(2016)
stderrLogger=logging.StreamHandler()
_l_(2017)
stderrLogger.setFormatter(logging.Formatter(logging.BASIC_FORMAT))
_l_(2018)
logging.getLogger().addHandler(stderrLogger)
_l_(2019)

