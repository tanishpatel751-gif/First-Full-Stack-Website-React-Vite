from flask import Flask 
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS 

app= Flask(__name__)
CORS(app) 
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]= False 

db= SQLAlchemy(app) 
# Source - https://stackoverflow.com/a/61945055
# Posted by Mahsa Hassankashi, modified by community. See post 'Timeline' for change history
# Retrieved 2025-12-26, License - CC BY-SA 4.0

