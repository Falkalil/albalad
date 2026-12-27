set -e
(cd ../b5; python3 lx.py); python3 prep.py; ./gi ${1:-96}; python3 pk.py
