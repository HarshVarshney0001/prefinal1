"""Stage package. run() is imported lazily to avoid runpy warnings."""


def run(*args, **kwargs):
    from .main import run as _run
    return _run(*args, **kwargs)
