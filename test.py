from pymongo import MongoClient

import certifi
Mongourl =   "mongodb+srv://bsri13208_db_user:mini-project-db@cluster0.dcidhg9.mongodb.net/"



client = MongoClient(

    Mongourl,

    tls=True, 
    tlsCAFile=certifi.where() 
)

print(client.admin.command("ping"))