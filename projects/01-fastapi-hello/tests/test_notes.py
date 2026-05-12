import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_healthz(client: AsyncClient) -> None:
    r = await client.get("/healthz")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


@pytest.mark.asyncio
async def test_crud_flow(client: AsyncClient) -> None:
    # create
    r = await client.post("/notes", json={"title": "first", "body": "hello"})
    assert r.status_code == 201, r.text
    note = r.json()
    note_id = note["id"]
    assert note["title"] == "first"
    assert note["body"] == "hello"

    # get one
    r = await client.get(f"/notes/{note_id}")
    assert r.status_code == 200
    assert r.json()["id"] == note_id

    # list
    r = await client.get("/notes")
    assert r.status_code == 200
    assert len(r.json()) == 1

    # update
    r = await client.patch(f"/notes/{note_id}", json={"body": "updated"})
    assert r.status_code == 200
    assert r.json()["body"] == "updated"
    assert r.json()["title"] == "first"

    # delete
    r = await client.delete(f"/notes/{note_id}")
    assert r.status_code == 204

    # gone
    r = await client.get(f"/notes/{note_id}")
    assert r.status_code == 404


@pytest.mark.asyncio
async def test_validation(client: AsyncClient) -> None:
    r = await client.post("/notes", json={"title": ""})
    assert r.status_code == 422


@pytest.mark.asyncio
async def test_request_id_propagation(client: AsyncClient) -> None:
    r = await client.get("/healthz", headers={"x-request-id": "abc-123"})
    assert r.headers["x-request-id"] == "abc-123"
