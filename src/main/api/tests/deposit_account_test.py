import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.fixtures.db_fixture import db_session
from sqlalchemy.orm import Session

from src.main.api.models.deposit_account_request import DepositAccountRequest


@pytest.mark.api
class TestCreateAccount:
    def test_deposit_account_valid(self, db_session: Session, api_manager: ApiManager, deposit_account_request: DepositAccountRequest):
        # Полнение банк счета юзера
        response = api_manager.user_steps.deposit_account(*deposit_account_request)

        assert response.balance == deposit_account_request[0].amount

        account_from_db = Account.get_account_by_id(db_session, deposit_account_request[0].accountId)
        assert account_from_db.balance == deposit_account_request[0].amount, 'Баланс не совпадает с суммой пополнения'


    def test_deposit_account_invalid_400(self, db_session: Session, api_manager: ApiManager, deposit_account_invalid_request_400):
        api_manager.user_steps.deposit_account_invalid_400(*deposit_account_invalid_request_400)

        account_from_db = Account.get_account_by_id(db_session, deposit_account_invalid_request_400[0].accountId)
        assert account_from_db.balance == 0, 'Баланс не должен быть больше 0'



    def test_deposit_account_invalid_401(self, db_session: Session, api_manager: ApiManager, deposit_account_invalid_request_401):
        api_manager.user_steps.deposit_account_invalid_401(deposit_account_invalid_request_401[0])

        account_from_db = Account.get_account_by_id(db_session, deposit_account_invalid_request_401[0].accountId)
        assert account_from_db.balance == 0, 'Баланс не должен быть больше 0'


