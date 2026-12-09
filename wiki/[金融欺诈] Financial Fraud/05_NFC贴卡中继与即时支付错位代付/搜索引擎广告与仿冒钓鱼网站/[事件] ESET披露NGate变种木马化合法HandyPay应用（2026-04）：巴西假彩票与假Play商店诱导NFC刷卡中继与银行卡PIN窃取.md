# [事件] ESET披露NGate变种木马化合法HandyPay应用（2026-04）：巴西假彩票与假Play商店诱导NFC刷卡中继与银行卡PIN窃取

* **攻击类型**：移动金融木马 · 木马化合法 NFC 中继应用 + 银行卡 PIN 窃取与 NFC 近场刷卡中继
* **活跃时间与地区**：2025 年 11 月（分发域名首见于 2025-11-08，C2 首见于 2025-11-09）持续至 2026 年 4 月披露时仍活跃 · 主要针对巴西 Android 用户（C2 日志中确认 4 台受害设备均位于巴西）
* **涉事软件与样本**：
  * **被木马化的合法应用**：`HandyPay`（2021 年起上架 Google Play 的合法 NFC 中继应用；恶意篡改版本从未上架官方 Google Play）
  * **伪装载体与样本**：
    * 仿冒巴西里约热内卢州立彩票机构 Loterj 旗下 `Rio de Prêmios`：`Rio_de_Prêmios_Pagamento.apk`（SHA-1：`94AF94CA818697E1D99123F69965B11EAD9F010C`，检出名 `Android/Spy.NGate.CB`）
    * 仿冒 Google Play 的假卡片保护应用 `Proteção Cartão`：`PROTECAO_CARTAO.apk`（SHA-1：`48A0DE6A43FC6E49318AD6873EA63FE325200DBC`，检出名 `Android/Spy.NGate.CC`；SHA-1：`A4F793539480677241EF312150E9C02E324C0AA2`，检出名 `Android/Spy.NGate.CB`）
  * **涉诈与 C2 基础设施**：分发域名 `protecaocartao[.]online`（IP `104.21.91[.]170`，Cloudflare, Inc.）；PIN 回传 C2 兼分发服务器 `108.165.230[.]223`（托管商 KAUA REIS DA SILVA / BattleHost）；样本内硬编码 2 个攻击者接收邮箱用于路由 HandyPay NFC 数据；WhatsApp 头像仿冒巴西国有银行 `Caixa Econômica Federal`
  * **权限需求**：`HandyPay` 原生不申请危险权限，仅请求设为默认 NFC 支付应用（`default payment app`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假彩票站与假 Google Play 站接触引流

* **行为序列与强迫交互**：
  1. 同一威胁团伙在相同域名 `protecaocartao[.]online` 上托管两条分发入口，针对巴西 Android 用户开展诱骗。
  2. **路径 A（假彩票网站）**：受害者进入仿冒 `Rio de Prêmios` 的网页参与刮刮乐游戏，脚本固定判定刮出三个匹配图标并显示“中奖” `R$20,000`；页面提示点击兑奖按钮，自动拉起合法 WhatsApp 并预填草稿发往预设号码，该账号使用 `Caixa Econômica Federal` 银行徽标作为头像，随后向受害者推送伪装为 `Rio_de_Prêmios_Pagamento.apk` 的安装包。
  3. **路径 B（假 Google Play 页面）**：受害者被引导至高仿 Google Play 网页，页面推销名为 `Proteção Cartão`（卡片保护）的应用并诱导点击下载。
* **真实诱骗原话 / 界面文案**：

> **【假彩票站领奖按钮文案】**
> * `"Redeem my prize now"`（ESET 对葡萄牙语按钮的机器直译：立即兑换我的奖金）
>
> **【假彩票站中奖界面金额】**
> * 显示中奖金额 `R$20,000`，并引导跳转 WhatsApp 联系冒充 `Caixa Econômica Federal` 的账号领奖。

![阶段 1 实景（报告原图）：2025年1月至2026年2月NGate攻击全球地理分布图（ESET Figure 1）](../../../assets/report_screenshots/p1_perm/www-eset-com-fa45b39cf9_74f1fb6a.png)

#### 阶段 2：浏览器侧载与“允许安装未知应用”放行

* **行为序列与强迫交互**：
  1. 因木马化 `HandyPay` 从未上架官方 Google Play，受害者点击网页下载按钮后，Android 系统自动拦截安装并弹出风险提示，要求授权浏览器安装未知来源应用。
  2. 受害者在引导下点击弹窗中的“设置（Settings）”，开启“允许来自此来源的应用（Allow from this source）”，返回下载页面完成侧载安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方具体引导话术（系统侧触发 Android 原生 `"Allow from this source"` 放行提示）。

#### 阶段 3：应用内伪装引导与收集银行卡 PIN

* **行为序列与强迫交互**：
  1. 应用启动后，沿用官方 `HandyPay` 原生逻辑弹出请求，要求设为设备默认 NFC 支付应用（注：ESET 分析指出恶意代码在受害机上转发 NFC 数据并不真正需要此开关，仅攻击者接收端需要，且该应用不申请其他权限以降低警觉）。
  2. 随后恶意界面通过植入的文本框要求受害者输入其银行卡 PIN 码。
  3. 界面进一步提示受害者在开启手机 NFC 功能后，将实体银行卡贴近智能手机背面进行读卡操作。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 界面提示受害者在应用内输入银行卡 PIN 码，并将实体支付卡贴近开启了 NFC 的手机背面。

#### 阶段 4：PIN 码 HTTP 外传与 NFC 实时中继套现

* **行为序列与强迫交互**：
  1. 受害者输入的银行卡 PIN 码不经 HandyPay 基础设施，直接通过恶意代码经 HTTP 协议外传至攻击者专用 C2 服务器 `108.165.230[.]223`（连同 IP 地址与时间戳一同记录）。
  2. 受害者贴卡瞬间，恶意应用滥用 `HandyPay` 原有 NFC 转发机制，将读取到的加密卡片 NFC 数据通过网络定向路由至代码内硬编码的攻击者邮箱所绑定的操控端设备。
  3. 位于 ATM 或非接触式 POS 机前的团伙成员利用接收到的中继卡片数据结合窃取的 PIN 码完成无卡取现与未授权刷卡消费。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **合法工具木马化动机**：相比 Telegram 上月费约 400 美元的 `NFU Pay` 与约 500 美元的 `TX-NFC` 等 NFC 欺诈 MaaS 套件，攻击者选择直接反编译篡改合法应用 `HandyPay`（其官网个人端“捐赠”订阅仅 €9.99/月，读卡端免费），且原生零危险权限申请大幅降低了端侧疑点。
* **疑似生成式 AI 辅助编写痕迹**：ESET 在恶意注入的 PIN 码外传代码调试日志中发现大量生成式 AI（LLM）输出风格的表情符号（emoji），判断攻击者借助 GenAI 生成或修改了木马化代码，降低了无深厚技术背景团伙的制马门槛。
* **双通道分离外传**：NFC 卡片 APDU 数据借用 `HandyPay` 官方通道流向硬编码的攻击者绑定邮箱账户；而银行卡 PIN 码由植入模块独立通过 HTTP 上报至 `108.165.230[.]223`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New NGate variant hides in a trojanized NFC payment app - ESET](https://www.eset.com/blog/en/research/new-ngate-variant-hides-in-a-trojanized-nfc-payment-app)
