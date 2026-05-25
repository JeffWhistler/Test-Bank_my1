from sqlalchemy.orm import Session
import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.fixtures.db_fixture import db_session


@pytest.mark.api
class TestRepayCredit:
    def test_repay_credit(self, db_session: Session, api_manager: ApiManager, repay_credit_request, create_credit_secret_user_request):
        response = api_manager.user_steps.repay_credit(repay_credit_request, create_credit_secret_user_request)

        assert response.amountDeposited == repay_credit_request.amount

        credit_from_db = Credit.get_credit_by_id(db_session, response.creditId)

        assert credit_from_db.id == response.creditId, "id погашенного кредита не совпадает с id кредита в БД"

    def test_repay_credit_invalid(self, api_manager: ApiManager, repay_credit_request_invalid, create_credit_secret_user_request):
        api_manager.user_steps.repay_credit_invalid(repay_credit_request_invalid, create_credit_secret_user_request)
        # 422 Гасим не всю сумму