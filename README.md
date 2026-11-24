# Пуш COMFY — Codex skill

Скілл `comfy-push` створює та редагує Пуша COMFY, предмети з помаранчевим пушевим матеріалом і персонажів серії COMFY TEAM за прямими PNG-референсами.

## Встановлення

Для нового встановлення клонуйте цей репозиторій у папку скіллів Codex:

```bash
git clone https://github.com/balabantcev/comfy-push.git "${CODEX_HOME:-$HOME/.codex}/skills/comfy-push"
```

Або завантажте ZIP із Releases і розпакуйте папку `comfy-push` до `${CODEX_HOME:-$HOME/.codex}/skills/`. Якщо скілл уже є, спочатку збережіть власні зміни. Для доступу до приватного репозиторію потрібна авторизація GitHub.

## Використання

```text
$comfy-push зроби пушевий бокал пива
$comfy-push створи Пуша, який махає рукою, на прозорому фоні
```

Потрібне середовище Codex із вбудованим `image_gen`. Для технічної перевірки PNG скриптом `scripts/check_png.py` потрібен Python 3 і Pillow.

## Що всередині

- [SKILL.md](SKILL.md) — правила форми, матеріалу, генерації та перевірки.
- [Карта референсів](references/REFERENCE_MAP.md) — ролі зображень і статус джерел.
- [Шаблони промптів](references/PROMPTS.md) — персонажі, предмети, композиції та редагування.
- [COMFY TEAM](references/COMFY_TEAM.md) — образи й правила спортивної серії.
- [Логотип](references/LOGO.md) — застосування знака за PNG-джерелом.
- `references/images/` — 13 оригінальних PNG-референсів.
- [Маніфест зображень](references/images-manifest.json) — походження, розміри й SHA-256.
- [check_png.py](scripts/check_png.py) — розмір, alpha і SHA-256 згенерованих PNG.
- `agents/openai.yaml` — метадані скілла для Codex.

Усі потрібні для генерації референси включені в пакет. Шляхи до файлів усередині скілла відносні; історичні шляхи в маніфесті описують походження зображень.

## Перевірка PNG

```bash
python3 scripts/check_png.py --require-transparency /path/to/result.png
```

Для непрозорої композиції приберіть `--require-transparency`. Скрипт не оцінює форму персонажа, логотип або відповідність ворсу.
