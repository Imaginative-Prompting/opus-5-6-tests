import os,sys
for v in os.environ.get('VIEWS','calm smile front').split():
    os.environ['VIEW']=v; exec(open('tests/look_head.py').read())
