from l3.Runtime import _l_
try:
    from subprocess import PIPE, run
    _l_(367)

except ImportError:
    pass

def out(command):
    _l_(370)

    result = run(command, stdout=PIPE, stderr=PIPE, universal_newlines=True, shell=True)
    _l_(368)
    aux = result.stdout
    _l_(369)
    return aux

my_output = out("echo hello world")
_l_(371)
# Or
my_output = out(["echo", "hello world"])
_l_(372)

