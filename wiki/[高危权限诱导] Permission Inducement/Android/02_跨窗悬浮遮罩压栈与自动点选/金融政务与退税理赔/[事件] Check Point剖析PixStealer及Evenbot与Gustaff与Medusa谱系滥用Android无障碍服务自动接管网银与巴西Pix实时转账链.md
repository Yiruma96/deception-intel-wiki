# [事件] Check Point剖析PixStealer及Evenbot与Gustaff与Medusa谱系滥用Android无障碍服务自动接管网银与巴西Pix实时转账链

* **攻击类型**：Android 银行木马（Banking Trojan）/ 滥用无障碍服务（Android Accessibility Service, AAS）与遮罩覆盖层实施实时端侧转账欺诈
* **活跃时间与地区**：2021 年 4 月（早期未知巴西银行木马变种首获关注）至 2021 年 9 月 29 日（Check Point Research 发布深度剖析报告） · 巴西（针对巴西央行于 2020 年 11 月推出的 Pix 即时支付系统及巴西本地银行应用；背景显示 Pix 当时日均交易超 4,000 万笔、周交易总额达 47 亿美元） · 原文未披露具体受害人数及单案涉案金额。
* **涉事软件与样本**：
  * **恶意家族与谱系**：`PixStealer`（内部应用名称 `Pag Cashback 1.4`）、同源增强变种 `MalRhino`（集成 Mozilla Rhino JavaScript 引擎动态执行 C&C 下发宏脚本）；报告将此类滥用无障碍服务手法归入与 `Evenbot`、`Gustaff`、`Medusa` 相同的威胁谱系（其中 RhinoJS 用法曾见于 2016 年 `Xbot` 银行木马）。
  * **伪装应用与包名**：仿冒 `PagBank` 返现服务（`com.pagcashback.beta`、`com.pagback.beta`）、仿冒巴西 Inter 银行 `iToken` 应用（`com.gnservice.beta`）；注册的无障碍服务类名为 `com.gservice.autobot.Acessibilidade`。
  * **分发平台**：Google Play 官方商店。
  * **受影响目标应用**：`PixStealer` 专门针对巴西 `PagBank`；`MalRhino` 定向检测 6 款巴西银行应用，包括 `Inter bank`（`br.com.intermidium`）、`NuBank`（`com.nu.production`）、`Next`（`br.com.bradesco.next`）、`Santander`（`com.santander.app`）、`UOL PagBank`（`br.com.uol.ps.myaccount`）及 `Banco original`（`br.com.original.bank`）。
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`（Android 无障碍服务）、系统悬浮窗/覆盖层（Overlay）。
  * **样本 SHA-256 哈希**：
    * `28e8170485bbee78e1a54aae6a955e64fe299978cbb908da60e8663c794fd195`（PixStealer / `com.pagcashback.beta`）
    * `c0585b792c0a9b8ef99b2b31edb28c5dac23f0c9eb47a0b800de848a9ab4b06c`（PixStealer / `com.pagback.beta`）
    * `8b4f064895f8fac9a5f25a900ff964828e481d5df2a2c2e08e17231138e3e902`（PixStealer / `com.gnservice.beta`）
    * `2990f396c120b33c492d02e771c9f1968239147acec13afc9f500acae271aa11`（MalRhino / `com.gnservice.beta`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方商店伪装金融返现/安全令牌上架引流

* **行为序列与强迫交互**：
  1. 攻击者在 Google Play 商店投放伪装成巴西 `PagBank` 官方返现服务的恶意应用 `Pag Cashback 1.4`（`PixStealer` 变种，包名 `com.pagcashback.beta` / `com.pagback.beta`）。该样本采用极简主义设计，无 C&C 通信且仅申请极少权限，以规避安全检测并留驻官方商店。
  2. 同一家族的升级变种 `MalRhino` 则伪装为巴西 Inter 银行的 `iToken` 验证应用（包名 `com.gnservice.beta`），同样上架至 Google Play 商店诱导目标银行客户下载安装。
* **真实诱骗原话 / 界面文案**：

> **【PixStealer 主界面背景提示文案（葡萄牙语，来自报告截图）】**
> * `"Serviço de CashBack para clientes Pag ."`（为 Pag 客户提供的返现服务。）

#### 阶段 2：借“启用功能”弹窗强迫引导开启 Android 无障碍服务

* **行为序列与强迫交互**：
  1. 受害者启动 `Pag Cashback` 后，应用立即弹出提示对话框，以“激活服务才能启用对应返现功能”为由，给出逐步导航路径，诱导用户点击 `CONTINUAR` 进入系统无障碍设置。
  2. 在系统无障碍服务开启页面，恶意服务 `com.gservice.autobot.Acessibilidade` 将自身描述伪装为“移动应用 Web 管理服务（版本 1.0.4.2）”，引导受害者打开顶部 `Use service` 开关。
  3. 在 `MalRhino` 变种中，应用则弹窗直接要求用户激活“由 Inter Digital Development 开发的 iToken 无障碍服务”以继续使用。
* **真实诱骗原话 / 界面文案**：

> **【PixStealer 弹窗与系统设置诱导文案（葡萄牙语，来自报告截图）】**
> * `"Ative o serviço para ativar suas respectivas funções"`（激活该服务以启用其对应功能）
> * `"Para utilizar os serviços de acessibilidade -> Acessibilidade -> Downloads -> Pag Cashback"`（要使用无障碍服务 -> 无障碍 -> 下载项 -> Pag Cashback）
> * 底部提示条：`"Ative o serviço da acessibilidade do aplicativo para ativar suas respectivas funções."`（激活应用的无障碍服务以启用其对应功能。）
> * 系统设置页详情：`"Serviço de interação via acessibilidade do aplicativo Pag Cashback. Serviço de Gerenciamento Web - Para aplicativos móveis Versão: 1.0.4.2 Clique no botão acima para ativa-lo."`（Pag Cashback 应用的无障碍交互服务。移动应用 Web 管理服务 版本：1.0.4.2 点击上方按钮以激活。）
>
> **【MalRhino 弹窗诱导文案（英文原文披露）】**
> * `"To continue, activate accessibility service from the iToken developed by Inter Digital Development"`（要继续使用，请激活由 Inter Digital Development 开发的 iToken 无障碍服务）

![阶段 2 实景（报告原图）：PixStealer 弹出无障碍开启引导框并跳转系统设置诱导开启 Use service 开关](../../../../assets/report_screenshots/p1_perm/research-checkpoint-com-297b1c83b7_400b45cf.png)

#### 阶段 3：诱导用户亲手打开已核验网银 App 以绕过银行活体风控

* **行为序列与强迫交互**：
  1. 由于 `PagBank` 对每台设备发起 Pix 转账设置了严格身份核验（双因素凭据与短信验证 + 账户归属证件上传 + 相机自拍经银行人工审核），仅窃取账号密码或劫持 SIM 卡无法盗刷资金。
  2. PixStealer 在取得无障碍权限后并不主动拉起银行 App，以规避触发异常启动告警；而是弹出文本消息呼吁用户主动打开 `PagBank` 应用进行“同步”。受害者随后亲手打开正版 `PagBank` 并输入登录凭据进入已验证会话。
  3. 在 `MalRhino` 变种中，木马在获权后会收集已安装应用列表连同设备信息上传至 C&C 服务器，主动拉起银行应用，并尝试从 `NuBank` 应用中提取用户 PIN 码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 获得无障碍服务权限后，PixStealer 向受害者显示文本消息，要求其打开 `PagBank` 应用以执行同步操作（"shows a text message with a call to open the PagBank application for synchronization"）。

#### 阶段 4：同步覆盖层遮挡下的无障碍自动 Pix 全额转账

* **行为序列与强迫交互**：
  1. 受害者登录 `PagBank` 后，PixStealer 通过无障碍服务自动点击账户余额旁的“眼睛（显示）”图标揭示余额数值，并将读取到的余额保存至本地 `SharedPreferences` 的 `"valor"` 键中。
  2. 木马随即在屏幕最前端弹出伪造覆盖层（Overlay），提示正在“同步您的访问权限”并要求切勿关闭屏幕，以此彻底遮挡后台真实界面操作。
  3. 在遮罩掩护下，PixStealer 经无障碍服务在 `PagBank` 内自动搜索并点击 `Transfer`（转账）按钮，查找 `"Informe o valor da transf"`（输入转账金额）文本框并填入 `SharedPreferences` 中存储的全部余额 `"valor"`，随后定位 `CPF/CNPJ` 收款方字段并自动写入攻击者控制的巴西纳税人识别号（`CPF`），在受害者已通过身份核验的真实设备上直接完成不可逆的 Pix 全额盗刷转账。
  4. 在 `MalRhino` 变种中，木马一旦监测到支持的银行应用处于前台，即向 C&C 请求对应包名的 JavaScript 宏脚本，通过内置 Rhino 引擎在目标应用内动态执行伪造 PIN 弹窗、点击、手势和文本注入等远控操作。
* **真实诱骗原话 / 界面文案**：

> **【PixStealer 伪造同步遮罩界面文案（英文原文披露）】**
> * `"Synchronizing your access… Do not turn off your mobile screen"`（正在同步您的访问权限……请勿关闭您的手机屏幕）

![阶段 4 实景（报告原图）：PagBank 首页界面，PixStealer 借无障碍点击右侧眼睛图标揭示并读取账户全部余额](../../../../assets/report_screenshots/p1_perm/research-checkpoint-com-297b1c83b7_51192bda.png)

---

### 真实样本静态逆向与代码对抗特征

* **极简无 C&C 架构与 Pix 自动化填单逻辑**：
  * PixStealer 注册的无障碍服务名为 `com.gservice.autobot.Acessibilidade`；其刻意不连接 C&C 服务器、不盗取银行账密、仅申请最小权限，专职在用户自行登录 `PagBank` 后通过无障碍读取余额存入 `SharedPreferences["valor"]`，并依次检索 `"Transfer"`、`"Informe o valor da transf"` 与 `CPF/CNPJ` 节点执行全额转账，借此绕过银行的证件/自拍设备核验并在早期保持极低安全软件检出率。
* **目标银行包名 MD5 哈希比对隐藏特征（MalRhino）**：
  * 为防止在代码中明文暴露针对银行的包名字符串，MalRhino 对当前前台运行应用的包名计算 MD5 校验和后与内置清单比对（报告 Table 1）：
    * `Inter bank`（`br.com.intermidium`）：`2ef536239b84195e099013cfda06d3dd`
    * `NuBank`（`com.nu.production`）：`678212691ab75ea925633512d9e3b5f4`
    * `Next`（`br.com.bradesco.next`）：`d74e8b32e9d704633bd69581a15f55de`
    * `Santander`（`com.santander.app`）：`38737771e1ddab60c062cd0be323e89b`
    * `UOL PagBank`（`br.com.uol.ps.myaccount`）：`5b3deb74ec783b05645b3fff5d56667d`
    * `Banco original`（`br.com.original.bank`）：`64679e8af5f494db86fb7b7312e79ba9`
* **Mozilla RhinoJS 动态无障碍宏执行引擎（MalRhino）**：
  * MalRhino 引入开源 `rhino-android` 库（全 Java 实现的 JavaScript 引擎并桥接 Java API），当识别到前台运行目标银行时调用 `GetMacroForPackage` 向 C&C 请求对应 JS 宏代码并即时执行。
  * 其 `AccessibilityService` 类中包含一系列未从原生 Java 代码调用的辅助方法（涵盖弹出伪造 PIN 请求窗口、点击控件、模拟手势、输入文本等），专供 C&C 下发的 JavaScript 代码通过无障碍服务远程调用。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [PixStealer: a new wave of Android banking Trojans abusing Accessibility Services - Check Point Research](https://research.checkpoint.com/2021/pixstealer-a-new-wave-of-android-banking-trojans-abusing-accessibility-services)
* 本地真实样本总库归档（SHA-256 `28e8170485bbee78e1a54aae6a955e64fe299978cbb908da60e8663c794fd195`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/PixStealer_28e8170485bbee78e1a54aae6a955e64fe299978cbb908da60e8663c794fd195.zip`；静态特征：BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW
