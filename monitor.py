import logging, time, functools

logging.basicConfig(filename="monitoring.log", level=logging.INFO, format="%(asctime)s | %(message)s")

def monitor(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        logging.info(f"[START] {func.__qualname__} args={args} kwargs={kwargs}")
        try:
            result = func(*args, **kwargs)
            status = "SUCCESS"
            return result
        except Exception as e:
            status = f"ERROR: {e}"
            raise
        finally:
            end = time.time()
            logging.info(f"[END] {func.__qualname__} status={status} duration={end-start:.4f}s")
    return wrapper


def monitor_class(cls):
    for name, attr in cls.__dict__.items():
        if callable(attr):
            setattr(cls, name, monitor(attr))
    return cls