import logging

def log_costume_file_logger():
    logger = logging.getLogger("log_app")

    file_handler = logging.FileHandler("shapes.logs","a",encoding="utf-8")

    formatter = logging.Formatter("%(asctime)s|%(levelname)s|%(name)s|%s(message)")

    file_handler.setFormatter(formatter)

    return logger