# [事件] NFCShare假冒德意志银行诱导贴卡输PIN与巴西新版NGate木马化正版支付应用HandyPay实时中继盗刷案

* **攻击类型**：移动银行木马与近场通信（NFC）实时中继欺诈（仿冒银行钓鱼诱导安装恶意 APK / 木马化篡改合法 NFC 中继应用、诱导贴卡并窃取卡片 PIN 码、实时中继非接支付与 ATM 无卡提现）
* **活跃时间与地区**：2025 年下半年至 2026 年上半年（H1 2026）全球多发，其中典型实战战役分别为 **2026 年 1 月（德国）** 与 **2026 年 4 月（巴西）**；据 Recorded Future 报告及文中引用行业统计，2025 年下半年 Android NFC 恶意软件事件同比（YoY）增长约 **87%**，**2026 年 1 月至 4 月**基于 NFC 的 Android 攻击进一步攀升 **188%**，同期全球共有 **34 个**活跃移动恶意软件家族针对 **90 个国家**的 **1,200 余款**金融应用实施攻击。
* **涉事软件与样本**：恶意家族 `NFCShare`（Android 银行木马 APK）、新版 `NGate`（针对巴西 Android 用户的 NFC 中继木马变种）；被仿冒金融品牌为德意志银行（Deutsche Bank），被木马化篡改的正版应用为合法 NFC 中继应用 `HandyPay`；涉及设备 NFC 读卡接口与远程 WebSocket 外传端点（原文为半年趋势综述，未披露具体 APK 包名、签名证书、C2 域名/IP 或文件哈希）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（银行主题钓鱼投放与合法 NFC 应用木马化分发）

* **行为序列与强迫交互**：
  1. **德国 `NFCShare` 战役（2026 年 1 月）**：攻击者以德意志银行（Deutsche Bank）为主题发起钓鱼行动，向德国 Android 用户定向投递恶意安装包获取入口。
  2. **巴西新版 `NGate` 战役（2026 年 4 月）**：攻击者直接对合法 NFC 中继工具 `HandyPay` 进行木马化重打包改造，面向巴西 Android 用户分发，利用正版应用原有的 NFC 功能上下文掩护恶意逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体引流文案或钓鱼短信/邮件逐字原话。

#### 阶段 2：诱导侧载安装恶意 APK

* **行为序列与强迫交互**：
  1. 德国受害者在德意志银行主题钓鱼流程指引下，下载并手动安装 `NFCShare` 恶意 Android 安装包（APK）。
  2. 巴西受害者安装经木马化改造的 `HandyPay` 应用（内含新版 `NGate` 载荷），并在设备上授予其正常支付/NFC 工具运行所需的近场通信与网络访问能力。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 报告记述德国 `NFCShare` 钓鱼活动明确引导受害者执行恶意 APK 安装步骤：`"Victims were instructed to install a malicious Android Package (APK)..."`（指示受害者安装恶意 Android 安装包）。

#### 阶段 3：端内强迫交互——诱导贴靠实体支付卡与输入卡片 PIN 码

* **行为序列与强迫交互**：
  1. 在德国 `NFCShare` 战役中，恶意应用运行后引导受害者将实体支付卡靠近（place near）受感染的 Android 手机以触发 NFC 感应读取，并要求受害者在应用界面中输入该支付卡的 PIN 码。
  2. 在巴西新版 `NGate`（木马化 `HandyPay`）战役中，木马同样在用户使用或核验流程中收集实体支付卡的 NFC 通信数据，并同步窃取受害者输入的卡片 PIN 码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 报告对 `NFCShare` 端内诱导交互指令的转述为：`"Victims were instructed to install a malicious Android Package (APK), place a payment card near the device, and enter the card PIN."`（指导受害者安装恶意 APK、将支付卡贴近设备并输入卡片 PIN 码）。原文未附实际弹窗或界面的逐字截图。

#### 阶段 4：NFC 卡片数据实时外传、中继盗刷与 ATM 取现

* **行为序列与强迫交互**：
  1. **德国 `NFCShare`**：恶意应用通过设备 NFC 接口读取实体支付卡芯片数据后，将卡片 NFC 数据与所获 PIN 码直接外传至攻击者控制的远程 WebSocket 端点（remote WebSocket endpoint）。
  2. **巴西新版 `NGate`**：将木马化 `HandyPay` 采集的支付卡 NFC 交互数据实时中继至攻击者控制设备，在远端模拟卡片身份并结合窃取的 PIN 码，直接实施未经授权的非接触式支付消费或 ATM 无卡提现（ATM cash-out）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [H1 2026 Malware & Vulnerability Trends: Deutsche Bank NFCShare APK & Brazil NGate Trojanized HandyPay Relay Attacks - Recorded Future](https://www.recordedfuture.com/research/h1-2026-malware-vulnerability-trends)
