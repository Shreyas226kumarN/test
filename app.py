from flask import Flask
import os 
app=Flask('__name')
@app.route("/")
def home():
  version = os.getenv("APP_VERSION","v1.0")
  return f<h1>the container running at {version)</h1>
  if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000)
    
