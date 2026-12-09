# [事件] Crocodilus与SparkCat加密钱包助记词钓鱼

* **攻击类型**：密码框诱导（Android 无障碍覆盖层与恐吓型助记词伪备份诱导 / iOS 与 Android 官方商店相册 OCR 助记词窃密 / Web3 离线签名与 EIP-7702 钱包抽干）
* **活跃时间与地区**：2024 年 3 月起持续至 2026 年 · 全球（**Crocodilus** 于 2025 年 3 月 28 日披露，首批活动针对西班牙、土耳其银行及主流加密钱包；**SparkCat** 于 2025 年 2 月 7 日披露，自 2024 年 3 月起面向欧亚多国用户攻击，其中 Google Play 10 款染毒应用累计下载量超 `242,000` 次、Apple App Store 发现 `11` 款染毒应用，系首个渗入 App Store 的窃密木马；**EVM Wallet Drainers** 2024 年致损 `$4.94 亿`、受害者 `332,000` 人，2025 年致损 `$8,385 万`、受害者 `106,106` 人，2025 年单笔最高被盗 `$650 万`、`≥$100 万` 大案 11 起合计 `$2,298 万`）
* **涉事软件与样本**：
  * **Crocodilus**：伪装应用名 `Chrome`，包名 `quizzical.washbowl.calamity`，SHA-256 `c5e3edafdfda1ca0f0554802bbe32a8b09e8cc48161ed275b8fec6d74208171f`，C2 域名 `register-buzzy[.]store`；内含标签 `sybupdate`（疑似关联已知移动木马威胁行为体 `sybra` 及土耳其语开发者调试信息）；高危权限涉及 Android 无障碍服务（Accessibility Service）、设备管理器（Device Admin）及默认短信接管（Default SMS Manager）。
  * **SparkCat**：潜伏于阿联酋及印度尼西亚外卖应用 **ComeCome**、AI 聊天应用、新闻阅读器及加密钱包工具等双商店应用（Google Play 10 款 + App Store 11 款，含诱导性自研诱饵应用与疑似供应链被投毒的合法应用），内嵌基于 Google ML Kit 的端侧 OCR 模块；高危权限为手机相册访问权限（指定照片或全量相册读取）。
  * **EVM Wallet Drainers**：历年主流钱包抽干套件包括 Inferno、MS、Pink、Angel 及 2025 年新兴 Drainer；涉及钓鱼站点诱导签署 `Permit`、`Permit2`、`Approve` / `increaseApproval`、`setApprovalForAll`、`Transfer` 及 Pectra 升级后出现的 `EIP-7702` 批量委托签名。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：专有释放器侧载或官方应用商店潜伏入驻

* **行为序列与强迫交互**：
  1. **Crocodilus（Android 专有释放器侧载）**：攻击者使用专有 Dropper 绕过 Android 13+ 的受限设置（Restricted Settings）限制，将伪装为 `Chrome`（包名 `quizzical.washbowl.calamity`）的恶意负载安装至受害者设备。
  2. **SparkCat（双商店上架与诱饵/供应链渗透）**：自 2024 年 3 月起，SparkCat 通过两类载体进入 Google Play（10 款应用，下载量超 `242,000` 次）和 Apple App Store（11 款应用）以及第三方网站：一类是由同一开发者批量上架的仿冒 AI 聊天功能诱饵应用；另一类是外卖配送（如阿联酋与印尼地区的外卖应用 `ComeCome`）、新闻阅读及加密钱包工具等看似正常的应用（可能源于第三方组件供应链投毒或开发者主动植入）。
  3. **EVM Wallet Drainers（钓鱼站点引流）**：攻击者在恶意网站部署 Wallet Drainer 前端脚本，并在部分场景伴随项目方 X 账号劫持、前端投毒、伪造验证页面或恶意 Telegram 机器人进行引流，尤其在市场活跃期（如 2025 年 Q3 以太坊上涨阶段，单季损失 `$3,104 万`）高频作案。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：结合场景索取无障碍服务或相册访问权限

* **行为序列与强迫交互**：
  1. **Crocodilus**：安装完成后立即诱导受害者为恶意应用开启 **Android 无障碍服务（Accessibility Service）** 权限；获权后木马连接 C2（`register-buzzy[.]store`）拉取目标银行和加密钱包应用列表及对应覆盖层模板，并在后台持续监听前台应用启动事件。
  2. **SparkCat**：恶意模块不索取高敏感的无障碍权限，而是紧贴宿主应用核心业务流自然弹出系统相册权限申请——例如外卖应用 `ComeCome` 在用户打开「客服聊天（customer support chat）」发送图片时申请访问相册，AI 聊天应用则在启动核心传图功能时申请相册访问权限，令授权请求在交互语境中显得合情合理。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：高仿登录覆盖层、12 小时清零恐吓逼出助记词或端侧 OCR 扫图

* **行为序列与强迫交互**：
  1. **Crocodilus 银行覆盖层与密码/PIN 截获**：当受害者打开西班牙或土耳其的目标银行 App 或加密钱包 App 时，Crocodilus 瞬时弹出全屏覆盖层（如土耳其网银 `Giriş` 登录界面索要客户号/身份证号与密码，以及 `Enter your PIN` 六位数字键盘界面），截获登录凭据与应用 PIN 码。
  2. **Crocodilus 12 小时重置恐吓诱导用户自曝助记词**：针对加密钱包，当受害者在覆盖层输入钱包密码/PIN 后，Crocodilus 立即切换展示一条高危恐吓弹窗，谎称必须在 12 小时内前往设置备份钱包密钥，否则应用将被重置导致资产永久丢失。受害者受恐吓驱使，主动跳转至正版钱包应用的「设置」页面并点击显示明文助记词（Seed Phrase），Crocodilus 随即利用无障碍事件日志器（Accessibility Logger）捕获屏幕上的全部文本元素，将助记词完整回传 C2。
  3. **SparkCat 端侧静默 OCR 扫描相册**：用户只要向 SparkCat 授予特定照片或完整相册的读取权限，木马即在后台静默遍历可访问的全部照片与截图，调用内置的 **Google ML Kit** 光学字符识别模块（按设备系统语言动态下载拉丁文、韩文、中文或日文识别模型），结合从 C2 拉取的关键词规则库（如 `Mnemonic`）及助记词词序/备份码特征模式筛选出包含钱包助记词或敏感凭据的图片。
  4. **EVM Wallet Drainers 链下签名与 EIP-7702 批量诱签**：受害者在钓鱼网页连接钱包后，被诱导在钱包原生签名确认窗中签署看似无害的链下消息或高危授权交易，包括 `Permit` / `Permit2`、`Approve` / `increaseApproval`、`setApprovalForAll`、`Transfer` 以及 2025 年 Pectra 升级后兴起的 `EIP-7702` 账户抽象批量委托签名（将多笔恶意操作打包进单次签名）。
* **真实诱骗原话 / 界面文案**：

> **【Crocodilus 加密钱包重置恐吓覆盖层原话】**
> * `"Back up your wallet key in the settings within 12 hours. Otherwise, the app will be reset, and you may lose access to your wallet."`（请在 12 小时内在设置中备份您的钱包密钥。否则，应用将被重置，您可能会失去对钱包的访问权限。）
>
> **【Crocodilus 银行与钱包覆盖层界面文案】**
> * 土耳其银行登录覆盖层：`Giriş`（登录）、`Müşteri / T.C. Kimlik Numarası`（客户号 / 土耳其身份证号）、`Parola`（密码）、`Parola Al / Parolamı Unuttum`（获取密码 / 忘记密码）
> * PIN 码输入覆盖层：`Enter your PIN`（输入您的 PIN 码）

![阶段 3 实景（报告原图）：Crocodilus 针对银行应用与加密钱包弹出的高仿登录（Giriş）及 PIN 码覆盖层界面](../../../assets/report_screenshots/p2_cred/www-threatfabric-com-d3b4e5c745_af2356f8.png)

#### 阶段 4：隐藏黑屏远控盗刷、相册原图上传与多链资产清零

* **行为序列与强迫交互**：
  1. **Crocodilus 隐藏远控与双因素验证码窃取**：操作员下发 RAT 指令 `TG32XAZADG`，利用无障碍日志器枚举并抓取 **Google Authenticator** 屏幕上展示的 OTP 令牌名称与实时动态验证码；同时借助内建远控（RAT）接管设备完成欺诈转账，并在作案期间下发指令开启**全屏黑色覆盖层（Black Overlay）并静音设备**（`M55TRM321XA` / `BL03902910AA`），使受害者误以为手机黑屏待机而无法察觉后台盗刷；必要时通过默认短信接管、呼叫转移、防卸载自保护与设备管理器权限阻断清除。
  2. **SparkCat 敏感截图与识别文本外传**：SparkCat 将 OCR 命中的助记词截图连同识别出的明文内容、设备指纹信息一并上传至攻击者服务器，供后台人员直接导入钱包转移资产。
  3. **EVM Wallet Drainers 资产快速划转**：攻击者凭受害者签署的 `Permit` / `Approve` / `EIP-7702` 授权自动划空链上代币与 NFT——2025 年共造成 `$8,385 万` 损失（较 2024 年 `$4.94 亿` 下降 83%），其中 9 月一起 `Permit` 钓鱼单案盗走 `$650 万`（`stETH` 与 `aEthWBTC`），8 月两起 `EIP-7702` 批量签名大案分别盗走 `$154 万` 与 `$100 万`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Crocodilus 核心 Bot 与 RAT 远控指令集（ThreatFabric 逆向披露）**：
  * **凭据与 OTP 窃取**：`TG32XAZADG`（利用无障碍枚举并抓取 Google Authenticator 应用屏幕上的 OTP 名称及验证码）、`NwSrx`（启停无障碍键盘/屏幕文本日志器）、`RT90SQ28X1Q`（检查已安装应用的可用覆盖层）、`onlineData`（获取已启用覆盖层目标列表）。
  * **黑屏隐藏远控（Hidden RAT）**：`TR2XAQSWDEFRGT`（启停隐藏远控）、`TR9S0XZ`（启用黑色覆盖层）、`M55TRM321XA` 与 `BL03902910AA`（设备静音并开启黑色覆盖层）、`PCROC9F9PCROC` 与 `BLD10192OQXX`（恢复声音并移除覆盖层）、`chzModes`（静音控制）、`154856895422`（唤醒屏幕）、`15485666L2` / `mkLoper`（锁屏）。
  * **远控手势与输入注入**：`clickScreen`、`trXSB123QEBASDF`（复杂手势）、`RightSlider` / `LeftSlider` / `864512532655` / `852147414735`（上下左右滑动）、`Back_Action` / `Home_Action` / `Menu_Action`、`O6155FI2SXZ` / `messagesLenght`（向焦点区域修改或写入文本）、`TCL9CLSKDLX12`（点击按钮）、`InfinityGetTo` / `InfinityGetStop`（前置摄像头画面推流）。
  * **持久化、短信劫持与对抗卸载**：`allAdmGet`（请求 Device Admin 权限）、`mrSemploks`（启停防删除自保护）、`SpinderSpike`（将自身设为默认短信管理器）、`TR039OQ1QXZXS`（开启呼叫转移）、`DearTetherDest`（发起 USSD 请求）、`KingOnlyDear` / `KingAllDear` / `TBL03TSMLS` / `KingBoxSex`（收发/群发短信）、`GoodNightBro`（自我卸载）。
  * **开发归属与 IOC**：样本含 `sybupdate` 设备标签及土耳其语调试字符串；观测样本包名 `quizzical.washbowl.calamity`（伪装应用名 `Chrome`），SHA-256 `c5e3edafdfda1ca0f0554802bbe32a8b09e8cc48161ed275b8fec6d74208171f`，C2 `register-buzzy[.]store`。
* **SparkCat 多语言 OCR 规则机制（Kaspersky 披露）**：
  * 集成 Google ML Kit 端侧推理库，按系统语言动态下载拉丁文、中文、日文、韩文 OCR 模型。
  * 从 C2 服务器下发关键词字典（如 `Mnemonic`）及正则表达式/词序匹配规则，仅外传命中规则的照片与文本摘要，大幅降低带宽特征与暴露风险。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: Exposing Crocodilus (2025-03-28)](https://www.threatfabric.com/blogs/exposing-crocodilus-new-device-takeover-malware-targeting-android-devices)
  * [Kaspersky: SparkCat First OCR Stealer in App Store (2025-02-07)](https://www.kaspersky.com/blog/ios-android-ocr-stealer-sparkcat/52980)
  * [Scam Sniffer 2025 Annual Crypto Phishing Report (2026-01)](https://drops.scamsniffer.io/scam-sniffer-2025-crypto-phishing-losses-fall-83-to-84-million)
