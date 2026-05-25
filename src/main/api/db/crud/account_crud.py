from sqlalchemy.orm import Session

from src.main.api.db.models.account_table import Account


class AccountCrudDb:
    @staticmethod
    def get_account_by_id(db: Session, account_id: int) -> type[Account] | None:
        return db.query(Account).filter_by(id=account_id).first()

    @staticmethod
    def get_balance_by_id(db: Session, account_id: int) -> type[Account] | None:
        return db.query(Account).filter_by(id=account_id).first()

    @staticmethod
    def delete_account(db: Session, account_id: int) -> None:
        account_to_delete = db.query(Account).filter_by(id=account_id).first()
        if account_to_delete:
            db.delete(account_to_delete)
            db.commit()

