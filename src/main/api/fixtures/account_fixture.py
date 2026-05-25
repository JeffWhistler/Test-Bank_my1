import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.credit_request import CreditRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.transfer_account_request import TransferAccountRequest


@pytest.fixture
def transfer_account_request(first_account, second_account):
    transfer_request = TransferAccountRequest(
        fromAccountId=first_account.id,
        toAccountId=second_account.id,
        amount=1500
    )
    return transfer_request


@pytest.fixture
def transfer_account_request_invalid(first_account):
    transfer_request = TransferAccountRequest(
        fromAccountId=first_account.id,
        toAccountId=first_account.id,
        amount=1500
    )
    return transfer_request


@pytest.fixture
def deposit_account_request(create_account_user_id):
    deposit_request = DepositAccountRequest(
        accountId=create_account_user_id,
        amount=1500
    )
    return deposit_request


@pytest.fixture
def deposit_account_request_invalid(create_account_user_id):
    deposit_request = DepositAccountRequest(
        accountId=create_account_user_id,
        amount=50
    )
    return deposit_request


@pytest.fixture
def credit_account_request(api_manager: ApiManager, create_credit_secret_user_request):
    response = api_manager.user_steps.create_credit_secret_account(create_credit_secret_user_request)
    credit_request = CreditRequest(
        accountId=response.id,
        amount=5500,
        termMonths=12
    )
    return credit_request


@pytest.fixture
def repay_credit_request(api_manager: ApiManager, credit_account_request, create_credit_secret_user_request):
    response = api_manager.user_steps.get_credit(credit_account_request, create_credit_secret_user_request)
    repay_request = CreditRepayRequest(
        creditId=response.creditId,
        accountId=response.id,
        amount=5500
    )
    return repay_request


@pytest.fixture
def repay_credit_request_invalid(api_manager: ApiManager, credit_account_request, create_credit_secret_user_request):
    response = api_manager.user_steps.get_credit(credit_account_request, create_credit_secret_user_request)
    repay_request = CreditRepayRequest(
        creditId=response.creditId,
        accountId=response.id,
        amount=5000
    )
    return repay_request