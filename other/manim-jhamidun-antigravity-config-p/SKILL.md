---
name: "manim"
description: "Manim Community v0.20.1 (3Blue1Brown math/science/algorithm animation engine): программная генерация математических анимаций, формул LaTeX, графиков функций, нейросетей, матриц, геометрических доказательств и алгоритмических схем в MP4/MOV/GIF (1080p/4K 60fps). Триггеры: «manim», «маним», «анимация формул», «в стиле 3blue1brown», «анимируй график/матрицу/алгоритм»"
recommended_model: "claude-opus-5-5"
---


# Manim Community (`manim` v0.20.1) — Математическая и алгоритмическая анимация

Создание точных программных видео-объяснений (формулы, графы, векторы, матрицы, архитектура трансформеров, геометрические трансформации) в стиле 3Blue1Brown.

## Инфраструктура
- Бинарник: `~\AppData\Local\Programs\Python\Python313\Scripts\manim.EXE` (`Manim Community v0.20.1`)
- Рендеры по умолчанию сохраняются на `./video-jobs\manim-<slug>\` (беречь диск `C:`).

## Быстрый запуск через скрипт навыка

```powershell
# Отрендерить готовую сцену или сгенерировать демо-сцену в 1080p60 (-qh) на ./video-jobs\
python "~/.gemini/config/skills\manim\scripts\render_manim.py" --demo --quality h --out-dir "./video-jobs\manim-demo"

# Отрендерить свой скрипт сцены
python "~/.gemini/config/skills\manim\scripts\render_manim.py" --file "./video-jobs\my_scene.py" --scene "TransformerAttentionScene" --quality k
```

## Флаги качества Manim
- `-ql` (`--quality l`): 854×480 @ 15fps — быстрый черновой прогон (2–5 с).
- `-qm` (`--quality m`): 1280×720 @ 30fps — превью.
- `-qh` (`--quality h`): 1920×1080 @ 60fps — продакшен Full HD.
- `-qk` (`--quality k`): 3840×2160 @ 60fps — 4K финал.

## Правила для кириллицы и шрифтов
- Для текста на русском используй `Text("Формула внимания", font="Arial", weight=BOLD)` вместо `Tex()`, а чистые математические выражения давай в `MathTex(r"\text{Attention}(Q,K,V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V")`.
