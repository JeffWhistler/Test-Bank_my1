from sqlalchemy.orm import Session
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
import pytest
from src.main.api.classes.api_manager import ApiManager


@pytest.mark.api
class TestCreditRequest:
    def test_credit_request(self, db_session: Session, api_manager: ApiManager, credit_account_request, create_credit_secret_user_request):
        response = api_manager.user_steps.get_credit(credit_account_request, create_credit_secret_user_request)

        assert response.balance == 5500

        credit_from_db = Credit.get_credit_by_id(db_session, response.creditId)
        assert credit_from_db.id == response.creditId, "id погашенного кредита не совпадает с id кредита в БД"
        assert credit_from_db.term_months == response.termMonths, "Срок выдачи кредита не совпадает со сроком в базе"

    def test_credit_request_invalid(self, db_session: Session, api_manager: ApiManager, credit_account_request, create_user_request):
        response = api_manager.user_steps.get_credit_invalid(credit_account_request, create_user_request)
        # 403, попытка получения кредита с ролью ROLE_USER