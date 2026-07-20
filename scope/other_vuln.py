from flask import request
x = eval(request.args.get("cmd"))   # code injection
