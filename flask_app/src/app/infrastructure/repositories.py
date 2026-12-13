from app.domain.entities import User, PredictionRecord
from app.infrastructure.models import db, UserModel, PredictionModel

class SQLAlchemyUserRepository:
    def create(self, user: User) -> User:
        model = UserModel(username=user.username, hashed_password=user.hashed_password)
        db.session.add(model)
        db.session.commit()
        return User(id=model.id, username=model.username, hashed_password=model.hashed_password, created_at=model.created_at)

    def get_by_username(self, username: str) -> User | None:
        model = UserModel.query.filter_by(username=username).first()
        if not model:
            return None
        return User(id=model.id, username=model.username, hashed_password=model.hashed_password, created_at=model.created_at)

class SQLAlchemyPredictionRepository:
    def create(self, record: PredictionRecord) -> PredictionRecord:
        model = PredictionModel(user_id=record.user_id, input_data=record.input_data, prediction=record.prediction)
        db.session.add(model)
        db.session.commit()
        return PredictionRecord(id=model.id, user_id=model.user_id, input_data=model.input_data, prediction=model.prediction, created_at=model.created_at)

    def get_by_user_id(self, user_id: int) -> list[PredictionRecord]:
        models = PredictionModel.query.filter_by(user_id=user_id).order_by(PredictionModel.created_at.desc()).all()
        return [PredictionRecord(id=m.id, user_id=m.user_id, input_data=m.input_data, prediction=m.prediction, created_at=m.created_at) for m in models]