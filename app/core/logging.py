from pathlib import Path

import logging
import logging.config
from logging.handlers import RotatingFileHandler

from app.core.config import settings

LOG_DIR = Path("logs")
LOG_DIR.mkdir(parents=True,exist_ok=True)

LOG_FILE = LOG_DIR / "youlogix.log"

def setup_logging():
    logging_config = {
        "version" : 1 ,
        "disable_existing_loggers" : False ,

        "formatters" : {
            "standard" : {
                "format" : (
                    "%(asctime)s |"
                    "%(levelname)s |"
                    "%(name)s |"
                    "%(message)s |"
                ),
                "datefmt" : "%Y-%m-%d %H:%M:%S",
            }
        },

        "handlers" : {
            "console" : {
                "class" : "logging.StreamHandler",
                "level" : settings.LOG_LEVEL,
                "formatter" : "standard",
                "stream" : "ext://sys.stdout",
            },

            "file" : {
                "class" : "logging.handlers.RotatingFileHandler",
                "level" : settings.LOG_LEVEL,
                "formatter" : "standard",
                "filename" : str(LOG_FILE),
                "maxBytes" : 5 * 1024 * 1024,
                "backupCount" : 5,
                "encoding" : "utf-8"
            }
        },

        "root" : {
            "level" : settings.LOG_LEVEL,
            "handlers" : ["console","file"]
        }
    }

    logging.config.dictConfig(logging_config)

def get_logger(name:str) -> logging.Logger :
    return logging.getLogger(name)