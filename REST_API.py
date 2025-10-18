from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

PORT = 3000

# Fetch all Pokémon
@app.route("/pokemons", methods=["GET"])
def get_pokemons():
    limit = request.args.get("limit", default=10, type=int)

    if limit < 1 or limit > 1000:
        return jsonify({
            "statusCode": 400,
            "message": "Invalid limit: Must be between 1 and 1000"
        }), 400

    api_url = f"https://pokeapi.co/api/v2/pokemon?limit={limit}"
    
    try:
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()
        
        raw_json = [result['name'] for result in response.json()['results']]
        
        return jsonify({
            "statusCode": response.status_code,
            "count": len(raw_json),
            "pokemons": raw_json
        }), 200
    
    except requests.exceptions.Timeout:
        return jsonify({
            "statusCode": 408,
            "message": "Request Timeout"
        }), 408
        
    except requests.exceptions.HTTPError as error:
        return jsonify({
            "statusCode": error.response.status_code,
            "message": "Unable to fetch Pokémon list"
        }), error.response.status_code
    
    except KeyError:
        return jsonify({
            "statusCode": 500,
            "message": "Unexpected response format from Pokemon API"
        }), 500
        
    except Exception as error:
        return jsonify({
            "statusCode": 500,
            "message": "Server Error"
        }), 500


# Endpoint to fetch Pokémon by name
@app.route("/pokemon/<string:name>", methods=["GET"])
def get_pokemon(name):
    # Validate and sanitize input
    if not name or len(name) > 50:
        return jsonify({
            "statusCode": 400,
            "message": "Invalid Pokémon name"
        }), 400
    
    api_url = f"https://pokeapi.co/api/v2/pokemon/{name.lower()}"
    
    try:
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        raw_json = {
            "name": data["name"],
            "height": data["height"],
            "abilities": data["abilities"]
        }
        
        return jsonify({
            "statusCode": response.status_code,
            "pokemon": raw_json
        }), 200
    
    except requests.exceptions.Timeout:
        return jsonify({
            "statusCode": 504,
            "message": "Request Timeout"
        }), 504
        
    except requests.exceptions.HTTPError as error:
        status_code = error.response.status_code
        if status_code == 404:
            return jsonify({
                "statusCode": status_code,
                "message": "Pokemon Not Found"
            }), status_code
        else:
            return jsonify({
                "statusCode": status_code,
                "message": "Endpoint or Pokémon Not Found"
            }), status_code
    
    except KeyError:
        return jsonify({
            "statusCode": 500,
            "message": "UnExpected Response format from Pokemon API"
        }), 500
        
    except Exception as error:
        return jsonify({
            "statusCode": 500,
            "message": "Server Error"
        }), 500


if __name__ == "__main__":
    print(f"Server running at http://localhost:{PORT}")
    app.run(host="0.0.0.0", port=PORT, debug=True)