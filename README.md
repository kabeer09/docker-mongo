# Flask MongoDB CRUD API with Docker


##  Project Structure

```
project/
│
├── Dockerfile
├── docker-compose.yml
├── app.py
├── requirements.txt
└── README.md
```

---

##  Tech Stack

* Python (Flask)
* MongoDB
* Docker & Docker Compose
* mongo-express (Web UI for MongoDB)

---

##  Services

### 1. MongoDB

* Runs on port **27017**
* Stores application data

### 2. Mongo Express

* Runs on port **8081**
* Web-based MongoDB admin interface

### 3. Flask App

* Runs on port **5000**
* Provides REST API

---

##  Setup & Run

### 1. Clone the repository

```
git clone <your-repo-url>
cd project
```

---

### 2. Start all services

```
docker compose up --build -d
```

---

### 3. Verify running containers

```
docker ps
```

---

##  Access Applications

* Flask API → http://localhost:5000
* Mongo Express → http://localhost:8081

---

##  MongoDB Connection

Inside Docker network:

```
mongodb://admin:12345@mongo:27017/
```

---

##  API Endpoints

###  Create User

```
POST /users
```

Body:

```json
{
  "name": "Kabeer",
  "age": 22
}
```

---

### ➤ Get All Users

```
GET /users
```

---

### ➤ Get Single User

```
GET /users/<id>
```

---

###  Update User

```
PUT /users/<id>
```

---

### Delete User

```
DELETE /users/<id>
```

---

##  Testing the API

You can test using:

* Postman
* curl
* Browser (GET requests only)

Example:

```
curl http://localhost:5000/users
```

---

##  Mongo Express Usage

1. Open http://localhost:8081
2. Navigate to:

   * Database: `mydatabase`
   * Collection: `users`
3. View and manage data

---

##  Common Issues

* Ensure Docker is running
* Ports 5000, 8081, 27017 are free
* Use `mongo` as hostname inside Docker
* Use `localhost` outside Docker

---

##  Requirements

```
flask
pymongo
```

---


