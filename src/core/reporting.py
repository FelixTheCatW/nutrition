from src.core.analytics import (
    total_meals,
    total_calories,
    average_calories,
    calories_by_meal_type,
    calories_by_goal,
    top_products_by_calories,
)

def build_text_report(df):
    lines = []
    lines.append("=== NUTRITION ANALYTICS REPORT ===")
    lines.append(f"Total meals: {total_meals(df)}")
    lines.append(f"Total calories: {total_calories(df)}")
    lines.append(f"Average calories per meal: {average_calories(df)}")
    lines.append("")
    lines.append("Calories by meal type:")
    for _, row in calories_by_meal_type(df).iterrows():
        lines.append(f"- {row['meal_type']}: {round(row['total_calories'], 2)}")
    lines.append("")
    lines.append("Calories by goal:")
    for _, row in calories_by_goal(df).iterrows():
        lines.append(f"- {row['goal']}: {round(row['total_calories'], 2)}")
    lines.append("")
    lines.append("Top products by calories:")
    for _, row in top_products_by_calories(df, 5).iterrows():
        lines.append(f"- {row['product']}: {round(row['total_calories'], 2)}")
    return "\n".join(lines)

# Этот файл строит текстовый отчет по данным о питании на основе функций из `src.core.analytics`.

# ### Импорт

# ```python
# from src.core.analytics import (
#     total_meals,
#     total_calories,
#     average_calories,
#     calories_by_meal_type,
#     calories_by_goal,
#     top_products_by_calories,
# )
# ```

# Импортируются шесть функций из модуля `src.core.analytics`. Они вычисляют:
# - общее количество приёмов пищи,
# - общие калории,
# - средние калории на приём пищи,
# - калории по типам приёмов пищи,
# - калории по цели (например, похудение/поддержание),
# - топ продуктов по калориям.

# ### Функция `build_text_report(df)`

# ```python
# def build_text_report(df):
# ```

# Принимает один аргумент `df` — скорее всего `pandas.DataFrame` с данными о питании.

# #### Что она делает

# 1. Создаёт пустой список строк `lines`.
# 2. Добавляет заголовок отчёта.
# 3. Добавляет строки с агрегированными значениями:
#    - `Total meals`
#    - `Total calories`
#    - `Average calories per meal`
# 4. Добавляет секцию `Calories by meal type` и проходит по результату `calories_by_meal_type(df)`:
#    - для каждой строки добавляет строку `- meal_type: total_calories`
# 5. Добавляет секцию `Calories by goal` и проходит по результату `calories_by_goal(df)`:
#    - добавляет строку `- goal: total_calories`
# 6. Добавляет секцию `Top products by calories` и проходит по результату `top_products_by_calories(df, 5)`:
#    - берёт топ-5 продуктов и добавляет строку `- product: total_calories`
# 7. Возвращает весь отчёт как единый текст, соединённый символами перехода строки.

# #### Формат вывода

# В результате `build_text_report(df)` возвращает строку вида:

# ```
# === NUTRITION ANALYTICS REPORT ===
# Total meals: 123
# Total calories: 4567
# Average calories per meal: 37.12

# Calories by meal type:
# - Breakfast: 1234.56
# - Lunch: 2345.67

# Calories by goal:
# - Lose weight: 2000.00
# - Maintain: 2567.00

# Top products by calories:
# - Chicken: 345.00
# - Rice: 290.00
# ...
# ```

# ### Итог

# Этот модуль не считает сам данные, а собирает и форматирует результаты из аналитики в читаемый текстовый отчёт.

# `for _, row in calories_by_meal_type(df).iterrows():`

# - `calories_by_meal_type(df)` возвращает `DataFrame`.
# - `.iterrows()` перебирает строки этого `DataFrame`, возвращая пару `(index, row)`.
# - `_` получает индекс строки, но он не нужен, поэтому его игнорируют.
# - `row` получает данные текущей строки (как `Series`).

# То есть цикл проходит по каждой строке результата и работает только с самой строкой `row`.
### Что делает эта строка

# ```python
# for _, row in calories_by_meal_type(df).iterrows():
#     lines.append(f"- {row['meal_type']}: {round(row['total_calories'], 2)}")
# `for _, row in ...` — это распаковка кортежа из итератора.

# - В выражении `for x, y in iterable:` каждый элемент `iterable` должен быть парой.
# - `_, row` значит: взять первую часть пары в переменную `_`, вторую — в `row`.
# - По соглашению `_` используется, когда значение не нужно.

# То есть здесь цикл получает пару `(index, row)`, но использует только `row`, а `index` игнорирует.
# ```

# - `calories_by_meal_type(df)` возвращает `DataFrame`, где каждая строка содержит:
#   - `meal_type` — тип приёма пищи
#   - `total_calories` — суммарные калории для этого типа

# - `.iterrows()` проходит по строкам этого `DataFrame`:
#   - для каждой строки он возвращает кортеж `(index, row)`
#   - `index` — номер/метка строки
#   - `row` — сама строка как `Series`

# - `for _, row in ...`:
#   - `_` означает: индекс нам не нужен, только данные строки
#   - `row` — текущая строка

# - Внутри цикла:
#   - `row['meal_type']` берёт значение типа еды
#   - `row['total_calories']` берёт суммарные калории
#   - `round(..., 2)` округляет калории до 2 знаков после запятой
#   - `lines.append(...)` добавляет строку вида `- Breakfast: 123.45` в список отчёта

# ### Итог

# Этот фрагмент формирует список строк отчёта для каждого типа приёма пищи, например:

# ```
# - Breakfast: 345.67
# - Lunch: 560.00
# ```