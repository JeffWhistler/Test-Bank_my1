from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.create_credit_secret_user_request import CreateCreditSecretUserRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.transfer_account_request import TransferAccountRequest
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class UserSteps(BaseSteps):
    def create_account(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post()
        return response

    def create_credit_secret_account(self, create_credit_secret_user_request: CreateCreditSecretUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_credit_secret_user_request.username, password=create_credit_secret_user_request.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post(create_credit_secret_user_request)
        return response

    def deposit_account(self, deposit_account_request: DepositAccountRequest, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.DEPOSIT_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(deposit_account_request)
        return response

    def deposit_account_invalid(self, deposit_account_request_invalid, create_user_request: CreateUserRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.DEPOSIT_ACCOUNT,
            ResponseSpecs.request_bad()
        ).post(deposit_account_request_invalid)
        return response

    def transfer_account(self, transfer_account_request: TransferAccountRequest, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.TRANSFER_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(transfer_account_request)
        return response

    def transfer_account_invalid(self, transfer_account_request_invalid, create_user_request: CreateUserRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.TRANSFER_ACCOUNT,
            ResponseSpecs.request_bad()
        ).post(transfer_account_request_invalid)
        return response

    def get_credit(self, credit_account_request, create_credit_secret_user_request):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_credit_secret_user_request.username, password=create_credit_secret_user_request.password),
            Endpoint.CREDIT_ACCOUNT,
            ResponseSpecs.request_created()
        ).post(credit_account_request)
        return response

    def get_credit_invalid(self, credit_account_request, create_user_request):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.CREDIT_ACCOUNT,
            ResponseSpecs.request_forbidden()
        ).post(credit_account_request)
        return response

    def repay_credit(self, repay_account_request, create_credit_secret_user_request):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_credit_secret_user_request.username, password=create_credit_secret_user_request.password),
            Endpoint.REPAY_CREDIT,
            ResponseSpecs.request_ok()
        ).post(repay_account_request)
        return response

    def repay_credit_invalid(self, repay_account_request_invalid, create_credit_secret_user_request):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_credit_secret_user_request.username, password=create_credit_secret_user_request.password),
            Endpoint.REPAY_CREDIT,
            ResponseSpecs.request_unprocessable()
        ).post(repay_account_request_invalid)
        return response


