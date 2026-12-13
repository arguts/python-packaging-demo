
from json import load

from packaging_demo.paths import assets_dir

with open(f'{assets_dir}/version.json') as f:
    APP_VERSION = '0.1.0' # You should replace this with a function to get the version from the json file or something, et has one if you want.
