# 🛒 AliExpress Affiliate API Tool

<p align="center">
  <strong>
    <a href="#-中文">🇨🇳 中文</a> ｜
    <a href="#-english">🇬🇧 English</a> ｜
    <a href="#-日本語">🇯🇵 日本語</a> ｜
    <a href="#-한국어">🇰🇷 한국어</a> ｜
    <a href="#-español">🇪🇸 Español</a> ｜
    <a href="#-français">🇫🇷 Français</a>
  </strong>
</p>

---

# 🇨🇳 中文

## 速卖通联盟 API 工具

一个简单易用的速卖通联盟推广 API 工具，基于 Python 编写。可以搜索商品、获取商品详情、生成联盟推广链接、查看热门商品等。

### ✨ 功能

- 🔍 **搜索商品** - 根据关键词搜索速卖通商品
- 📋 **商品详情** - 获取指定商品的详细信息
- 🔗 **联盟链接** - 将普通链接转为你的推广链接（别人通过你的链接购买，你赚佣金）
- 🔥 **热门商品** - 获取当前热卖商品
- 📂 **商品分类** - 浏览所有商品分类

### 📖 完整教程（编程小白版）

#### 第一部分：申请 API 密钥

在写代码之前，你需要先申请"通行证"（API 密钥）。

**步骤 1：注册速卖通账号**
1. 访问 https://www.aliexpress.com/
2. 点击右上角注册，用邮箱创建账号

**步骤 2：加入联盟推广计划**
1. 访问 https://portals.aliexpress.com/
2. 用速卖通账号登录，填写推广信息
3. 提交申请，等待审核
4. 通过后记下你的 **Tracking ID**

**步骤 3：申请开发者权限**
1. 访问 https://openservice.aliexpress.com/
2. 登录并完成验证、填写信息
3. 提交申请，等待 1-2 个工作日

**步骤 4：创建应用获取密钥**
1. 审核通过后登录开放平台
2. 进入 "App Management" → "Create App"
3. 选择 "Affiliate API"，填写信息并提交
4. 记下你的 **App Key** 和 **App Secret**

> ⚠️ App Key 和 App Secret 是你的密钥，不要泄露！

#### 第二部分：安装运行环境（Windows）

**步骤 5：安装 Python**
1. 访问 https://www.python.org/downloads/ 下载 Python
2. 安装时**一定要勾选 "Add Python to PATH"**
3. 验证：按 `Win + R` → 输入 `cmd` → 输入 `python --version`

**步骤 6：安装 Git**
1. 访问 https://git-scm.com/downloads/win 下载安装
2. 验证：命令提示符中输入 `git --version`

**步骤 7：下载并配置项目**
```bash
cd Desktop
git clone https://github.com/你的用户名/aliexpress-affiliate-python.git
cd aliexpress-affiliate-python
pip install -r requirements.txt
```

**步骤 8：配置密钥**

复制 `config.py.example` 为 `config.py`，填入你的密钥：
```python
APP_KEY = "你的App Key"
APP_SECRET = "你的App Secret"
TRACKING_ID = "你的Tracking ID"
```

#### 第三部分：运行程序

```bash
python main.py
```

你会看到交互式菜单，输入数字选择功能即可。也可以运行示例：
```bash
python examples/quick_start.py
python examples/hot_products.py
python examples/categories.py
```

#### 第四部分：上传到 GitHub

1. 在 https://github.com/ 注册账号
2. 创建新仓库（名称：`aliexpress-affiliate-python`）
3. 在命令提示符中执行：
```bash
git init
git add .
git commit -m "初始版本：速卖通联盟API工具"
git remote add origin https://github.com/你的用户名/aliexpress-affiliate-python.git
git branch -M main
git push -u origin main
```

### 📁 项目结构

```
aliexpress-affiliate-python/
├── main.py              # 主程序（交互式菜单）
├── config.py            # API 密钥配置（不要上传！）
├── config.py.example    # 配置模板
├── requirements.txt     # 依赖库
├── .gitignore           # Git 忽略规则
├── LICENSE              # MIT 协议
├── README.md            # 说明文档
└── examples/            # 示例代码
    ├── quick_start.py   # 快速入门
    ├── hot_products.py  # 热门商品
    └── categories.py    # 分类浏览
```

### 🔧 常见问题

| 问题 | 解决方案 |
|------|----------|
| `pip install` 报错 | 尝试 `python -m pip install -r requirements.txt` |
| ModuleNotFoundError | 重新运行 `pip install python-aliexpress-api --upgrade` |
| API 返回错误 | 检查 config.py 密钥是否正确 |
| 搜不到商品 | 换关键词或用英文搜索 |

### 📚 相关链接

- [速卖通联盟入口](https://portals.aliexpress.com/)
- [速卖通开放平台](https://openservice.aliexpress.com/)
- [python-aliexpress-api 库](https://github.com/sergioteula/python-aliexpress-api)
- [Python 下载](https://www.python.org/downloads/)
- [Git 下载](https://git-scm.com/downloads)

---

<p align="right"><a href="#-aliexpress-affiliate-api-tool">⬆ 回到顶部</a></p>

---

# 🇬🇧 English

## AliExpress Affiliate API Tool

A simple and easy-to-use AliExpress affiliate API tool written in Python. Search products, get product details, generate affiliate links, view hot products, and more.

### ✨ Features

- 🔍 **Search Products** - Search AliExpress products by keywords
- 📋 **Product Details** - Get detailed info for specific products
- 🔗 **Affiliate Links** - Convert regular links into your affiliate links (earn commission when others buy through your links)
- 🔥 **Hot Products** - Get current best-selling products
- 📂 **Categories** - Browse all product categories

### 📖 Complete Guide (Beginner Friendly)

#### Part 1: Get Your API Keys

**Step 1: Create an AliExpress account**
1. Go to https://www.aliexpress.com/ and sign up

**Step 2: Join the Affiliate Program**
1. Go to https://portals.aliexpress.com/
2. Log in and fill in your promotion details
3. After approval, note your **Tracking ID**

**Step 3: Apply for Developer Access**
1. Go to https://openservice.aliexpress.com/
2. Log in, complete verification, and submit your application
3. Wait 1-2 business days for approval

**Step 4: Create an App and Get Keys**
1. After approval, go to "App Management" → "Create App"
2. Select "Affiliate API", fill in details
3. Note your **App Key** and **App Secret**

> ⚠️ Keep your App Key and App Secret private!

#### Part 2: Set Up Your Environment (Windows)

**Step 5: Install Python**
1. Download from https://www.python.org/downloads/
2. **Check "Add Python to PATH"** during installation
3. Verify: Open CMD → type `python --version`

**Step 6: Install Git**
1. Download from https://git-scm.com/downloads/win
2. Verify: Open CMD → type `git --version`

**Step 7: Download and Set Up**
```bash
cd Desktop
git clone https://github.com/YOUR_USERNAME/aliexpress-affiliate-python.git
cd aliexpress-affiliate-python
pip install -r requirements.txt
```

**Step 8: Configure Your Keys**

Copy `config.py.example` to `config.py` and fill in your keys:
```python
APP_KEY = "your_app_key"
APP_SECRET = "your_app_secret"
TRACKING_ID = "your_tracking_id"
```

#### Part 3: Run the Program

```bash
python main.py
```

You'll see an interactive menu. Enter a number to choose a function. Or run examples:
```bash
python examples/quick_start.py
python examples/hot_products.py
python examples/categories.py
```

#### Part 4: Upload to GitHub

1. Sign up at https://github.com/
2. Create a new repository named `aliexpress-affiliate-python`
3. Run in CMD:
```bash
git init
git add .
git commit -m "Initial version: AliExpress Affiliate API Tool"
git remote add origin https://github.com/YOUR_USERNAME/aliexpress-affiliate-python.git
git branch -M main
git push -u origin main
```

### 📁 Project Structure

```
aliexpress-affiliate-python/
├── main.py              # Main program (interactive menu)
├── config.py            # API key config (DO NOT upload!)
├── config.py.example    # Config template
├── requirements.txt     # Dependencies
├── .gitignore           # Git ignore rules
├── LICENSE              # MIT License
├── README.md            # Documentation
└── examples/            # Example scripts
    ├── quick_start.py   # Quick start
    ├── hot_products.py  # Hot products
    └── categories.py    # Categories
```

### 🔧 FAQ

| Problem | Solution |
|---------|----------|
| `pip install` fails | Try `python -m pip install -r requirements.txt` |
| ModuleNotFoundError | Run `pip install python-aliexpress-api --upgrade` |
| API errors | Check your keys in config.py |
| No results | Try different or English keywords |

---

<p align="right"><a href="#-aliexpress-affiliate-api-tool">⬆ Back to top</a></p>

---

# 🇯🇵 日本語

## AliExpress アフィリエイト API ツール

Python で書かれたシンプルで使いやすい AliExpress アフィリエイト API ツールです。商品検索、商品詳細の取得、アフィリエイトリンクの生成、人気商品の閲覧などが可能です。

### ✨ 機能

- 🔍 **商品検索** - キーワードで AliExpress の商品を検索
- 📋 **商品詳細** - 指定した商品の詳細情報を取得
- 🔗 **アフィリエイトリンク** - 通常のリンクをアフィリエイトリンクに変換（あなたのリンク経由で購入されるとコミッションを獲得）
- 🔥 **人気商品** - 現在の売れ筋商品を取得
- 📂 **カテゴリ** - 全商品カテゴリを閲覧

### 📖 完全ガイド（初心者向け）

#### パート1：APIキーの取得

**ステップ1：AliExpress アカウント作成**
1. https://www.aliexpress.com/ にアクセスしてアカウントを作成

**ステップ2：アフィリエイトプログラムに参加**
1. https://portals.aliexpress.com/ にアクセス
2. ログインし、プロモーション情報を入力して申請
3. 承認後、**Tracking ID** をメモ

**ステップ3：デベロッパーアクセスの申請**
1. https://openservice.aliexpress.com/ にアクセス
2. ログインし、本人確認を完了して申請
3. 承認まで1〜2営業日お待ちください

**ステップ4：アプリ作成とキー取得**
1. 承認後、「App Management」→「Create App」
2. 「Affiliate API」を選択し、情報を入力
3. **App Key** と **App Secret** をメモ

> ⚠️ App Key と App Secret は秘密にしてください！

#### パート2：環境構築（Windows）

**ステップ5：Python のインストール**
1. https://www.python.org/downloads/ からダウンロード
2. インストール時に **「Add Python to PATH」にチェック**
3. 確認：コマンドプロンプトで `python --version` を入力

**ステップ6：Git のインストール**
1. https://git-scm.com/downloads/win からダウンロード
2. 確認：コマンドプロンプトで `git --version` を入力

**ステップ7：プロジェクトのダウンロードとセットアップ**
```bash
cd Desktop
git clone https://github.com/YOUR_USERNAME/aliexpress-affiliate-python.git
cd aliexpress-affiliate-python
pip install -r requirements.txt
```

**ステップ8：キーの設定**

`config.py.example` を `config.py` にコピーし、キーを入力：
```python
APP_KEY = "あなたのApp Key"
APP_SECRET = "あなたのApp Secret"
TRACKING_ID = "あなたのTracking ID"
```

#### パート3：プログラムの実行

```bash
python main.py
```

対話式メニューが表示されます。番号を入力して機能を選択してください。サンプルの実行：
```bash
python examples/quick_start.py
python examples/hot_products.py
python examples/categories.py
```

#### パート4：GitHub へのアップロード

1. https://github.com/ でアカウント作成
2. `aliexpress-affiliate-python` という名前でリポジトリを作成
3. コマンドプロンプトで実行：
```bash
git init
git add .
git commit -m "初期バージョン：AliExpress アフィリエイトAPIツール"
git remote add origin https://github.com/YOUR_USERNAME/aliexpress-affiliate-python.git
git branch -M main
git push -u origin main
```

### 🔧 よくある質問

| 問題 | 解決方法 |
|------|----------|
| `pip install` が失敗する | `python -m pip install -r requirements.txt` を試す |
| ModuleNotFoundError | `pip install python-aliexpress-api --upgrade` を実行 |
| APIエラー | config.py のキーが正しいか確認 |
| 検索結果が出ない | 別のキーワードや英語で検索 |

---

<p align="right"><a href="#-aliexpress-affiliate-api-tool">⬆ トップに戻る</a></p>

---

# 🇰🇷 한국어

## AliExpress 제휴 API 도구

Python으로 작성된 간단하고 사용하기 쉬운 AliExpress 제휴 마케팅 API 도구입니다. 상품 검색, 상품 상세 정보 조회, 제휴 링크 생성, 인기 상품 조회 등이 가능합니다.

### ✨ 기능

- 🔍 **상품 검색** - 키워드로 AliExpress 상품 검색
- 📋 **상품 상세** - 특정 상품의 상세 정보 조회
- 🔗 **제휴 링크** - 일반 링크를 제휴 링크로 변환 (다른 사람이 링크를 통해 구매하면 수수료 획득)
- 🔥 **인기 상품** - 현재 베스트셀러 상품 조회
- 📂 **카테고리** - 전체 상품 카테고리 탐색

### 📖 완전 가이드 (초보자용)

#### 파트 1: API 키 발급

**1단계: AliExpress 계정 생성**
1. https://www.aliexpress.com/ 에서 회원가입

**2단계: 제휴 프로그램 가입**
1. https://portals.aliexpress.com/ 에 접속
2. 로그인 후 프로모션 정보를 입력하고 신청
3. 승인 후 **Tracking ID**를 메모

**3단계: 개발자 접근 권한 신청**
1. https://openservice.aliexpress.com/ 에 접속
2. 로그인하고 본인 인증 후 신청서 제출
3. 승인까지 1~2 영업일 소요

**4단계: 앱 생성 및 키 발급**
1. 승인 후 "App Management" → "Create App"
2. "Affiliate API" 선택, 정보 입력
3. **App Key**와 **App Secret**을 메모

> ⚠️ App Key와 App Secret은 비밀로 유지하세요!

#### 파트 2: 환경 설정 (Windows)

**5단계: Python 설치**
1. https://www.python.org/downloads/ 에서 다운로드
2. 설치 시 **"Add Python to PATH" 체크 필수**
3. 확인: 명령 프롬프트에서 `python --version` 입력

**6단계: Git 설치**
1. https://git-scm.com/downloads/win 에서 다운로드
2. 확인: 명령 프롬프트에서 `git --version` 입력

**7단계: 프로젝트 다운로드 및 설정**
```bash
cd Desktop
git clone https://github.com/YOUR_USERNAME/aliexpress-affiliate-python.git
cd aliexpress-affiliate-python
pip install -r requirements.txt
```

**8단계: 키 설정**

`config.py.example`을 `config.py`로 복사하고 키를 입력:
```python
APP_KEY = "발급받은 App Key"
APP_SECRET = "발급받은 App Secret"
TRACKING_ID = "발급받은 Tracking ID"
```

#### 파트 3: 프로그램 실행

```bash
python main.py
```

대화형 메뉴가 표시됩니다. 번호를 입력하여 기능을 선택하세요. 예제 실행:
```bash
python examples/quick_start.py
python examples/hot_products.py
python examples/categories.py
```

#### 파트 4: GitHub에 업로드

1. https://github.com/ 에서 계정 생성
2. `aliexpress-affiliate-python` 이름으로 저장소 생성
3. 명령 프롬프트에서 실행:
```bash
git init
git add .
git commit -m "초기 버전: AliExpress 제휴 API 도구"
git remote add origin https://github.com/YOUR_USERNAME/aliexpress-affiliate-python.git
git branch -M main
git push -u origin main
```

### 🔧 자주 묻는 질문

| 문제 | 해결 방법 |
|------|-----------|
| `pip install` 실패 | `python -m pip install -r requirements.txt` 시도 |
| ModuleNotFoundError | `pip install python-aliexpress-api --upgrade` 실행 |
| API 오류 | config.py의 키가 올바른지 확인 |
| 검색 결과 없음 | 다른 키워드나 영어로 검색 |

---

<p align="right"><a href="#-aliexpress-affiliate-api-tool">⬆ 맨 위로</a></p>

---

# 🇪🇸 Español

## Herramienta API de Afiliados de AliExpress

Una herramienta sencilla y fácil de usar para la API de afiliados de AliExpress, escrita en Python. Permite buscar productos, obtener detalles, generar enlaces de afiliado, ver productos populares y más.

### ✨ Características

- 🔍 **Buscar productos** - Buscar productos en AliExpress por palabras clave
- 📋 **Detalles del producto** - Obtener información detallada de productos específicos
- 🔗 **Enlaces de afiliado** - Convertir enlaces normales en tus enlaces de afiliado (ganas comisión cuando otros compran a través de tu enlace)
- 🔥 **Productos populares** - Obtener los productos más vendidos
- 📂 **Categorías** - Explorar todas las categorías de productos

### 📖 Guía completa (para principiantes)

#### Parte 1: Obtener las claves API

**Paso 1: Crear una cuenta de AliExpress**
1. Ve a https://www.aliexpress.com/ y regístrate

**Paso 2: Unirse al programa de afiliados**
1. Ve a https://portals.aliexpress.com/
2. Inicia sesión y completa la información de promoción
3. Tras la aprobación, anota tu **Tracking ID**

**Paso 3: Solicitar acceso de desarrollador**
1. Ve a https://openservice.aliexpress.com/
2. Inicia sesión, completa la verificación y envía la solicitud
3. Espera 1-2 días hábiles para la aprobación

**Paso 4: Crear una aplicación y obtener las claves**
1. Después de la aprobación, ve a "App Management" → "Create App"
2. Selecciona "Affiliate API" y completa la información
3. Anota tu **App Key** y **App Secret**

> ⚠️ ¡Mantén tu App Key y App Secret en privado!

#### Parte 2: Configurar el entorno (Windows)

**Paso 5: Instalar Python**
1. Descarga desde https://www.python.org/downloads/
2. **Marca "Add Python to PATH"** durante la instalación
3. Verifica: Abre CMD → escribe `python --version`

**Paso 6: Instalar Git**
1. Descarga desde https://git-scm.com/downloads/win
2. Verifica: Abre CMD → escribe `git --version`

**Paso 7: Descargar y configurar**
```bash
cd Desktop
git clone https://github.com/TU_USUARIO/aliexpress-affiliate-python.git
cd aliexpress-affiliate-python
pip install -r requirements.txt
```

**Paso 8: Configurar las claves**

Copia `config.py.example` como `config.py` e introduce tus claves:
```python
APP_KEY = "tu_app_key"
APP_SECRET = "tu_app_secret"
TRACKING_ID = "tu_tracking_id"
```

#### Parte 3: Ejecutar el programa

```bash
python main.py
```

Verás un menú interactivo. Introduce un número para elegir una función. O ejecuta ejemplos:
```bash
python examples/quick_start.py
python examples/hot_products.py
python examples/categories.py
```

#### Parte 4: Subir a GitHub

1. Crea una cuenta en https://github.com/
2. Crea un repositorio llamado `aliexpress-affiliate-python`
3. Ejecuta en CMD:
```bash
git init
git add .
git commit -m "Versión inicial: Herramienta API de Afiliados AliExpress"
git remote add origin https://github.com/TU_USUARIO/aliexpress-affiliate-python.git
git branch -M main
git push -u origin main
```

### 🔧 Preguntas frecuentes

| Problema | Solución |
|----------|----------|
| Falla `pip install` | Prueba `python -m pip install -r requirements.txt` |
| ModuleNotFoundError | Ejecuta `pip install python-aliexpress-api --upgrade` |
| Errores de API | Verifica las claves en config.py |
| Sin resultados | Prueba con otras palabras clave o en inglés |

---

<p align="right"><a href="#-aliexpress-affiliate-api-tool">⬆ Volver arriba</a></p>

---

# 🇫🇷 Français

## Outil API d'Affiliation AliExpress

Un outil simple et facile à utiliser pour l'API d'affiliation AliExpress, écrit en Python. Recherchez des produits, obtenez des détails, générez des liens d'affiliation, consultez les produits populaires, et plus encore.

### ✨ Fonctionnalités

- 🔍 **Recherche de produits** - Rechercher des produits AliExpress par mots-clés
- 📋 **Détails du produit** - Obtenir des informations détaillées sur des produits spécifiques
- 🔗 **Liens d'affiliation** - Convertir des liens normaux en liens d'affiliation (vous gagnez une commission lorsque d'autres achètent via votre lien)
- 🔥 **Produits populaires** - Obtenir les meilleures ventes actuelles
- 📂 **Catégories** - Parcourir toutes les catégories de produits

### 📖 Guide complet (pour débutants)

#### Partie 1 : Obtenir les clés API

**Étape 1 : Créer un compte AliExpress**
1. Allez sur https://www.aliexpress.com/ et inscrivez-vous

**Étape 2 : Rejoindre le programme d'affiliation**
1. Allez sur https://portals.aliexpress.com/
2. Connectez-vous et remplissez les informations de promotion
3. Après approbation, notez votre **Tracking ID**

**Étape 3 : Demander l'accès développeur**
1. Allez sur https://openservice.aliexpress.com/
2. Connectez-vous, complétez la vérification et soumettez votre demande
3. Attendez 1 à 2 jours ouvrables pour l'approbation

**Étape 4 : Créer une application et obtenir les clés**
1. Après approbation, allez dans "App Management" → "Create App"
2. Sélectionnez "Affiliate API" et remplissez les informations
3. Notez votre **App Key** et **App Secret**

> ⚠️ Gardez votre App Key et App Secret confidentiels !

#### Partie 2 : Configurer l'environnement (Windows)

**Étape 5 : Installer Python**
1. Téléchargez depuis https://www.python.org/downloads/
2. **Cochez "Add Python to PATH"** lors de l'installation
3. Vérifiez : Ouvrez CMD → tapez `python --version`

**Étape 6 : Installer Git**
1. Téléchargez depuis https://git-scm.com/downloads/win
2. Vérifiez : Ouvrez CMD → tapez `git --version`

**Étape 7 : Télécharger et configurer**
```bash
cd Desktop
git clone https://github.com/VOTRE_NOM/aliexpress-affiliate-python.git
cd aliexpress-affiliate-python
pip install -r requirements.txt
```

**Étape 8 : Configurer les clés**

Copiez `config.py.example` en `config.py` et entrez vos clés :
```python
APP_KEY = "votre_app_key"
APP_SECRET = "votre_app_secret"
TRACKING_ID = "votre_tracking_id"
```

#### Partie 3 : Exécuter le programme

```bash
python main.py
```

Un menu interactif s'affichera. Entrez un numéro pour choisir une fonction. Ou exécutez les exemples :
```bash
python examples/quick_start.py
python examples/hot_products.py
python examples/categories.py
```

#### Partie 4 : Téléverser sur GitHub

1. Créez un compte sur https://github.com/
2. Créez un dépôt nommé `aliexpress-affiliate-python`
3. Exécutez dans CMD :
```bash
git init
git add .
git commit -m "Version initiale : Outil API Affiliation AliExpress"
git remote add origin https://github.com/VOTRE_NOM/aliexpress-affiliate-python.git
git branch -M main
git push -u origin main
```

### 🔧 Questions fréquentes

| Problème | Solution |
|----------|----------|
| `pip install` échoue | Essayez `python -m pip install -r requirements.txt` |
| ModuleNotFoundError | Exécutez `pip install python-aliexpress-api --upgrade` |
| Erreurs API | Vérifiez les clés dans config.py |
| Pas de résultats | Essayez d'autres mots-clés ou en anglais |

---

<p align="right"><a href="#-aliexpress-affiliate-api-tool">⬆ Retour en haut</a></p>

---

## 📁 Project Structure / 项目结构

```
aliexpress-affiliate-python/
├── main.py              # Main program / 主程序
├── config.py            # API keys (DO NOT upload! / 不要上传！)
├── config.py.example    # Config template / 配置模板
├── requirements.txt     # Dependencies / 依赖库
├── .gitignore           # Git ignore rules / Git忽略规则
├── LICENSE              # MIT License / MIT协议
├── README.md            # This file / 本文件
└── examples/            # Examples / 示例代码
    ├── quick_start.py   # Quick start / 快速入门
    ├── hot_products.py  # Hot products / 热门商品
    └── categories.py    # Categories / 分类浏览
```

## ⚠️ Security / 安全提醒

- **Never** upload `config.py` with real keys to GitHub
- **永远不要**把含有真实密钥的 `config.py` 上传到 GitHub
- **決して**本物のキーが含まれた `config.py` を GitHub にアップロードしないでください
- **절대** 실제 키가 포함된 `config.py`를 GitHub에 업로드하지 마세요
- **Nunca** subas `config.py` con claves reales a GitHub
- **Ne jamais** téléverser `config.py` avec de vraies clés sur GitHub

## 📄 License / 许可证

MIT License - Free to use, modify and distribute.

## 📚 Links / 相关链接

- [AliExpress Affiliate Portal](https://portals.aliexpress.com/)
- [AliExpress Open Platform](https://openservice.aliexpress.com/)
- [python-aliexpress-api](https://github.com/sergioteula/python-aliexpress-api)
- [Python Download](https://www.python.org/downloads/)
- [Git Download](https://git-scm.com/downloads)
