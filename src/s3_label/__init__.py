"""Stage package. run() / run_check() are imported lazily to avoid runpy warnings."""


def run(*args, **kwargs):
    from .main import run as _run
    return _run(*args, **kwargs)


def run_check(*args, **kwargs):
    from .check import run as _run
    return _run(*args, **kwargs)
