import logging


def log_level(verbose: int) -> int:
    """The logging level for -v given `verbose` times: warnings by default."""
    return (logging.WARNING, logging.INFO, logging.DEBUG)[min(verbose, 2)]
