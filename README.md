# This is a Todo app which is built in python with the help of FASTAPI.

# 1st main.py file contain all the functions like add for creating task, update for updating task, delete for deleting task, and read for accessing task, and also created route for trash for accessing deleted task(not permanently), also restore task for restoring deleted task(not permanently deleted task), a route for deleting task permanently and also a function which help to auto delete(permanently) to temparory deleted task.

# This app build for practicing CRUD operation with the help of RESTAPI

# CRUD operation :-

-- Create :- for creating we used Post method of RESTAPI
-- Read/Retrive :- for reading or fetching data we used Get method of RESTAPI
-- Update :- for updating we used Put method of RESTAPI
-- Delete :- for deleting we used Delete method of RESTAPI

# 2nd we have model.py file in which we discribe a structure to store data, we used pydantic for validation purpose

# 3rd we have db_model.py file in which we have discribe the table schema for our database

# 4th we have db.py file in which we perform the database connection
