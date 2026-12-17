from flask import Flask, request, Response
import math

app = Flask(__name__)

@app.route('/shruti_sharma6386_gmail_com')
def lcm():

    x = request.args.get('x')
    y = request.args.get('y')

    if x and y and x.isdigit() and y.isdigit() and int(x) > 0 and int(y) > 0:
        ans = (int(x) * int(y)) // math.gcd(int(x), int(y))
    else:
        ans = "NaN"

    return Response(str(ans), mimetype="text/plain")


if __name__ == '__main__':
    app.run()
