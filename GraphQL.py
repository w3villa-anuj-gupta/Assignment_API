from flask import Flask
from flask_graphql import GraphQLView
import graphene
import requests

app = Flask(__name__)
PORT = 4000


# GraphQL Types
class Ability(graphene.ObjectType):
    name = graphene.String()


class Pokemon(graphene.ObjectType):
    name = graphene.String()
    height = graphene.Int()
    abilities = graphene.List(Ability)


# GraphQL Query
class Query(graphene.ObjectType):
    get_pokemon = graphene.Field(
        Pokemon,
        name=graphene.String(required=True)
    )
    get_all_pokemons = graphene.List(
        graphene.String,
        limit=graphene.Int(default_value=10)
    )
    
    def resolve_get_pokemon(self, info, name):
        if not name or len(name) > 50:
            raise Exception("Invalid Pokémon name")

        try:
            response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{name.lower()}",timeout=10)
            response.raise_for_status()
            data = response.json()
            
            return Pokemon(
                name=data["name"],
                height=data["height"],
                abilities=[Ability(name=a["ability"]["name"]) for a in data["abilities"]]
            )
        except requests.exceptions.Timeout:
            raise Exception("Request Timeout : Pokemon took too long to respond")
        except requests.exceptions.HTTPError as error:
            if error.response.status_code == 404:
                raise Exception(f"Pokémon {name} Not Found")
            else:
                raise Exception(f"Pokemon API Error : {error.response.status_code}")
        except TypeError as error:
            raise Exception(f"Unexpected response format from Pokemon API")
        except Exception as e:
            raise Exception(str(e))
    
    def resolve_get_all_pokemons(self, info, limit):
        if limit < 1 or limit > 1000:
            raise Exception("Invalid limit: Must be between 1 and 1000")
        try:
            response = requests.get(f"https://pokeapi.co/api/v2/pokemon?limit={limit}",timeout=10)
            response.raise_for_status()
            data = response.json()
            
            # Return only Pokémon names
            return [p["name"] for p in data["results"]]
        
        except requests.exceptions.Timeout:
            raise Exception("Request Timeout : Pokemon took too long to respond")
        except requests.exceptions.HTTPError as error:
            raise Exception(f"Pokemon API Error : {error.response.status_code}")
        except KeyError:
            raise Exception("Unexpected response format from Pokemon API")
        except Exception:
            raise Exception("Unable to fetch Pokémon list")


# Create GraphQL schema
schema = graphene.Schema(query=Query)

# GraphQL endpoint
app.add_url_rule(
    "/graphql",
    view_func=GraphQLView.as_view(
        "graphql",
        schema=schema,
        graphiql=True  # Enable GraphiQL interface
    )
)


if __name__ == "__main__":
    print(f"GraphQL Server running at http://localhost:{PORT}/graphql")
    app.run(host="0.0.0.0", port=PORT, debug=True)