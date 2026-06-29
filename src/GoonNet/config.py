
from json import load

from GoonNet.paths import assets_dir

with open(f'{assets_dir}/version.json') as f:
    GoonNet_version = '0.1.0' # You should replace this with a function to get the version from the json file or something, et has one if you want.
