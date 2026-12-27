set -e
python3 merge2.py | tail -1; python3 lm_patch.py; python3 p1.py; python3 p2.py; python3 p3.py; python3 p4.py; python3 p5.py; python3 p6.py; python3 p7.py; python3 p8.py; python3 p9.py; python3 p10.py; python3 p11.py; bash chk.sh
