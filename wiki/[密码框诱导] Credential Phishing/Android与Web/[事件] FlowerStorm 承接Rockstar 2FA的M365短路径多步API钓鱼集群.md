# [事件] FlowerStorm 承接Rockstar 2FA的M365短路径多步API钓鱼集群

* **攻击类型**：密码框诱导 / 中间人代理钓鱼（AitM PhaaS，Microsoft 365 凭据与会话 Cookie 窃取、设备代码钓鱼交叠）
* **活跃时间与地区**：2024-10 – 2026-08（承接 2024 年末停摆的 Rockstar 2FA 生态；Darktrace 披露真实入侵案例发生于 2025-03） · 面向全球企业 Microsoft 365 租户 · 2024 年域名以 `.com`（64.3%）、`.ru`（31.1%）、`.su`（2.7%）为主；2025 年 `.com.de`（35.5%）与 `.it.com`（10.4%）合计超 45%，其余为 `.ru`（16.2%）、`.com`（14.4%）、`.cfd`（8%）、`.de`（6.1%）、其他（9.4%）；2026 年（截至 8 月）`.de` 占比达 79.7%，`.com` 占 9.7%，`.com.de` 占 3.4%，`workers.dev` 占 1.7%，其他占 5.5%
* **涉事软件与样本**：伪装平台为 Microsoft 365（以及部分关联的 Office365 Shell WCSS-Client、Microsoft PowerApps 异常登录与 Azure Active Directory `O365AdminPortal` 提权操作）；钓鱼即服务集群为 FlowerStorm（关联前代 Rockstar 2FA / DadSec、ODx，后台面板品牌 `SCGX02` / `Quantum Panel v4.0 by @SCGX02`，并与 `Kali365` 设备代码钓鱼基础设施/面板 JS 存在交叠）；代表性域名与 URL 包括 `trusteddigitalbase[.]de`、`sharpbranding[.]de`、`operationalefficiencyhub[.]de`、`partscon[.]chaptersofpeace[.]de/Za7BY/`（2026-08-27）、`mircosoftteam[.]retentionreliably[.]de/RIXkP/`（2026-06-29）、`mutlispefrance[.]efficiencyworks[.]de/VcqTD/`（2026-03-23）、`kgo-gmbh.motoshopsyamaha[.]com/j5rVL/` 与 `lvr0dtxic5.motoshopsyamaha[.]com/l/TZNUl-xDH50`（2026-05）、`link[.]renewed[.]com[.]de/npL3y/`（2025-09-12）、`microsofstlive[.]fare[.]com[.]de/JmJfd/`（2025-08-30）、`cloud1access99801[.]wtycpeyybp[.]ru/GxeQK/`（2025-01-21）、`corehotelsandresorts[.]fedappconstruction[.]com/TGb6v/`（2024-12-19）、`datasphere[.]pl/GjpBv/`（2024-07-31），以及关联面板域名 `scgx02[.]org`、`kali365[.]xyz`、`mainscgx02[.]com`、`letsrockscgx02[.]net`、`tokenscgx02[.]com`、`tokenscgx02[.]net`；关联攻击源 IP 为 `69.49.230[.]198`；原始报告未披露单包二进制哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（短路径词拼接域名投递与设备代码交叠）

* **行为序列与强迫交互**：
  1. 2024 年 10 月 FlowerStorm 首次被安全研究机构命名，在原 PhaaS 平台 Rockstar 2FA（被认为源自 DadSec 迭代）于 2024 年末突然蛰伏后迅速承接其市场，并与 ODx 及 2026 年出现的 `SCGX02` 运营面板共用相同底层工具链。
  2. 投放链接采用高度规律的 5 位大小写混合字母数字短路径（如 `/4ap74/`、`/KACn8/`、`/UwYcv/`、`/haOuo/`、`/2jBHO/`、`/GR1eF/`），后端基础设施自 2024 年 6 月起开始部分依托 Cloudflare 服务（如 `pages[.]dev` 与 `workers.dev`）。
  3. 域名结构随时间持续演进：2024 年主要使用 `.com` 与 `.ru`；2025 年大量转向 CentralNic 注册局下的国家二级域（`.com.de` 与 `.it.com`）；2026 年通过词拼接域名生成算法（将 2 至 4 个英文词典单词拼接）批量注册 `.de` 域名（如 `trusteddigitalbase[.]de`、`sharpbranding[.]de`、`operationalefficiencyhub[.]de`），并在子域名中嵌入仿冒目标品牌词（如 `mircosoftteam`、`microsofstlive`）。
  4. 2026 年 4 月起，Push Security 观测到 FlowerStorm 与 `Kali365` 框架在基础设施层面出现交叠：同一域名（如 2026 年 5 月的 `motoshopsyamaha[.]com`）同时承载 FlowerStorm AitM 钓鱼短路径（`/j5rVL/`）与 Kali365 设备代码钓鱼路径（`/l/TZNUl-xDH50`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（钓鱼页面 HTML 标题与仿冒主题）】**
> * 钓鱼页面在 HTML `<title>` 中采用植物主题命名（如 `"Sprout"`、`"Blossom"`，以区别于前代 Rockstar 2FA 的汽车主题），子域名常拼写仿冒微软服务名称（如 `mircosoftteam`、`microsofstlive`），并内嵌虚假安全提示诱导企业用户点击进入核验登录。

#### 阶段 2：人机验证拦截（Cloudflare Turnstile 与自研假验证码关卡）

* **行为序列与强迫交互**：
  1. 受害者访问 5 位短路径 URL 后，并不会立即看到登录框，而是首先进入旨在过滤自动化扫描与安全爬虫的反分析关卡。
  2. 2024 年至 2026 年中，FlowerStorm 沿用 Rockstar 2FA 模式，主要部署 Cloudflare Turnstile 验证组件执行人机校验。
  3. 自 2026 年夏季起，攻击套件出现明显迁移，在多条线路上将 Cloudflare Turnstile 替换为自研伪造验证码（Custom Fake CAPTCHA）界面，要求受害者主动点击 `"I am human"` 复选框完成交互后，才放行加载下一阶段的凭据采集页。
* **真实诱骗原话 / 界面文案**：

> **【Cloudflare Turnstile 验证关卡界面文案】**
> * `"Verifying..."`（正在验证……）
> * `"Security verification in process."`（安全验证正在进行中。）
>
> **【2026 年夏季启用的自研伪造 CAPTCHA 界面文案】**
> * `"Security Verification"`（安全验证）
> * `"Click the checkbox to verify you are human"`（点击复选框以验证您是人类）
> * `"I am human"`（我是人类）

![阶段 2 实景（报告原图）：FlowerStorm 使用 Cloudflare Turnstile 的反自动化验证拦截页面](../../assets/report_screenshots/p2_cred/pushsecurity-com-d95c8f6827_94c0df8e.png)

![阶段 2 实景（报告原图）：FlowerStorm 自 2026 年中起使用的自研假 CAPTCHA 人机校验弹窗](../../assets/report_screenshots/p2_cred/pushsecurity-com-d95c8f6827_32a2d7b6.png)

#### 阶段 3：端内交互与凭据输入（多步 PHP API 握手与租户品牌动态拉取）

* **行为序列与强迫交互**：
  1. 受害者通过人机验证关卡后，页面加载高仿 Microsoft 365 登录序列，前端与后端 PHP 接口（早期固定为 `/google.php` 或 `next.php`，后续文件名随每次构建随机化）建立多步 POST 通信。
  2. 第一步：前端自动向后端发送 `do=user-check` 完成初始握手。
  3. 第二步：受害者输入企业邮箱或通过链接预带账号后，前端提交 `do=check&email=<email>`；后端实时校验目标邮箱的有效性，并返回账户类型与目标企业租户的品牌元素（Tenant Branding），前端随即动态渲染出与受害者所属企业一致的官方 Logo 与登录背景。
  4. 第三步：受害者在高仿租户品牌界面中输入密码，前端将密码经 Base64 编码后通过 `do=login&user=<email>&pass=<base64(password)>` POST 回传至钓鱼后端服务器。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（高仿 M365 租户登录界面）】**
> * 页面完整模仿 Microsoft 365 企业登录界面并展示虚假安全提示，结合 `do=check` 返回的目标企业租户品牌视觉诱导受害者输入工作邮箱账号与密码（原始报告未公布登录表单本身的逐字截图）。

#### 阶段 4：AitM 实时 MFA 绕过、会话窃取与租户提权接管

* **行为序列与强迫交互**：
  1. 密码提交后，若目标账户启用了多因素认证（MFA），钓鱼页面弹出二次验证输入序列，将受害者输入的验证码或 MFA 响应通过 `do=verify&email=&key=&tp=&userInput=<base64(code)>` 发往后端实时中继。
  2. 前端随即周期性轮询 `do=checkVerify&token=&user=&service=&tp=&key=` 接口，直至 AitM 后端完成对真实 Microsoft 365 会话的认证并成功截获已认证的会话 Cookie（MFA authenticated cookies）。
  3. 被窃取的账号密码与 MFA 会话 Cookie 同步汇总至运营端 `"SCGX02"` 管理面板（登录后界面标题显示为 `"Quantum Panel v4.0 by @SCGX02"`），攻击者可在面板中实时监控钓鱼流量、提取凭据与会话 Cookie、生成新诱饵链接及构建钓鱼附件。
  4. **真实企业入侵实例（Darktrace 2025 年 3 月客户环境）**：在首次观测到 FlowerStorm 关联指标前约一周，受害者 SaaS 环境出现经 `Office365 Shell WCSS-Client` 与 `Microsoft PowerApps` 的异常登录；随后关联 FlowerStorm 运营基础设施的罕见源 IP `69.49.230[.]198` 成功登录该账户，并使用 `O365AdminPortal` User-Agent 在 Azure Active Directory 的 Core Directory 上发起密码重置，试图扩大权限并接管租户。
* **真实诱骗原话 / 界面文案**：

> **【攻击者运营后台 SCGX02 登录与管理界面文案（非受害者端）】**
> * `"SCGX02 PANEL"`（SCGX02 面板）
> * `"Authentication Required"`（需要身份验证）
> * `"PASSWORD"`（密码）
> * `"Authenticate"`（认证）
> * `"Quantum Panel v4.0 by @SCGX02"`（由 @SCGX02 提供的 Quantum Panel v4.0）

![阶段 4 实景（报告原图）：FlowerStorm 关联的 SCGX02 后台管理面板登录界面](../../assets/report_screenshots/p2_cred/pushsecurity-com-d95c8f6827_56ec2010.png)

---

### 真实样本静态逆向与代码对抗特征

* **多步 PHP 状态机与动态端点混淆**：早期钓鱼前端固定向 `/google.php` 或 `next.php` 提交数据，后期将 PHP 脚本文件名随机化以规避静态路径规则，但请求参数协议保持稳定序列：
  ```text
  POST /<randomized>.php
    1. do=user-check                                              # 初始握手
    2. do=check&email=<email>                                     # 校验邮箱并返回账户类型与租户品牌
    3. do=login&user=<email>&pass=<base64(password)>              # Base64 编码回传密码
    4. do=verify&email=&key=&tp=&userInput=<base64(code)>         # Base64 编码回传 MFA 验证码
    5. do=checkVerify&token=&user=&service=&tp=&key=              # 轮询确认 MFA 会话认证完成
  ```
* **HTML 结构混淆与谱系特征**：HTML 源码保留与前代 Rockstar 2FA 高度一致的骨架，包含大量随机化 HTML 注释以打乱内容哈希，同时使用 `email`、`pass` 与会话追踪令牌字段执行状态跟踪。
* **运营面板代码复用溯源**：注册于 2026 年 4 月的 `scgx02[.]org` 所托管的登录面板 JavaScript 代码与 `kali365[.]xyz` 完全一致，且源码中仍残留 `"Kali365"` 字符串引用，证实 FlowerStorm/`SCGX02` 与 Kali365 之间存在工具链复用或运营关联。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FlowerStorm phishing kit analysis - Push Security](https://pushsecurity.com/threat-intelligence/flowerstorm)
  * [From Rockstar2FA to FlowerStorm - Darktrace](https://www.darktrace.com/blog/from-rockstar2fa-to-flowerstorm-investigating-a-blooming-phishing-as-a-service-platform)
