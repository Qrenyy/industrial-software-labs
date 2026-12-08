# Лабораторная № 5 · Git и разрешение конфликта

**Кохановкий А. А. · Вариант 18 · Локализация «Запись в спортзал»**

Мини-проект содержит русский словарь интерфейса `locales/ru.json`. Нужно изменить одни и те же ключи в двух ветках, разрешить настоящий конфликт и синхронизировать историю с удалённым репозиторием.

## Ход работы

1. В основном репозитории инициализировали `main` командой `git init --initial-branch=main` и коммитом зафиксировали оглавление. Работу по локализации начали на `lab-05` от `main`. Базовый словарь закоммичен командой `git add locales/ru.json` и `git commit -m "Add baseline gym booking strings"`.
2. В `lab-05-short-copy` кнопки сократили до «Записаться» и «Отмена». В `lab-05-explicit-copy` от того же коммита выбрали «Подтвердить бронирование» и «Отменить визит». Каждую правку сохранили отдельным коммитом.
3. Вернулись на `lab-05`, приняли первую ветку через `git merge --ff-only lab-05-short-copy`. Затем `git merge --no-ff lab-05-explicit-copy` остановился на расхождении в тех же двух ключах.
4. В итоговом словаре оставили «Подтвердить запись» и «Отменить запись». В обоих действиях «запись» согласуется с заголовком. Глаголы передают две разные операции, а вторая кнопка указывает, что будет отменено.
5. Проверили JSON, добавили файл в индекс и создали merge-коммит.

  ```text
  <<<<<<< HEAD
    "booking.submit": "Записаться",
    "booking.cancel": "Отмена",
  =======
    "booking.submit": "Подтвердить бронирование",
    "booking.cancel": "Отменить визит",
  >>>>>>> lab-05-explicit-copy
  ```

```bash
python -m json.tool locales/ru.json
git add locales/ru.json
git commit -m "Resolve gym booking copy conflict"
git log --graph --oneline --all
```

## Синхронизация

```bash
git push -u origin lab-05 lab-05-short-copy lab-05-explicit-copy
git pull --ff-only origin lab-05
git ls-remote --heads origin "refs/heads/lab-05*"
```

Команда `git show --remerge-diff lab-05^{/Resolve}` на современном Git показывает, как из конфликтующих строк получился итоговый текст. Команда `git log --merges --oneline lab-05` находит merge-коммит.
