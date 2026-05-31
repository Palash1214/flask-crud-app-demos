# Flask CRUD Docker Practice App

Build Image:
docker build -t flask-crud-app .

Run Container:
docker run -d -p 5000:5000 --name flask-crud flask-crud-app

Test APIs:

GET all:
curl http://localhost:5000/items

GET one:
curl http://localhost:5000/items/1

POST:
curl -X POST http://localhost:5000/items -H "Content-Type: application/json" -d "{\"name\":\"Keyboard\"}"

PUT:
curl -X PUT http://localhost:5000/items/1 -H "Content-Type: application/json" -d "{\"name\":\"Gaming Laptop\"}"

DELETE:
curl -X DELETE http://localhost:5000/items/1
