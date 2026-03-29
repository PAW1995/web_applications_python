
# {{ NAME }} Route Design Recipe

_Copy this design recipe template to test-drive a plain-text Flask route._

## 1. Design the Route Signature

_Include the HTTP method, the path, and any query or body parameters._

```
# Request:
POST /albums

# With body parameters:
title=Voyage (string)
release_year=2022 (number - submitted as string)
artist_id=2 (number - submitted as string)

# Expected response (200 OK)
(No content)
```

## 2. Create Examples as Tests

_Go through each route and write down one or more example responses._

_Remember to try out different parameter values._

_Include the status code and the response body._

```python
# EXAMPLE

# POST /albums
#  Expected response (200 OK):
"""
Provide parameters to enter an entry
"""

# POST /albums?title=Voyage&release_year=2022&artist_id=2
#  Expected response (200 OK):
"""
No response
"""

# GET /albums
#  Expected response (200 OK):
"""
all albums shown including inputted album
"""
```

## 3. Test-drive the Route

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._

Here's an example for you to start with:

```python
"""
POST /albums
  Expected response (200 OK):
"""
def test_get_home(web_client):
    response = web_client.post('/albums', data={'title':'Voyager', 'release_year':2022, 'artist_id': 2})
    assert response.status_code == 200
    response_2 = web_client.get('/albums')
    assert response_2.data.decode('utf-8') == 'id:1, title:Voyager, release_year:2022, artist_id:2'


```

