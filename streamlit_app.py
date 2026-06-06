import streamlit as st

st.title("🎈 My new app")
st.write(
    "из Colab в Streamlit"
)

# Инициализируем состояние приложения
if 'tasks' not in st.session_state:
    st.session_state.tasks = []

# Заголовок приложения
st.title("Менеджер задач")

# Горизонтальное расположение: поле ввода + кнопка «Добавить»
col1, col2 = st.columns([3, 1])

with col1:
    # Поле ввода — используем key для сохранения состояния
    new_task = st.text_input(
        label="",  # Обязательный параметр: пустая строка — без подписи
        placeholder='Введите новую задачу...',
        key='new_task_input'
    )

with col2:
    add_button = st.button("Добавить", type="primary", use_container_width=True)

# Обработка добавления задачи
if add_button and new_task.strip():
    st.session_state.tasks.append({
        'name': new_task.strip(),
        'done': False
    })
    # Очищаем поле ввода
    st.session_state['new_task_input'] = ''
    st.rerun()

# Отображаем список задач с чекбоксами
for i, task in enumerate(st.session_state.tasks):
    is_done = st.checkbox(
        task['name'],
        value=task['done'],
        key=f"task_{i}"
    )
    if is_done != task['done']:
        st.session_state.tasks[i]['done'] = is_done

# Кнопка «Удалить выполненные»
clear_done_button = st.button("Удалить выполненные", type="secondary", use_container_width=True)
if clear_done_button:
    st.session_state.tasks = [
        task for task in st.session_state.tasks if not task['done']
    ]
    st.rerun()

# Индикатор прогресса (опционально)
if st.session_state.tasks:
    total = len(st.session_state.tasks)
    completed = sum(1 for task in st.session_state.tasks if task['done'])
    progress = completed / total if total > 0 else 0
    st.progress(progress)
    st.write(f"Выполнено: {completed} из {total} задач")
