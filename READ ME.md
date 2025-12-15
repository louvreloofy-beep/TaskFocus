\# TaskFocus: productivity and task management API



A backend REST API built with Python and FastAPI that let users create, update  and track tasks. It includes API key based authentication, pydantic data validation and an SQLite database for persistent storage.



----------------------------------------------------------------------



\## Features



* Create new tasks
* View all tasks
* Mark tasks as completed
* Delete tasks
* API key authentication for secure access
* Data validation using pydantic
* Persistent storage with SQLite



----------------------------------------------------------------------



\## Installation



1. clone the repository:



```bash

git clone <your-repo-url>

cd TaskFocus

```



2\. create a virtual environment (optional but recommended):



```bash

python -m venv venv

source venv/bin/activate  #Linux/Mac

venv\\Scripts\\activate  #Windows

```



3\. install dependencies:



```bash

pip install -r requirements.txt

```



-----------------------------------------------------------------------



\## Running the API



1. start the FastAPI server:



```bash

uvicorn main:app --reload

```



2\. open the docs at:



http://127.0.0.1:8000/docs



-----------------------------------------------------------------------



\## Authentication



\### All endpoints require an API key. Use the header:



X-API-Key: taskfocus-secret-key



-----------------------------------------------------------------------



\## Endpoints



Method:			Endpoint

GET			/

POST			/tasks

GET			/tasks

PUT			/tasks/{task\_id}/complete

DELETE			/tasks/{task\_id}



-----------------------------------------------------------------------



\## Challenges and what I enjoyed



\### Challenges:

* Implementing API key authentication for secure access
* Connecting SQLite and handling persistent storage
* Optimizing the code to be clean and readable



\### What I enjoyed

* Seeing my code work end to end and returning correct data
* Learning to use pydantic for data validation and API key authentication
