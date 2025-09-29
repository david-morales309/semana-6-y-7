import pytest
from fastapi import status

class TestGrooming:
    """Suite de tests personalizada para el dominio Mascotas Grooming (cita)"""

    def test_groom_create_cita_success(self, client):
        data = {
            "mascota": "Rocky",
            "servicio": "Baño y corte",
            "fecha": "2025-10-01",
            "realizada": False
        }
        response = client.post("/citas/", json=data)
        assert response.status_code == status.HTTP_201_CREATED
        assert response.json()["mascota"] == data["mascota"]

    def test_groom_create_cita_missing_field(self, client):
        data = {
            # "mascota": "Luna",
            "servicio": "Desparasitación",
            "fecha": "2025-10-02",
            "realizada": False
        }
        response = client.post("/citas/", json=data)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_groom_get_cita_by_id_success(self, client):
        data = {
            "mascota": "Toby",
            "servicio": "Corte de uñas",
            "fecha": "2025-10-03",
            "realizada": False
        }
        create_resp = client.post("/citas/", json=data)
        cita_id = create_resp.json()["id"]
        response = client.get(f"/citas/{cita_id}")
        assert response.status_code == status.HTTP_200_OK
        assert response.json()["mascota"] == data["mascota"]

    def test_groom_cita_not_found(self, client):
        response = client.get("/citas/99999")
        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_groom_update_cita_success(self, client):
        data = {
            "mascota": "Max",
            "servicio": "Vacunación",
            "fecha": "2025-10-04",
            "realizada": False
        }
        create_resp = client.post("/citas/", json=data)
        cita_id = create_resp.json()["id"]
        update_data = {"realizada": True}
        response = client.patch(f"/citas/{cita_id}", json=update_data)
        assert response.status_code == status.HTTP_200_OK
        assert response.json()["realizada"] is True

    def test_groom_delete_cita_success(self, client):
        data = {
            "mascota": "Nina",
            "servicio": "Limpieza dental",
            "fecha": "2025-10-05",
            "realizada": False
        }
        create_resp = client.post("/citas/", json=data)
        cita_id = create_resp.json()["id"]
        response = client.delete(f"/citas/{cita_id}")
        assert response.status_code == status.HTTP_204_NO_CONTENT

    def test_groom_update_invalid_field(self, client):
        data = {
            "mascota": "Simba",
            "servicio": "Baño medicado",
            "fecha": "2025-10-06",
            "realizada": False
        }
        create_resp = client.post("/citas/", json=data)
        cita_id = create_resp.json()["id"]
        update_data = {"campo_inexistente": "valor"}
        response = client.patch(f"/citas/{cita_id}", json=update_data)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_groom_list_all_citas(self, client):
        response = client.get("/citas/")
        assert response.status_code == status.HTTP_200_OK
        assert isinstance(response.json(), list)
