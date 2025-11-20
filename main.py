from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Не забудьте установить секретный ключ для flash-сообщений

def get_db_connection():
    conn = sqlite3.connect('movie_database.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/movies', methods=['GET', 'POST'])
def movies():
    conn = get_db_connection()
    query = 'SELECT * FROM movies'
    params = []
    filters = []

    # Фильтрация по заголовку
    if 'title' in request.args and request.args['title']:
        title = request.args['title']
        filters.append('title LIKE ?')
        params.append(f'%{title}%')

    # Фильтрация по описанию
    if 'description' in request.args and request.args['description']:
        description = request.args['description']
        filters.append('description LIKE ?')
        params.append(f'%{description}%')

    # Фильтрация по дате выпуска
    if 'release_date_from' in request.args and request.args['release_date_from']:
        release_date_from = request.args['release_date_from']
        filters.append('release_date >= ?')
        params.append(release_date_from)

    if 'release_date_to' in request.args and request.args['release_date_to']:
        release_date_to = request.args['release_date_to']
        filters.append('release_date <= ?')
        params.append(release_date_to)

    # Фильтрация по рейтингу
    if 'rating' in request.args and request.args['rating']:
        rating = request.args['rating']
        filters.append('rating >= ?')
        params.append(rating)

    # Добавление фильтров в запрос
    if filters:
        query += ' WHERE ' + ' AND '.join(filters)

    # Сортировка
    if 'sort' in request.args:
        sort = request.args['sort']
        ALLOWED_SORTS = ['title', 'release_date', 'rating']  # Разрешенные поля для сортировки
        if sort in ALLOWED_SORTS:
            query += f' ORDER BY {sort}'

    try:
        movies = conn.execute(query, params).fetchall()
    except sqlite3.OperationalError as e:
        flash(f'An error occurred: {e}')
        movies = []
    finally:
        conn.close()

    return render_template('movies.html', movies=movies)



@app.route('/serials', methods=['GET', 'POST'])
def serials():
    conn = get_db_connection()
    query = 'SELECT * FROM serials'
    params = []
    filters = []

    # Фильтрация по заголовку
    if 'title' in request.args and request.args['title']:
        title = request.args['title']
        filters.append('title LIKE ?')
        params.append(f'%{title}%')

    # Фильтрация по описанию
    if 'description' in request.args and request.args['description']:
        description = request.args['description']
        filters.append('description LIKE ?')
        params.append(f'%{description}%')
# Фильтрация по дате выпуска
    if 'release_date_from' in request.args and request.args['release_date_from']:
        release_date_from = request.args['release_date_from']
        filters.append('release_date >= ?')
        params.append(release_date_from)

    if 'release_date_to' in request.args and request.args['release_date_to']:
        release_date_to = request.args['release_date_to']
        filters.append('release_date <= ?')
        params.append(release_date_to)

    # Фильтрация по рейтингу
    if 'rating' in request.args and request.args['rating']:
        rating = request.args['rating']
        filters.append('rating >= ?')
        params.append(rating)

    # Добавление фильтров в запрос
    if filters:
        query += ' WHERE ' + ' AND '.join(filters)

    # Сортировка
    if 'sort' in request.args:
        sort = request.args['sort']
        ALLOWED_SORTS = ['title', 'release_date', 'rating']  # Разрешенные поля для сортировки
        if sort in ALLOWED_SORTS:
            query += f' ORDER BY {sort}'

    try:
        serials = conn.execute(query, params).fetchall()
    except sqlite3.OperationalError as e:
        flash(f'An error occurred: {e}')
        serials = []
    finally:
        conn.close()

    return render_template('serials.html', serials=serials)

@app.route('/add_movie', methods=['POST'])
def add_movie():
    title = request.form['title']
    description = request.form['description']
    release_date = request.form['release_date']
    duration = request.form['duration']
    rating = request.form['rating']

    # Проверка формата даты
    try:
        datetime.strptime(release_date, '%Y-%m-%d')  # Измените формат на 'YYYY-MM-DD'
    except ValueError:
        flash('Invalid date format. Please use YYYY-MM-DD.')
        return redirect(url_for('movies'))

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO movies (title, description, release_date, duration, rating) VALUES (?, ?, ?, ?, ?)',
                   (title, description, release_date, duration, rating))
    conn.commit()
    conn.close()
    flash('Movie added successfully!')
    return redirect(url_for('movies'))

@app.route('/add_serial', methods=['POST'])
def add_serial():
    title = request.form['title']
    description = request.form['description']
    release_date = request.form['release_date']
    episodes = request.form['episodes']
    rating = request.form['rating']

    # Проверка формата даты
    try:
        datetime.strptime(release_date, '%Y-%m-%d')  # Измените формат на 'YYYY-MM-DD'
    except ValueError:
        flash('Invalid date format. Please use YYYY-MM-DD.')
        return redirect(url_for('serials'))

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO serials (title, description, release_date, episodes, rating) VALUES (?, ?, ?, ?, ?)',
                   (title, description, release_date, episodes, rating))
    conn.commit()
    conn.close()
    flash('Serial added successfully!')
    return redirect(url_for('serials'))

@app.route('/subscriptions', methods=['GET', 'POST'])
def subscriptions():
    conn = get_db_connection()
    query = 'SELECT * FROM subscriptions'
    params = []
    filters = []

    # Фильтрация по типу подписки
    if 'subscription_type' in request.args and request.args['subscription_type']:
        subscription_type = request.args['subscription_type']
        filters.append('subscription_type LIKE ?')
        params.append(f'%{subscription_type}%')

    # Фильтрация по user_id
    if 'user_id' in request.args and request.args['user_id']:
        user_id = request.args['user_id']
        filters.append('user_id = ?')
        params.append(user_id)

    # Добавление фильтров в запрос
    if filters:
        query += ' WHERE ' + ' AND '.join(filters)

    # Сортировка
    if 'sort' in request.args:
        sort = request.args['sort']
        ALLOWED_SORTS = ['start_date', 'end_date', 'status']  # Разрешенные поля для сортировки
        if sort in ALLOWED_SORTS:
            query += f' ORDER BY {sort}'

    try:
        subscriptions = conn.execute(query, params).fetchall()
    except sqlite3.OperationalError as e:
        flash(f'An error occurred: {e}')
        subscriptions = []
    finally:
        conn.close()

    return render_template('subscriptions.html', subscriptions=subscriptions)
@app.route('/reviews', methods=['GET', 'POST'])
def reviews():
    conn = get_db_connection()
    query = 'SELECT * FROM reviews'
    params = []
    filters = []

    # Фильтрация по комментарию
    if 'comment' in request.args and request.args['comment']:
        comment = request.args['comment']
        filters.append('comment LIKE ?')
        params.append(f'%{comment}%')

    # Фильтрация по user_id
    if 'user_id' in request.args and request.args['user_id']:
        user_id = request.args['user_id']
        filters.append('user_id = ?')
        params.append(user_id)

    # Фильтрация по movie_id
    if 'movie_id' in request.args and request.args['movie_id']:
        movie_id = request.args['movie_id']
        filters.append('movie_id = ?')
        params.append(movie_id)

    # Фильтрация по serials_id
    if 'serials_id' in request.args and request.args['serials_id']:
        serials_id = request.args['serials_id']
        filters.append('serials_id = ?')
        params.append(serials_id)

    # Добавление фильтров в запрос
    if filters:
        query += ' WHERE ' + ' AND '.join(filters)

    # Сортировка
    if 'sort' in request.args:
        sort = request.args['sort']
        ALLOWED_SORTS = ['rating', 'created_at']  # Разрешенные поля для сортировки
        if sort in ALLOWED_SORTS:
            query += f' ORDER BY {sort}'

    try:
        reviews = conn.execute(query, params).fetchall()
    except sqlite3.OperationalError as e:
        flash(f'An error occurred: {e}')
        reviews = []
    finally:
        conn.close()

    return render_template('reviews.html', reviews=reviews)
@app.route('/users', methods=['GET', 'POST'])
def users():
    conn = get_db_connection()
    query = 'SELECT * FROM users'
    params = []
    filters = []

    # Фильтрация по имени пользователя
    if 'username' in request.args and request.args['username']:
        username = request.args['username']
        filters.append('username LIKE ?')
        params.append(f'%{username}%')

    # Фильтрация по email
    if 'email' in request.args and request.args['email']:
        email = request.args['email']
        filters.append('email LIKE ?')
        params.append(f'%{email}%')

    # Добавление фильтров в запрос
    if filters:
        query += ' WHERE ' + ' AND '.join(filters)

    # Сортировка
    if 'sort' in request.args:
        sort = request.args['sort']
        ALLOWED_SORTS = ['username', 'email', 'created_at']  # Разрешенные поля для сортировки
        if sort in ALLOWED_SORTS:
            query += f' ORDER BY {sort}'

    try:
        users = conn.execute(query, params).fetchall()
    except sqlite3.OperationalError as e:
        flash(f'An error occurred: {e}')
        users = []
    finally:
        conn.close()

    return render_template('users.html', users=users)


@app.route('/add_subscription', methods=['POST'])
def add_subscription():
    user_id = request.form['user_id']
    subscription_type = request.form['subscription_type']

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO subscriptions (user_id, subscription_type) VALUES (?, ?)',
                   (user_id, subscription_type))
    conn.commit()
    conn.close()
    flash('Subscription added successfully!')
    return redirect(url_for('subscriptions'))
@app.route('/add_review', methods=['POST'])
def add_review():
    user_id = request.form['user_id']
    movie_id = request.form.get('movie_id')
    serials_id = request.form.get('serials_id')
    rating = request.form['rating']
    comment = request.form['comment']

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO reviews (user_id, movie_id, serials_id, rating, comment) VALUES (?, ?, ?, ?, ?)',
                   (user_id, movie_id, serials_id, rating, comment))
    conn.commit()
    conn.close()
    flash('Review added successfully!')
    return redirect(url_for('reviews'))

@app.route('/add_user', methods=['POST'])
def add_user():
    username = request.form['username']
    email = request.form['email']
    password = request.form['password']  # В реальном приложении не забудьте хешировать пароль

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)',
                   (username, email, password))  # Замените password на хеш пароля
    conn.commit()
    conn.close()
    flash('User added successfully!')
    return redirect(url_for('users'))

@app.route('/delete_movie/<int:movie_id>', methods=['POST'])
def delete_movie(movie_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM movies WHERE movie_id = ?', (movie_id,))
    conn.commit()
    conn.close()
    flash('Movie deleted successfully!')
    return redirect(url_for('movies'))

@app.route('/delete_serial/<int:serial_id>', methods=['POST'])
def delete_serial(serial_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM serials WHERE serials_id = ?', (serial_id,))
    conn.commit()
    conn.close()
    flash('Serial deleted successfully!')
    return redirect(url_for('serials'))

@app.route('/delete_user/<int:user_id>', methods=['POST'])
def delete_user(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM users WHERE user_id = ?', (user_id,))
    conn.commit()
    conn.close()
    flash('User deleted successfully!')
    return redirect(url_for('users'))

@app.route('/delete_review/<int:review_id>', methods=['POST'])
def delete_review(review_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM reviews WHERE review_id = ?', (review_id,))
    conn.commit()
    conn.close()
    flash('Review deleted successfully!')
    return redirect(url_for('reviews'))

@app.route('/delete_subscription/<int:subscription_id>', methods=['POST'])
def delete_subscription(subscription_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM subscriptions WHERE subscription_id = ?', (subscription_id,))
    conn.commit()
    conn.close()
    flash('Subscription deleted successfully!')
    return redirect(url_for('subscriptions'))


@app.route('/edit_user/<int:user_id>', methods=['GET', 'POST'])
def edit_user(user_id):
    conn = get_db_connection()

    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']  # В реальном приложении не забудьте хешировать пароль

        # Проверка на наличие пользователя
        cursor = conn.cursor()
        cursor.execute('UPDATE users SET username = ?, email = ?, password_hash = ? WHERE user_id = ?',
                       (username, email, password, user_id))
        conn.commit()
        conn.close()
        flash('User updated successfully!')
        return redirect(url_for('users'))

    # GET-запрос: получение данных пользователя
    user = conn.execute('SELECT * FROM users WHERE user_id = ?', (user_id,)).fetchone()
    conn.close()

    if user is None:
        flash('User not found!')
        return redirect(url_for('users'))

    return render_template('edit_user.html', user=user)


if __name__ == '__main__':
    app.run(debug=True)
