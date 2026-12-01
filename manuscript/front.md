## АНОТАЦІЯ

**Петровець І. Л. Модульна комп’ютерна система автоматизації адміністративно-технічних процесів.** Кваліфікаційна робота магістра. Спеціальність F7, освітня програма «Комп’ютерна інженерія» [30]. Київський національний університет технологій та дизайну, Київ, 2026.

Досліджено, як адаптувати спільну програмну платформу до різних процесів організації, зберігаючи централізоване керування доступом. В AdminCore незалежний пакет постачає серверну логіку, браузерний і нативний інтерфейси та визначення власної бази даних. Ядро встановлює пакети й передає дозволені виклики модулю, який володіє об’єктом. Нотатки, заявки, моніторинг обладнання та сповіщення демонструють різні способи розширення платформи.

Проаналізовано 18 функціональних експериментів. Два незалежні постачальники додали глобальні елементи до незмінних збірок оболонок. У контейнерній інсталяції чотири ролі під’єдналися до власних баз, а 24 спроби підключення до інших перевірених баз відхилено. Для однієї бізнес-події зафіксовано записи для 133 різних одержувачів. Поіменну відповідність повної множини в цьому досліді не перевіряли. Результати характеризують досліджені конфігурації та версії прототипу.

{{STATS_UA}}

Ключові слова: модульна комп’ютерна система, програмний модуль, контроль доступу, міжмодульна взаємодія, база даних, бізнес-подія.

## ABSTRACT

**Petrovets I. L. A modular computer system for the automation of administrative and technical processes.** Master’s thesis in Computer Engineering, speciality F7 [30]. Kyiv National University of Technologies and Design, Kyiv, 2026.

This study examines how organisations can adapt a common software platform to their workflows while retaining central control over access. In AdminCore, an independently installable package supplies the server logic, web and native desktop interfaces, and database definitions for a module. The kernel installs packages and routes authorised calls to the module that owns the requested object. Notes, service requests, equipment monitoring and notifications illustrate different ways to extend the platform.

The study analyses 18 functional experiments. Two independent providers added global user interface elements to unchanged shell binaries. In a container installation, four module roles connected to their own databases. All 24 attempts to connect to other databases in the test were rejected. One business event produced records for 133 distinct recipients. The test did not compare the complete expected and observed sets of usernames. These results apply to the tested configurations and releases.

{{STATS_EN}}

Keywords: modular computer system, software module, access control, inter-module communication, database, business event.
