import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit



@pytest.mark.api
class TestCreditRepay:
    def test_credit_repay_valid(self, db_session: Session, api_manager: ApiManager, credit_repay_request):
         # Погашение кредита
        response = api_manager.user_steps.credit_repay(*credit_repay_request)

        assert credit_repay_request[0].amount == response.amountDeposited

        credit_from_db = Credit.get_credit_by_account_id(db_session, credit_repay_request[0].accountId)
        assert credit_from_db.amount == credit_repay_request[0].amount
        assert credit_from_db.account_id == credit_repay_request[0].accountId
        assert credit_from_db.balance == 0


    def test_credit_repay_invalid_422(self, db_session: Session, api_manager: ApiManager, credit_repay_invalid_request_422):
        api_manager.user_steps.credit_repay_invalid_422(*credit_repay_invalid_request_422)

        credit_from_db = Credit.get_credit_by_account_id(db_session, credit_repay_invalid_request_422[0].accountId)
        assert credit_from_db.amount != credit_repay_invalid_request_422[0].amount
        assert credit_from_db.account_id == credit_repay_invalid_request_422[0].accountId
        assert credit_from_db.balance != 0
