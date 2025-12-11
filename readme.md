# FastAPI CRUD Example

This project demonstrates **GET, POST, PUT, DELETE** API operations using **Python FastAPI**.

HTTP Methods Explained (General Meaning)
GET

Used to retrieve information from the server.
It does not change anything on the server.
Example: “Give me the list of all items.”

POST

Used to send new data to the server to create a new entry.
Example: “Add this new item to the database.”

PUT

Used to update or replace an existing resource on the server.
Example: “Update the item with ID 3 using this new data.”

DELETE

Used to remove data from the server.
Example: “Delete the item with ID 2 from the database.”

## 📁 Project Structure

```
📦 fastapi-crud-demo
 ┣ 📄 main.py
 ┗ 📄 README.md
```

---

## 🚀 How to Run the App

### 1. Install dependencies

```bash
pip install fastapi uvicorn
```

### 2. Start the FastAPI server

```bash
uvicorn main:app --reload
```

### 3. Access API docs

* Swagger UI: `http://127.0.0.1:8000/docs`
* ReDoc: `http://127.0.0.1:8000/redoc`

---

## 🧪 API Endpoints (CRUD)

### **1. GET — Fetch all items**

```
GET /items
```

Returns a list of stored items.

### **2. POST — Create a new item**

```
POST /items
```

Body example:

```json
{
  "id": 1,
  "name": "Laptop",
  "price": 750.0
}
```

### **3. PUT — Update an existing item**

```
PUT /items/{item_id}
```

Body example:

```json
{
  "name": "Updated Laptop",
  "price": 800.0
}
```

### **4. DELETE — Delete an item**

```
DELETE /items/{item_id}
```

---

#### 🧩 Python Code (`main.py`)
