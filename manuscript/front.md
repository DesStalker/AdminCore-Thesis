## АНОТАЦІЯ

Петровець І. Л. Модульна комп’ютерна система автоматизації адміністративно-технічних процесів. Кваліфікаційна робота магістра за спеціальністю F7 «Комп’ютерна інженерія». Київський національний університет технологій та дизайну, Київ, 2026.

Досліджено побудову розширюваної системи для технічної служби організації. Запропоновано архітектуру AdminCore, у якій один пакет поєднує серверну логіку, браузерний і нативний клієнтські компоненти та визначення власної бази даних. Ядро контролює встановлення пакета, допуск до його дій і виклики оприлюднених можливостей. Логіка обробки заявок, обліку стану принтерів та адресації сповіщень належить окремим модулям.

У першому розділі визначено вимоги технічної служби та зіставлено варіанти архітектури. У другому обґрунтовано контракти компонентів, структури даних і механізми відновлення. У третьому описано реалізацію і проаналізовано 18 задокументованих функціональних експериментів. Незалежний пакет розширив уже зібрані оболонки. У контейнерному випробуванні чотири модульні ролі успішно під’єдналися до власних баз, 24 спроби доступу до інших баз було відхилено. В окремому сценарії одна подія досягла всіх 133 дозволених одержувачів. Обмін із принтерами досліджено на контрольованому IPP-стенді та за допомогою симуляції.

Ключові слова: модульна комп’ютерна система, програмний модуль, контроль доступу, база даних, бізнес-подія, моніторинг принтерів.

## ABSTRACT

Petrovets I. L. A modular computer system for the automation of administrative and technical processes. Master’s qualification thesis in F7 Computer Engineering. Kyiv National University of Technologies and Design, Kyiv, 2026.

This work investigates how a technical support service can extend a shared platform while retaining ownership of its data and operations. In AdminCore, a package supplies server logic, independent web and native desktop components, and the definition of a module-specific database. The kernel controls package installation, authorizes operations, and mediates access to published capabilities. Separate modules handle service requests, printer operating conditions, and notifications.

Chapter one derives system requirements and compares architectural options. Chapter two specifies component contracts, data boundaries, and recovery mechanisms. Chapter three describes the implementation and analyses 18 documented functional experiments. An independent package extended the existing client shells without rebuilding them. In a container deployment test, four module roles connected to their respective databases and all 24 attempts to connect to other tested databases were rejected. A separate experiment delivered one event to all 133 eligible recipients. Printer communication was evaluated with a controlled IPP endpoint and a software simulator. The results establish functional behaviour under the documented test conditions.

Keywords: modular computer system, software module, access control, database, business event, printer monitoring.
