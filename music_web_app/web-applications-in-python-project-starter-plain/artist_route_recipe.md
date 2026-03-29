
# {{ NAME }} Route Design Recipe

_Copy this design recipe template to test-drive a plain-text Flask route._

## 1. Design the Route Signature

_Include the HTTP method, the path, and any query or body parameters._

```
# Request:
GET /artists

# Expected response (200 OK)
Pixies, ABBA, Taylor Swift, Nina Simone



# Request:
POST /artists

# With body parameters:
name=Wild Nothing
genre=Indie

# Expected response (200 OK)
(No content)

# Then subsequent request:
GET /artists

# Expected response (200 OK)
Pixies, ABBA, Taylor Swift, Nina Simone, Wild nothing
```

## 2. Create Examples as Tests

_Go through each route and write down one or more example responses._

_Remember to try out different parameter values._

_Include the status code and the response body._

```python
# EXAMPLE

# GET /artists
#  Expected response (200 OK):
"""
Artist(1, Pixies, Indie)
Artist(2, ABBA, Pop)
Artist(3, Taylor Swift, Pop)
Artist(4, Nina Simone, Soul)
"""

# POST /artists
#  Expected response (200 OK):
"""
Please provide an artist and genre.
"""

# POST /artists?name=WildNothing&genre=Indie
#  Expected response (200 OK)
# GET /artists
#  Expected response (200 OK):
"""
Artist(1, Pixies, Indie)
Artist(2, ABBA, Pop)
Artist(3, Taylor Swift, Pop)
Artist(4, Nina Simone, Soul)
Artist(5, Wild Nothing, Indie)
"""
```

## 3. Test-drive the Route

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._

Here's an example for you to start with:

```python
"""
GET /artists
  Expected response (200 OK):
"""
def test_get_artists(web_client):
    response = web_client.get('/artists')
    assert response.status_code == 200
    assert response.data.decode('utf-8') == "" \ 
      "Artist(1, Pixies, Indie)\n" \
      "Artist(2, ABBA, Pop)\n" \
      "Artist(3, Taylor Swift, Pop)\n" \
      "Artist(4, Nina Simone, Soul)" 


"""
POST /artists
  Expected response (200 OK):
  Please provide an artist and genre.
"""
def test_get_artists(db_connection, web_client):
    db_connection.seed("seeds/record_store.sql")

    post_response = web_client.post('/artists')
    assert post_response.status_code == 200
    assert post_response.data.decode('utf-8') == ""


"""
POST /artists?name=WildNothing&genre=Indie
  Expected response (200 OK):
  Artist added
"""
def test_get_artists(db_connection, web_client):
    db_connection.seed("seeds/record_store.sql")

    post_response = web_client.post('/artists', data = {"id" = None, "name" = "Wild Nothing", "genre" = "Indie"})
    assert post_response.status_code == 200

    get_response = web_client.get('/artists')
    assert get_response.status_code == 200
    assert get_response.data.decode('utf-8') == "Please provide an artist and genre." \ 
      "Artist(1, Pixies, Indie)\n" \
      "Artist(2, ABBA, Pop)\n" \
      "Artist(3, Taylor Swift, Pop)\n" \
      "Artist(4, Nina Simone, Soul)\n" \
      "Artist(5, Wild Nothing, Indie)" 


```

