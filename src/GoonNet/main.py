from GoonNet.paths import assets_dir
from GoonNet.core import GoonNet
from GoonNet.assets.exceptions import global_exception_handler

import sys

sys.excepthook = global_exception_handler # Update python's default exception handler with our own

def main():
    GoonNet()


if __name__ == '__main__':
    main()
