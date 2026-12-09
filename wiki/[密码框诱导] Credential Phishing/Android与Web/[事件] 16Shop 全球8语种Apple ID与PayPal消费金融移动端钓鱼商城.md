# [事件] 16Shop 全球8语种Apple ID与PayPal消费金融移动端钓鱼商城

* **攻击类型**：密码框诱导 · 网络钓鱼即服务（PhaaS）平台与地理自适应多语种移动端消费金融/支付凭据钓鱼
* **活跃时间与地区**：2017年11月–2023年8月（2022年主管理员在印尼落网、2023年8月国际刑警组织联合多国执法机构彻底关停平台并再抓获2名协从人员，此后其破解版套件仍在地下流传） · 覆盖全球 43 个国家和地区（以日本、美国、德国、法国、英国及印尼为主，其中日本 Amazon 用户占趋势科技检出量过半） · 累计生成逾 150,000 个钓鱼域名（后台实景面板显示 158,570 个域名、110,477,169 次点击、8,811 名注册用户、1,232 名月活运营者），波及逾 70,000 名受害者（超 7 万个账户），估算造成约 1,270 亿印尼盾（约合 800 万美元）经济损失
* **涉事软件与样本**：PhaaS 平台及地下商城 `16shop`；关联主站与管理面板域名 `16digit.shop`（2017）、`16shop.online`（2018）、`16shop.us`、`16shop.club`（2019）、`16shop.co`（2020）、`16shop.vip`、`16shop.lx-coding.in`（2021）及早期钓鱼域 `appleidnotice[.]apphelpa[.]cc`；托管服务器主要位于 DigitalOcean（`128[.]199[.]154[.]155`、`68[.]183[.]236[.]100`、`68[.]183[.]178[.]69`、`128[.]199[.]252[.]82`）及 Unified Layer（`89[.]203[.]249[.]185`）；仿冒目标品牌涵盖 Apple（Apple ID）、Amazon、PayPal、American Express（AMEX）、Cash App，并内置针对 Traveloka、Xiaomi、Etsy、Apple、Malaysia Airlines 的被盗账号校验器（Checker）；套件关键配置文件 `verify.ini`、`server.ini`；邮件群发工具 `Gammadayne`、短信短链模块（Shortlink）及 Telegram 回传 API；主嫌代号 `RNS`（`RIF Name Service` / `DevilScream`，邮箱 `root.devilscream@gmail[.]com`）与开发者 `LJ`（GitHub 账号 `lxcoding666`）；地下购买支付通道为印尼本地银行账户与比特币（Bitcoin）钱包，单套售价 60–150 美元（Amazon 60 美元、Apple/Cash App 70 美元、AMEX 150 美元）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：PhaaS 套件采购、托管部署与多渠道投递引流

* **行为序列与强迫交互**：
  1. 下游欺诈运营者登录 `16shop` 后台商城，通过比特币或印尼银行转账以 60 至 150 美元购买针对特定消费金融/科技品牌（如 Apple、Amazon、PayPal、Cash App、AMEX）的现成钓鱼套件（Scampage），无需编写代码即可修改 `server.ini` 与 `verify.ini` 启用。
  2. 运营者从数据商采购包含受害人邮箱的个人信息（PII）列表、欺诈邮件模板与 HTML 页面，并将钓鱼套件部署至以 DigitalOcean 为主的 VPS 服务器（配置 PHP 环境），借助面板内置的短链生成（Shortlink）功能构造垃圾短信短链接，或利用 `Gammadayne` 等自动发信工具配合购买/盗用的 SMTP 服务器大规模投递钓鱼邮件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 · 钓鱼邮件与短链通知诱饵】**
> * 运营者借助预制邮件模板与短信短链，向目标用户群发仿冒 Apple、Amazon、PayPal、American Express 或 Cash App 的账户安全通知、账单/订单异常或账户锁定提醒（如早期域 `appleidnotice[.]apphelpa[.]cc` 所对应的 Apple ID 通知主题），诱导受害人点击重定向链接。

![阶段 1 实景（报告原图）：16Shop 地下商城统计面板展示 1.10 亿次点击、158,570 个域名、8,811 名用户及 Cash/Amazon/Apple 套件更新动态](../../assets/report_screenshots/p2_cred/www-group-ib-com-9e5fd91b3b_45e3b520.png)

![阶段 1 实景（报告原图）：16Shop 套件购买面板显示 Apple Scam 定价 70 美元、Bitcoin 支付及 Shortlink/Checker 功能菜单](../../assets/report_screenshots/p2_cred/www-group-ib-com-9e5fd91b3b_445b0197.png)

#### 阶段 2：地理自适应 8 语种渲染与安全检测规避

* **行为序列与强迫交互**：
  1. 受害人点击钓鱼链接访问落地页时，套件首先触发反机器人（Anti-bot，识别并拦截安全厂商相关 IP）、反沙箱（Anti-sandbox）及访问地理围栏（Geolocation Restriction）检查。
  2. 通过校验后，套件依据受害人设备地理位置与 IP 归属，读取 `verify.ini` 中预加载的本地化模板，自动在 **8 种语言**（覆盖英语及日本、中国、法国、西班牙、马来西亚、德国、泰国、荷兰等非英语国家/地区语言）间动态切换并渲染适配移动端屏幕的高仿品牌登录页面。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 · 本地化多语种验证页提示】**
> * 套件按受害人所在国家自动加载对应母语的预置提示文案，以“账户安全核验”或“恢复账户访问”为界面主题，引导用户在高仿移动端页面中执行下一步身份认证。

#### 阶段 3：多步表单采集账号凭据、PII、银行账户与 3D Secure/VBV 支付信息

* **行为序列与强迫交互**：
  1. 受害人首先在高仿 Apple ID、Amazon、PayPal、Cash App 或 AMEX 登录框中输入目标平台用户名与登录密码。
  2. 登录提交后，页面进一步引导进入多步个人信息与支付卡验证流程，依次强制采集受害人的真实姓名、身份证件号（ID card）、电话号码、完整信用卡卡号（以及针对美国用户的银行账户信息）。
  3. 针对发卡行安全校验环节，套件还内置专门页面伪造 **Verified By Visa（VBV）** 与 **信用卡 3D Secure（3DS）** 验证表单，诱使受害人完整提交发卡行核验凭据。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 · 多步身份与支付卡核验表单】**
> * 钓鱼页面模拟品牌官方账户核验与卡片安全认证流程（包括 VBV 与 3DS 验证环节），要求受害人逐项补全用户名、密码、身份证件、电话号码、信用卡号及美国银行账户等敏感资料以解除所谓限制。

#### 阶段 4：Telegram/邮件回传、账号校验与卡号变现

* **行为序列与强迫交互**：
  1. 受害人提交全部凭据与个人隐私资料后，钓鱼套件通过电子邮件、服务端日志文件或 **Telegram API** 实时将窃取数据回传给运营者，同时支持运营者在管理面板监控各波次攻击的受害者数量与地理分布统计。
  2. 运营者使用套件自带的账号校验器（Checker，支持批量检测 Traveloka、Xiaomi、Etsy、Apple、Malaysia Airlines 等账号有效性）筛选可用高价值账号。
  3. 窃取的完整信用卡四要素、3DS/VBV 信息及银行账户随后被直接用于盗刷，或在地下盗卡黑市（Carding shops）转卖变现（收款主要采用加密货币或现金）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心配置与架构特征**：
  * **本地化与环境配置**：套件核心目录包含 `verify.ini`（预置 8 语种钓鱼提示消息与目标品牌校验配置）及 `server.ini`（控制面板授权密钥与服务端连接参数），仅需修改配置文件即可跨 VPS 快速复用。
  * **服务端检测对抗**：PHP 后端集成安全厂商 IP 黑名单过滤（Anti-bot）、沙箱运行环境检测（Anti-sandbox）以及基于访问者地理位置的访问控制与语种分发逻辑，在拦截分析爬虫的同时提升受害人本地化信任度。
  * **多模块集成生态**：后台管理面板除提供 `Scampage` 生成器外，还原生集成 `Shortlink`（短信短链生成）、`Checker`（7 项多平台被盗账号存活性检测）以及 `Free Tools` 模块，并支持与 Telegram Bot API 无缝对接实现窃密回传。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Phishing Store Shutdown (16shop) - Group-IB](https://www.group-ib.com/top-investigations/phishing-store-shutdown)
  * [Revisiting 16shop Phishing Kit - Trend Micro](https://www.trendmicro.com/ja_jp/research/23/i/revisiting-16shop-phishing-kit-trend-interpol-partnership.html)
