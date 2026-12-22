from flask import Flask,url_for
app=Flask(__name__)
@app.route('/welcome')
def welcome():
    return "<center><Big> Qs_Flaskapp</big></center><hr>"
@app.route('/bcode')
def bcode():
    return redirect(url_for('/Bcode.py'))
@app.route('/shorturl')
def shorturl():
    return redirect(url_for('/shorturl.py'))
if __name__=='__main__':
    app.run(debug=True)    
