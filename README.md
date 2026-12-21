# Panah Group · портал агента

Статический сайт (GitHub Pages): витрина для агентов застройщика Panah Group (Panah Construction, Северный Кипр) — Aventus Residence (Искеле), Sparda Villas (Йенибоазичи), Magnolia Residence (Искеле) и Centra Residence (Фамагуста). Подбор юнитов, интерактивный генплан Aventus с наличием по блокам, калькулятор рассрочки и расходов покупателя, КП в PDF (с логотипом Panah или под брендом агентства), отправка в WhatsApp. Пять языков: русский, английский, турецкий, польский, немецкий. Стиль: публичная страница «Бордо и золото» (#570D18, #B08D5C), кабинет агента с боковым меню; Cormorant Garamond + Manrope.

- `data.js` собирается скриптом `build/build_data.py` из `build/data.tpl.js` (тексты, генпланы с координатами блоков) и `build/units.json` (юниты из прайс-листов застройщика; `build/make_units.py` читает расшифровку прайс-листов из папки `src/`, которая не попадает в репозиторий).
- `app.js` — интерфейс, `pdf.js` — КП на canvas, `style.css` — стили, `i18n.js` + `i18n/dict.js` — переводы.
- `backend/` — сервер на Google Таблице и Apps Script (аккаунты агентов, КП, статусы юнитов, админка). Инструкция: `backend/SETUP.md`.
- `tests/` — проверки на Playwright с локальной копией сервера (`tests/mock/server.js`).
