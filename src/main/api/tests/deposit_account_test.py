from sqlalchemy.orm import Session

import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.db.crud.transaction_crud import TransactionCrudDb as Transaction


@pytest.mark.api
class TestDepositAccount:
    def test_deposit_account(self, db_session: Session, api_manager: ApiManager, deposit_account_request, create_user_request: CreateUserRequest):
        response = api_manager.user_steps.deposit_account(deposit_account_request, create_user_request)

        assert response.balance == 1500

        balance_account_from_db = Transaction.get_balance_by_id(db_session, response.id)

        assert balance_account_from_db.balance == 1500
        assert balance_account_from_db.id == response.id, "Счет не создался, id счета нет в БД"
        assert balance_account_from_db.balance is not None, "Поле баланса нет в БД"

    def test_deposit_account_invalid(self, db_session: Session, api_manager: ApiManager, deposit_account_request_invalid, create_user_request: CreateUserRequest):
        api_manager.user_steps.deposit_account_invalid(deposit_account_request_invalid, create_user_request)
        # 400 ошибка, сумма пополнения <1000
