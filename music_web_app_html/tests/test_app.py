# Tests for your routes go here
from playwright.sync_api import Page, expect
# === Example Code Below ===

"""
GET /emoji
"""
def test_get_emoji(web_client):
    response = web_client.get("/emoji")
    assert response.status_code == 200
    assert response.data.decode("utf-8") == ":)"


# """
# When I call POST /albums with album info
# The album can be found in the album list and a response (200 OK)
# """
# def test_post_album(db_connection, web_client):
#     db_connection.seed("seeds/record_store.sql")
#     post_response = web_client.post('/albums', data={'title':'Voyager', 'release_year':2022, 'artist_id': 2})
#     assert post_response.status_code == 200


#     get_response = web_client.get('/albums')
#     assert get_response.status_code == 200
#     assert get_response.data.decode('utf-8') == "" \
#         "Album(1, In Absentia, 2002, 1)\n" \
#         "Album(2, Voyager, 2022, 2)"

def test_get_albums(page, db_connection):
    db_connection.seed("seeds/record_store.sql")
    page.goto(f"http://127.0.0.1:5001/albums")
    div_tags = page.locator("div")
    expect(div_tags).to_have_text([
        "Title: Doolittle\nReleased:1989",
        "Title: Surfer Rosa\nReleased:1988"
    ])



# Artist tests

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
POST /artists?name=WildNothing&genre=Indie
  Expected response (200 OK):
"""
def test_post_artists(db_connection, web_client):
    db_connection.seed("seeds/record_store.sql")

    post_response = web_client.post('/artists', data={"name":"Wild Nothing", "genre":"Indie"})
    assert post_response.status_code == 200

    get_response = web_client.get('/artists')
    assert get_response.status_code == 200
    assert get_response.data.decode('utf-8') == "" \
        "Artist(1, Pixies, Indie)\n" \
        "Artist(2, ABBA, Pop)\n" \
        "Artist(3, Taylor Swift, Pop)\n" \
        "Artist(4, Nina Simone, Soul)\n" \
        "Artist(5, Wild Nothing, Indie)" 