import matplotlib.pyplot as plt
from src.core.analytics import calories_by_meal_type, calories_by_goal

def plot_calories_by_meal_type(df):
    data = calories_by_meal_type(df)
    plt.figure(figsize=(8, 4))
    plt.bar(data["meal_type"], data["total_calories"])
    plt.title("Calories by Meal Type")
    plt.xlabel("Meal Type")
    plt.ylabel("Total Calories")
    plt.tight_layout()
    plt.show()

def plot_calories_by_goal(df):
    data = calories_by_goal(df)
    plt.figure(figsize=(8, 4))
    plt.bar(data["goal"], data["total_calories"])
    plt.title("Calories by Goal")
    plt.xlabel("Goal")
    plt.ylabel("Total Calories")
    plt.tight_layout()
    plt.show()


# Этот модуль строит графики с помощью `matplotlib` на основе результатов аналитики из `src.core.analytics`.

# ### Импорты

# ```python
# import matplotlib.pyplot as plt
# from src.core.analytics import calories_by_meal_type, calories_by_goal
# ```

# - `matplotlib.pyplot` используется для рисования диаграмм.
# - Импортируются две функции, которые возвращают агрегированные данные:
#   - `calories_by_meal_type(df)` — калории по типам приёма пищи
#   - `calories_by_goal(df)` — калории по целям

# ### Функции

# #### `plot_calories_by_meal_type(df)`

# - Берёт данные из `calories_by_meal_type(df)`
# - Создаёт фигуру размера `8x4`
# - Рисует столбчатую диаграмму:
#   - `x` — тип приёма пищи
#   - `y` — суммарные калории
# - Устанавливает заголовок и подписи осей
# - Выравнивает элементы на графике `tight_layout()`
# - Показывает график через `plt.show()`

# #### `plot_calories_by_goal(df)`

# - Берёт данные из `calories_by_goal(df)`
# - Создаёт такую же столбчатую диаграмму, но по целям:
#   - `x` — цель
#   - `y` — суммарные калории
# - Также задаёт заголовок, подписи и показывает график

# ### Итог

# Модуль не вычисляет сам значения, он только визуализирует агрегированные данные:
# - один график по типу приёма пищи
# - другой график по цели питания