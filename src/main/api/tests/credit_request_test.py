import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit


@pytest.mark.api
class TestCreditRequest:
    def test_credit_request_valid(self, db_session: Session, api_manager: ApiManager, create_user_request_credit):
         # Получаем кредит
        response = api_manager.user_steps.credit_request(*create_user_request_credit)

        assert create_user_request_credit[0].accountId == response.id
        assert create_user_request_credit[0].termMonths == response.termMonths
        assert create_user_request_credit[0].amount == response.amount

        credit_from_db = Credit.get_credit_by_account_id(db_session, create_user_request_credit[0].accountId)
        assert credit_from_db.account_id == create_user_request_credit[0].accountId
        assert credit_from_db.term_months == create_user_request_credit[0].termMonths
        assert credit_from_db.amount == create_user_request_credit[0].amount


    def test_credit_request_invalid_404(self, db_session: Session, api_manager: ApiManager, create_user_request_credit_invalid_404):
        # Попытка получить 2 кредит
        before_count = Credit.get_credit_count_by_account_id(db_session, create_user_request_credit_invalid_404[0].accountId)

        api_manager.user_steps.credit_request_invalid_404(*create_user_request_credit_invalid_404)

        after_count = Credit.get_credit_count_by_account_id(db_session, create_user_request_credit_invalid_404[0].accountId)
        assert before_count == after_count, "Кредит был создан, хотя не должен был"