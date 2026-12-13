from flask import Blueprint, render_template, request, redirect, url_for, session, flash, current_app
from app.web.forms import RegisterForm, LoginForm, PredictForm
from app.services.auth_service import AuthService
from app.services.prediction_service import PredictionService
from app.infrastructure.repositories import SQLAlchemyUserRepository, SQLAlchemyPredictionRepository

web_bp = Blueprint('web', __name__)

def get_services():
    user_repo = SQLAlchemyUserRepository()
    pred_repo = SQLAlchemyPredictionRepository()
    auth_service = AuthService(user_repo)
    pred_service = PredictionService(current_app.ml_client, pred_repo)
    return auth_service, pred_service

@web_bp.route('/')
def index():
    return redirect(url_for('web.predict') if session.get('user_id') else url_for('web.login'))

@web_bp.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        auth_service, _ = get_services()
        try:
            auth_service.register(form.username.data, form.password.data)
            flash('Регистрация успешна! Войдите.', 'success')
            return redirect(url_for('web.login'))
        except ValueError as e:
            flash(str(e), 'danger')
    return render_template('register.html', form=form)

@web_bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        auth_service, _ = get_services()
        try:
            user = auth_service.login(form.username.data, form.password.data)
            session['user_id'] = user.id
            flash('Вы вошли в систему', 'success')
            return redirect(url_for('web.predict'))
        except ValueError as e:
            flash(str(e), 'danger')
    return render_template('login.html', form=form)

@web_bp.route('/logout')
def logout():
    session.pop('user_id', None)
    return redirect(url_for('web.login'))

@web_bp.route('/predict', methods=['GET', 'POST'])
def predict():
    if not session.get('user_id'):
        return redirect(url_for('web.login'))
    
    form = PredictForm()
    result = None
    
    if form.validate_on_submit():
        _, pred_service = get_services()
        data = {
            "age": form.age.data, "income": form.income.data,
            "loan_amount": form.loan_amount.data, "loan_term": form.loan_term.data,
            "credit_history": form.credit_history.data, "dependents": form.dependents.data,
            "monthly_payment": form.monthly_payment.data
        }
        try:
            result = pred_service.make_prediction(session['user_id'], data)
        except Exception as e:
            flash(f"Ошибка ML API: {e}", 'danger')
            
    return render_template('predict.html', form=form, result=result)

@web_bp.route('/history')
def history():
    if not session.get('user_id'):
        return redirect(url_for('web.login'))
    
    # Получаем сервисы
    _, pred_service = get_services()
    
    # Используем репозиторий напрямую
    pred_repo = SQLAlchemyPredictionRepository()
    records = pred_repo.get_by_user_id(session['user_id'])
    
    # Отладка: выводим в консоль, сколько записей нашли
    print(f"DEBUG: Найдено {len(records)} записей для пользователя {session['user_id']}")
    
    return render_template('history.html', history=records)