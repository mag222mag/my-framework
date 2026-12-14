import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.transaction_crud import TransactionCrudDb as Transaction

@pytest.mark.api
class TestCreateAccount:
    def test_transfer_account_valid(self, db_session: Session, api_manager: ApiManager, transfer_account_request):
        # Перевод с 1-ого банк счета юзера на 2 банк счет
        response = api_manager.user_steps.transfer_account(*transfer_account_request)

        assert transfer_account_request[0].fromAccountId == response.fromAccountId
        assert transfer_account_request[0].toAccountId == response.toAccountId
        assert response.fromAccountIdBalance == 0

        transaction_from_db = Transaction.get_transaction_from_account_id(db_session, transfer_account_request[0].fromAccountId)
        assert transaction_from_db.from_account_id ==  transfer_account_request[0].fromAccountId, 'Баланс не совпадает с суммой пополнения'

        transaction_from_db = Transaction.get_transaction_to_account_id(db_session, transfer_account_request[0].toAccountId)
        assert transaction_from_db.to_account_id == transfer_account_request[0].toAccountId



    def test_transfer_account_invalid_401(self, db_session: Session, api_manager: ApiManager, transfer_account_invalid_request_401):
        api_manager.user_steps.transfer_account_invalid_401(transfer_account_invalid_request_401[0])

        transaction_from_db = Transaction.get_transaction_from_account_id(db_session, transfer_account_invalid_request_401[0].fromAccountId)
        assert transaction_from_db is None, "Транзакция не должна создаваться при 401 ошибке"
