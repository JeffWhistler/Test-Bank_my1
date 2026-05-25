from sqlalchemy.orm import Session
import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.db.crud.transaction_crud import TransactionCrudDb as Transaction


@pytest.mark.api
class TestTransferAccount:
    def test_transfer_account(self, db_session: Session, api_manager: ApiManager, transfer_account_request, first_account, create_user_request: CreateUserRequest):
        response = api_manager.user_steps.transfer_account(transfer_account_request, create_user_request)

        assert response.fromAccountIdBalance == first_account.balance - transfer_account_request.amount

        balance_account_from_db = Transaction.get_balance_by_id(db_session, response.fromAccountId)

        assert balance_account_from_db.balance == 0
        assert balance_account_from_db.id == response.fromAccountId, "Счет не создался, id счета нет в БД"
        assert balance_account_from_db.number is not None, "Номер счета отсутствует в БД"

    def test_transfer_account_invalid(self, db_session: Session, api_manager: ApiManager, transfer_account_request_invalid, first_account, create_user_request: CreateUserRequest):
        api_manager.user_steps.transfer_account_invalid(transfer_account_request_invalid, create_user_request)
        # 400, попытка перевести на счет отправителя
