import pytest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.credit_request_request import CreditRequestRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.transfer_account_request import TransferAccountRequest


@pytest.fixture
def create_user_request(api_manager):
    create_user_req = CreateUserRequest(username="Max222", password="Pas!sw0rd", role="ROLE_USER")
    api_manager.admin_steps.create_user(create_user_req)
    return create_user_req

@pytest.fixture
def deposit_account_request(api_manager):
    # Создаем пользователя и авторизуемся
    create_user_req = CreateUserRequest(username="Max222", password="Pas!sw0rd", role="ROLE_USER")
    api_manager.admin_steps.create_user(create_user_req)
    # Создаем банк счет
    create_account_req = api_manager.user_steps.create_account(create_user_req)
    # Сохраняем id из тела ответа созданного счета
    id = create_account_req.id
    # Пополняем банк счет
    deposit_account_req = DepositAccountRequest(amount=1200, accountId=id)

    return deposit_account_req, create_user_req


@pytest.fixture
def deposit_account_invalid_request_400(api_manager):
    # Создаем пользователя и авторизуемся
    create_user_req = CreateUserRequest(username="Max222", password="Pas!sw0rd", role="ROLE_USER")
    api_manager.admin_steps.create_user(create_user_req)
    # Создаем банк счет
    create_account_req = api_manager.user_steps.create_account(create_user_req)
    # Сохраняем id из тела ответа созданного счета
    id = create_account_req.id
    # Пополняем банк счет
    deposit_account_req = DepositAccountRequest(amount=0, accountId=id)

    return deposit_account_req, create_user_req


@pytest.fixture
def deposit_account_invalid_request_401(api_manager):
    # Создаем пользователя и авторизуемся
    create_user_req = CreateUserRequest(username="Max222", password="Pas!sw0rd", role="ROLE_USER")
    api_manager.admin_steps.create_user(create_user_req)
    # Создаем банк счет
    create_account_req = api_manager.user_steps.create_account(create_user_req)
    # Сохраняем id из тела ответа созданного счета
    id = create_account_req.id
    # Пополняем банк счет
    deposit_account_req = DepositAccountRequest(amount=1000, accountId=id)

    return deposit_account_req, create_user_req


@pytest.fixture
def transfer_account_request(api_manager):
    # Создаем пользователя и авторизуемся
    create_user_req = CreateUserRequest(username="Max222", password="Pas!sw0rd", role="ROLE_USER")
    api_manager.admin_steps.create_user(create_user_req)
    # Создаем банк счет
    create_account_req = api_manager.user_steps.create_account(create_user_req)
    # Сохраняем id из тела ответа созданного счета
    id_1 = create_account_req.id
    # Создаем 2 банк счет
    create_account_req = api_manager.user_steps.create_account(create_user_req)
    # Сохраняем id из тела ответа созданного счета
    id_2 = create_account_req.id
    # Пополняем банк счет
    deposit_account_req = DepositAccountRequest(amount=1000, accountId=id_1)
    api_manager.user_steps.deposit_account(deposit_account_req, create_user_req)
    # Переводим с 1-ого банк счета юзера на 2 банк счет
    transfer_account_req = TransferAccountRequest(fromAccountId=id_1, toAccountId=id_2, amount=1000)

    return transfer_account_req, create_user_req

@pytest.fixture
def transfer_account_invalid_request_401(api_manager):
    # Создаем пользователя и авторизуемся
    create_user_req = CreateUserRequest(username="Max222", password="Pas!sw0rd", role="ROLE_USER")
    api_manager.admin_steps.create_user(create_user_req)
    # Создаем банк счет
    create_account_req = api_manager.user_steps.create_account(create_user_req)
    # Сохраняем id из тела ответа созданного счета
    id_1 = create_account_req.id
    # Создаем 2 банк счет
    create_account_req = api_manager.user_steps.create_account(create_user_req)
    # Сохраняем id из тела ответа созданного счета
    id_2 = create_account_req.id
    # Пополняем банк счет
    deposit_account_req = DepositAccountRequest(amount=1000, accountId=id_1)
    api_manager.user_steps.deposit_account(deposit_account_req, create_user_req)
    # Переводим с 1-ого банк счета юзера на 2 банк счет
    transfer_account_req = TransferAccountRequest(fromAccountId=id_1, toAccountId=id_2, amount=1000)

    return transfer_account_req, create_user_req

@pytest.fixture
def create_user_request_credit(api_manager):
    # Создаем пользователя и авторизуемся
    create_user_req = CreateUserRequest(username="Max222", password="Pas!sw0rd", role="ROLE_CREDIT_SECRET")
    api_manager.admin_steps.create_user(create_user_req)
    # Создаем банк счет
    create_account_req = api_manager.user_steps.create_account(create_user_req)
    # Сохраняем id из тела ответа созданного счета
    id = create_account_req.id
    # Получаем кредит
    create_user_req_credit = CreditRequestRequest(accountId=id, amount=5000, termMonths=12)

    return create_user_req_credit, create_user_req


@pytest.fixture
def create_user_request_credit_invalid_404(api_manager):
    # Создаем пользователя и авторизуемся
    create_user_req = CreateUserRequest(username="Max222", password="Pas!sw0rd", role="ROLE_CREDIT_SECRET")
    api_manager.admin_steps.create_user(create_user_req)
    # Создаем банк счет
    create_account_req = api_manager.user_steps.create_account(create_user_req)
    # Сохраняем id из тела ответа созданного счета
    id = create_account_req.id
    # Получаем кредит
    create_user_req_credit = CreditRequestRequest(accountId=id, amount=5000, termMonths=12)
    api_manager.user_steps.credit_request(create_user_req_credit, create_user_req)

    return create_user_req_credit, create_user_req

@pytest.fixture
def credit_repay_request(api_manager):
    # Создаем пользователя и авторизуемся
    create_user_req = CreateUserRequest(username="Max222", password="Pas!sw0rd", role="ROLE_CREDIT_SECRET")
    api_manager.admin_steps.create_user(create_user_req)
    # Создаем банк счет
    create_account_req = api_manager.user_steps.create_account(create_user_req)
    # Сохраняем id из тела ответа созданного счета
    id = create_account_req.id
    # Получаем кредит
    create_user_req_credit = CreditRequestRequest(accountId=id, amount=5000, termMonths=12)
    create_req_credit = api_manager.user_steps.credit_request(create_user_req_credit, create_user_req)
    #Сохраняем id кредита из тела ответа
    id_credit = create_req_credit.creditId
    # Погашаем кредит
    credit_repay_req = CreditRepayRequest(creditId=id_credit, accountId=id, amount=5000)

    return credit_repay_req, create_user_req

@pytest.fixture
def credit_repay_invalid_request_422(api_manager):
    # Создаем пользователя и авторизуемся
    create_user_req = CreateUserRequest(username="Max222", password="Pas!sw0rd", role="ROLE_CREDIT_SECRET")
    api_manager.admin_steps.create_user(create_user_req)
    # Создаем банк счет
    create_account_req = api_manager.user_steps.create_account(create_user_req)
    # Сохраняем id из тела ответа созданного счета
    id = create_account_req.id
    # Получаем кредит
    create_user_req_credit = CreditRequestRequest(accountId=id, amount=5000, termMonths=12)
    create_req_credit = api_manager.user_steps.credit_request(create_user_req_credit, create_user_req)
    #Сохраняем id кредита из тела ответа
    id_credit = create_req_credit.creditId
    # Погашаем кредит
    credit_repay_req = CreditRepayRequest(creditId=id_credit, accountId=id, amount=4000)

    return credit_repay_req, create_user_req