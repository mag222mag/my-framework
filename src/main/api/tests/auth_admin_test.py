import pytest
from src.main.api.models.auth_login_request import AuthLoginRequest


@pytest.mark.api
class TestAuthAdmin:
    #позитивный кейс авторизации
    def test_auth_admin_valid(self, api_manager):
        auth_admin_request =  AuthLoginRequest(username="admin", password="123456")
        response = api_manager.admin_steps.login_user(auth_admin_request)

        assert response.user.username == auth_admin_request.username
        assert response.user.role == "ROLE_ADMIN"


    #тест на ОР 400
    @pytest.mark.parametrize(
        "username, password",
        [
            ("","123456"),
            ("admin","")
        ]
    )

    #негативный кейс авторизации ор 400
    def test_auth_admin_invalid(self, username, password, api_manager):
        auth_admin_request = AuthLoginRequest(username=username, password=password)
        api_manager.admin_steps.login_user_invalid_400(auth_admin_request)


    # тест на ОР 401
    @pytest.mark.parametrize(
        "username, password",
        [
            ("adm", "123456"),
            ("admin", "123")
        ]
    )

    # негативный кейс авторизации ор 401
    def test_auth_admin_invalid_401(self, username, password, api_manager):
        auth_admin_request = AuthLoginRequest(username=username, password=password)
        api_manager.admin_steps.login_user_invalid_401(auth_admin_request)




    def test_auth_user_valid(self, api_manager, create_user_request):
        response = api_manager.admin_steps.login_user(create_user_request)

        assert response.user.username == create_user_request.username
        assert response.user.role == create_user_request.role


    def test_auth_user_invalid_401(self, api_manager, create_user_request):
        auth_admin_request =  AuthLoginRequest(username="max000", password="Pas!sw0rd")
        api_manager.admin_steps.login_user_invalid_401(auth_admin_request)




