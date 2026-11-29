def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok"}


def test_pages_open(client):
    assert client.get("/").status_code == 200
    assert client.get("/lobby").status_code == 200
    assert client.get("/game/ABC234").status_code == 200


def test_bad_room_code_is_404(client):
    assert client.get("/game/bad").status_code == 404


def test_socket_hello_and_ping(app):
    from server import socketio

    sio = socketio.test_client(app)
    assert sio.is_connected()
    received = sio.get_received()
    assert any(m["name"] == "server_hello" for m in received)
    assert sio.emit("ping_server", {}, callback=True) == {"ok": True}
    sio.disconnect()
