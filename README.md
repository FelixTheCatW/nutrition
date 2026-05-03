# Advanced Student Example Project — Nutrition Analytics

## Project idea
This is a more advanced example project on the topic of nutrition.

It is stronger than the first basic учебный mini-project because it includes:
- a larger dataset
- simple analytics
- filtering by goal and meal type
- text reports
- matplotlib charts
- menu-driven launch

## What the project does
- Загружает данные о питательной ценности из CSV-файла
- рассчитывает общее количество приемов пищи и общее количество калорий
- рассчитывает среднее количество калорий
- отображает калории по типу приема пищи
- отображает калории в зависимости от целевого показателя питания
- находит лучшие продукты по калориям
- фильтрует данные по целевому показателю и типу приема пищи
- создает текстовый отчет
- строит диаграммы

## Install
```bash
python -m venv .venv

source .venv/Scripts/activate
# Windows PowerShell
.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

## Run
```bash
python -m src.cli.app
```
