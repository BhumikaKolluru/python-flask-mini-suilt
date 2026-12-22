from flask import Flask
app=Flask(__name__)
@app.route('/welcome')
def welcome():
    return "<center><Big> Qs_Flaskapp</big></center><hr>"
if __name__=='__main__':
    app.run(debug=True)    