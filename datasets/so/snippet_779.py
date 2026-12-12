from l3.Runtime import _l_
if isinstance(command, unicode):
    _l_(1437)

    cmd = command.encode('utf8')
    _l_(1436)
args = shlex.split(cmd)
_l_(1438)

p = subprocess.Popen(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
_l_(1439)

