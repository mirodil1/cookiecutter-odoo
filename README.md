# Odoo Cookiecutter Template 🚀

A robust, flexible Odoo project generation template using Cookiecutter. This template automatically creates an Odoo directory structure and sets up configurations, Docker environments, and fetches the Odoo framework seamlessly.

[🇺🇸 English](#-english) | [🇷🇺 Русский](#-русский) | [🇺🇿 O'zbekcha](#-ozbekcha)

---

## 🇺🇸 English

### 1. Generating a Project (Linux, Windows, macOS)
To use this template to generate a new project, ensure you have Python and Cookiecutter installed on your machine.

* **macOS:** `brew install cookiecutter`
* **Linux:** `sudo apt-get install cookiecutter` or `pip install cookiecutter`
* **Windows:** `pip install cookiecutter`

Generate the project by running:
```bash
cookiecutter https://github.com/USERNAME/cookiecutter-odoo.git
```
*Cookiecutter will prompt you for your project details (name, version, etc.) and generate the complete structure properly in your current folder.*

### 2. Deploying the Generated Project
Once the project is generated, Cookiecutter's hooks will automatically pull the Odoo Community/Enterprise repositories and initialize a brand-new git repository inside your new project folder.

To push your freshly generated project into production or CI/CD:
```bash
cd your_generated_project
git add .
git commit -m "Initial commit for generated project"
git remote add origin https://github.com/USERNAME/my-new-odoo-project.git
git push -u origin main
```

*(Note: Sensitive configurations like `prod.conf` are securely ignored in `.gitignore`)*

---

## 🇷🇺 Русский

### 1. Создание проекта (Linux, Windows, macOS)
Чтобы сгенерировать новый проект из этого шаблона, убедитесь, что у вас установлены Python и Cookiecutter.

* **macOS:** `brew install cookiecutter`
* **Linux:** `sudo apt-get install cookiecutter` или `pip install cookiecutter`
* **Windows:** `pip install cookiecutter`

Создайте проект с помощью команды:
```bash
cookiecutter https://github.com/USERNAME/cookiecutter-odoo.git
```
*Cookiecutter задаст вам вопросы о проекте (имя, версия и т.д.) и сгенерирует готовую структуру в вашей текущей папке.*

### 2. Публикация сгенерированного проекта
После того как проект будет создан, хуки автоматически скачают исходники Odoo (и Enterprise) и инициализируют пустой Git-репозиторий в новой папке проекта.

Чтобы отправить созданный проект на сервер (в CI/CD или remote):
```bash
cd your_generated_project
git add .
git commit -m "Initial commit for generated project"
git remote add origin https://github.com/USERNAME/my-new-odoo-project.git
git push -u origin main
```
*(Конфигурации для production, например `prod.conf`, надежно скрыты через `.gitignore`)*

---

## 🇺🇿 O'zbekcha

### 1. Shablonni ishlatish (Loyiha yaratish)
Ushbu shablondan foydalanib yangi loyiha yaratishlari uchun barcha qatnashchilarda Cookiecutter o'rnatilgan bo'lishi kerak. Barcha OS larda ishlaydi:

* **macOS:** `brew install cookiecutter`
* **Linux:** `sudo apt-get install cookiecutter` yoki `pip install cookiecutter`
* **Windows:** `pip install cookiecutter`

Loyiha yaratish:
```bash
cookiecutter https://github.com/USERNAME/cookiecutter-odoo.git
```
*Terminal ichida sizdan loyiha haqida savollar so'raladi va to'liq loyiha tayyor holatda papkangizda barcha xavfsizlik sozlamalari bilan yaratiladi.*

### 2. Yaratilgan yangi loyihani remote'ga chiqarish (Deploy)
Shablon orqali yangi loyiha yaratilganda (`post_gen_project.py` orqali) Odoo ning eng kerakli fayllari avtomatik tushadi va Git repozitoriyasi yangitdan ishga tushadi.

Loyihani serveringiz yoki Github/Gitlab yordamida yuborish uchun:
```bash
cd yaratilgan_loyiha_nomi
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/USERNAME/yangi-loyiham-odoo.git
git push -u origin main
```
*(Diqqat: maxfiy konfiguratsiya fayllari `prod.conf` kabi narsalar shablon `.gitignore` ida qo'shilgan, ular xavfsiz holda uzoq repolarga yuborilmay qoladi.)*
