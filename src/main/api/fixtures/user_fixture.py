import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_credit_secret_user_request import CreateCreditSecretUserRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.transfer_account_request import TransferAccountRequest


@pytest.fixture
def create_user_request(api_manager):
    user_request = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user(user_request)
    return user_request


@pytest.fixture
def create_credit_secret_user_request(api_manager: ApiManager):
    user_request = RandomModelGenerator.generate(CreateCreditSecretUserRequest)
    api_manager.admin_steps.create_credit_secret_user(user_request)
    return user_request


@pytest.fixture
def create_account_user_id(api_manager: ApiManager, create_user_request: CreateUserRequest):
    response = api_manager.user_steps.create_account(create_user_request)
    return response.id


@pytest.fixture
def first_account(api_manager: ApiManager, create_account_user_id, create_user_request: CreateUserRequest):
    deposit_account_request = DepositAccountRequest(accountId=create_account_user_id, amount=1500)
    response = api_manager.user_steps.deposit_account(deposit_account_request, create_user_request)
    return response


@pytest.fixture
def second_account(api_manager: ApiManager,  create_user_request: CreateUserRequest):
    response = api_manager.user_steps.create_account(create_user_request)
    return response


