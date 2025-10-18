# Pokémon API Project

This project provides two implementations for fetching Pokémon data from the [PokéAPI](https://pokeapi.co/):
1. **REST API** - Traditional RESTful endpoints using Flask
2. **GraphQL API** - GraphQL interface with interactive GraphiQL playground

---
## ✨ Features

- Fetch a list of Pokémon with customizable limits
- Get detailed information about specific Pokémon by name
- Comprehensive error handling with meaningful status codes
- Input validation and sanitization
- Timeout protection for external API calls
- Interactive GraphiQL interface for GraphQL exploration

---

## 🔧 Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

---

## 📦 Installation

1. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv my_venv
   source my_venv/bin/activate  # On Linux/Mac
   # OR
   my_venv\Scripts\activate  # On Windows
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 Usage

### REST API

**Start the REST API server:**
```bash
python REST_API.py
```

The server will run at `http://localhost:3000`

### GraphQL API

**Start the GraphQL server:**
```bash
python GraphQL.py
```

The server will run at `http://localhost:4000/graphql`

You can access the interactive GraphiQL interface by opening `http://localhost:4000/graphql` in your browser.

---

## 📖 API Documentation

### REST Endpoints

#### 1. Get All Pokémon

**Endpoint:** `GET /pokemons`

**Query Parameters:**
- `limit` (optional): Number of Pokémon to fetch (default: 10, range: 1-1000)

![alt text](image.png)

**Example Request:**
```bash
curl "http://localhost:3000/pokemons?limit=5"
```

**Success Response (200):**
```json
{
  "statusCode": 200,
  "count": 5,
  "pokemons": [
    "bulbasaur",
    "ivysaur",
    "venusaur",
    "charmander",
    "charmeleon"
  ]
}
```

![alt text](<Screenshot from 2025-10-18 17-38-58.png>)

**Error Response (400):**
```json
{
  "statusCode": 400,
  "message": "Invalid limit: Must be between 1 and 1000"
}
```

---

#### 2. Get Pokémon by Name

**Endpoint:** `GET /pokemon/<name>`

**Path Parameters:**
- `name` (required): Name of the Pokémon (max 50 characters)

**Example Request:**
```bash
curl "http://localhost:3000/pokemon/pikachu"
```

**Success Response (200):**
```json
{
  "statusCode": 200,
  "pokemon": {
    "name": "pikachu",
    "height": 4,
    "abilities": [
      {
        "ability": {
          "name": "static",
          "url": "https://pokeapi.co/api/v2/ability/9/"
        },
        "is_hidden": false,
        "slot": 1
      }
    ]
  }
}
```

**Error Response (404):**
```json
{
  "statusCode": 404,
  "message": "Pokemon Not Found"
}
```

---

### GraphQL Queries

Access the GraphiQL interface at `http://localhost:4000/graphql` to explore and test queries interactively.

#### 1. Get All Pokémon Names

**Query:**
```graphql
query {
  getAllPokemons(limit: 5)
}
```
**Response:**
```json
{
  "data": {
    "getAllPokemons": [
      "bulbasaur",
      "ivysaur",
      "venusaur",
      "charmander",
      "charmeleon"
    ]
  }
}
```
![alt text](image-1.png)

---

#### 2. Get Pokémon Details

**Query:**
```graphql
query {
  getPokemon(name: "pikachu") {
    name
    height
    abilities {
      name
    }
  }
}
```

**Response:**
```json
{
  "data": {
    "getPokemon": {
      "name": "pikachu",
      "height": 4,
      "abilities": [
        {
          "name": "static"
        },
        {
          "name": "lightning-rod"
        }
      ]
    }
  }
}
```
![alt text](image-2.png)

**Error Response:**
```json
{
  "errors": [
    {
      "message": "Pokémon pikachus Not Found",
      "locations": [{"line": 2, "column": 3}],
      "path": ["getPokemon"]
    }
  ],
  "data": {
    "getPokemon": null
  }
}
```


