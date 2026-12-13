from packaging_demo.paths import assets_dir
from packaging_demo.core import greet
from packaging_demo.assets.exceptions import global_exception_handler

import sys

sys.excepthook = global_exception_handler # Update python's default exception handler with our own

def main():
    greet()


if __name__ == '__main__':
    main()
