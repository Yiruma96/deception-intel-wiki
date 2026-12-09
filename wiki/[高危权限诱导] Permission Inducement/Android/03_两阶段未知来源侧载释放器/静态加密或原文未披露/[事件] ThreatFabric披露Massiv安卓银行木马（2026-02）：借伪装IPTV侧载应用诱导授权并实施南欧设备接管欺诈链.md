# [事件] ThreatFabric披露Massiv安卓银行木马（2026-02）：借伪装IPTV侧载应用诱导授权并实施南欧设备接管欺诈链

* **攻击类型**：高危权限诱导 / Android 银行木马与设备接管（DTO）攻击（涉及伪装 IPTV 侧载投递、无障碍服务滥用、政务 eID 与网银覆盖层钓鱼及双模远控盗刷）
* **活跃时间与地区**：2026年2月19日公开披露（报告指出此前 6–8 个月伪装 IPTV 的投递手法持续攀升） · 已在南欧确认造成实际银行欺诈损失，具体分析战役重点针对葡萄牙数字身份应用 `gov.pt` 及 `Chave Móvel Digital`；同类 IPTV 伪装投放波及西班牙、葡萄牙、法国与土耳其 · 暂以私有定向小规模战役运作，未公布总感染量或具体涉案金额
* **涉事软件与样本**：独立新建恶意家族 `Massiv`（无直接关联已知家族）；典型投递链由伪装 IPTV 投放器与伪装系统商店主载荷构成：
  * 投放器（Dropper）：应用名 `IPTV24`，包名 `hfgx.mqfy.fejku`（SHA-256: `f9a52a923989353deb55136830070554db40f544be5a43534273126060f8c1f6`）
  * 主载荷（Massiv payload）：伪装应用名 `Google Play`，包名 `hobfjp.anrxf.cucm`（SHA-256: `54d4cb45fb7a18780ff2ccc7314b9b51ae446c58a179abbf9e62ce0c28539e8e`）
  * 核心滥用权限：`AccessibilityService`（无障碍服务）、`MediaProjection` 录屏、悬浮窗覆盖、未知来源安装（`REQUEST_INSTALL_PACKAGES`）、短信读取（`READ_SMS`）、推送通知、全文件访问、修改系统设置及设备管理器权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 IPTV 应用站外侧载引流

* **行为序列与强迫交互**：
  1. 攻击者利用网络电视（IPTV）用户习惯通过非官方渠道获取免费或跨区影视内容的心理，在仿冒官网或 Telegram 频道分发伪装为 `IPTV24` 的安卓安装包，弱化用户对「允许未知来源安装」提示的警觉。
  2. 伪装投放器本身并非被篡改的正版播放器；安装启动后，其前台仅加载一个指向 IPTV 网页的 WebView 充当幌子，后台则引导或触发释放伪装为 `Google Play`（`hobfjp.anrxf.cucm`）的 `Massiv` 主载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导授予无障碍及系统高危权限

* **行为序列与强迫交互**：
  1. 主载荷落地后，诱导受害者开启无障碍服务（`AccessibilityService`）以获取屏幕读取与模拟点击控制权。
  2. 进一步通过远程指令拉起多个系统敏感设置界面，包括应用安装授权、电池优化豁免、全文件访问、修改系统设置、短信与通知权限、设备管理器、Google Play Protect 以及特定定制系统（如 MIUI）的自启动管理页，完成权限固化与驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：政务数字身份与网银覆盖层钓鱼窃密

* **行为序列与强迫交互**：
  1. 木马持续监测前台启动应用；一旦受害者打开目标银行或政务身份应用，立即弹出从远端拉取的仿冒 HTML 覆盖层，窃取登录凭据与银行卡信息，同时配合键盘记录、仿冒锁屏 PIN/手势界面及短信/推送拦截捕获双因素验证码。
  2. 在 ThreatFabric 剖析的葡萄牙定向战役中，木马重点针对葡萄牙数字身份钱包 `gov.pt` 及其关联的数字认证签名系统 `Chave Móvel Digital`，弹出中葡/英双语仿冒登录覆盖层（甚至连官网反诈警示条一并仿制以增强可信度），套取受害者 `+351` 手机号与 PIN 码。
* **真实诱骗原话 / 界面文案**：

> **【仿冒葡萄牙政务认证覆盖层文案（报告实景截图原文）】**
> * 葡语界面：`"AUTENTICAÇÃO.GOV"` / `"FAÇA A SUA AUTENTICAÇÃO COM — CHAVE MÓVEL DIGITAL"`（使用数字移动密钥完成您的身份验证）/ `"Número de telemóvel (+351)"`（手机号码）/ `"Inserir PIN"`（输入 PIN 码）/ `"AUTENTICAR →"`（立即认证）
> * 英语界面：`"AUTHENTICATE YOURSELF WITH — DIGITAL MOBILE KEY"`（使用数字移动密钥完成认证）/ `"Mobile number (+351)"`（手机号码）/ `"Enter PIN"`（输入 PIN 码）/ `"AUTHENTICATE →"`（立即认证）

![阶段 3 实景（报告原图）：Massiv 仿冒葡萄牙政务身份应用 gov.pt 与 Chave Móvel Digital 的双语钓鱼覆盖层界面](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-c6a0fd643e_8e5f1ff3.png)

#### 阶段 4：双模远控设备接管与冒名开户借贷收割

* **行为序列与强迫交互**：
  1. 凭据到手后，操作员通过无障碍远控模块接入受害者设备，必要时启用黑屏遮罩并同步静音及关闭振动，隐蔽解锁设备并在受害者常用银行应用内直接发起欺诈转账。
  2. 除直接盗刷既有账户外，ThreatFabric 还确认攻击者滥用窃取的 `gov.pt` 与 `Chave Móvel Digital` 身份认证绕过 KYC 核验，以受害者名义在受害者从未开户的新银行与金融服务中冒名开户，用于洗钱或申请贷款套现，令受害者背负未知债务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Massiv 安卓银行木马分发、凭据窃取、设备接管与抗卸载能力概览](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-c6a0fd643e_a7e97fd3.png)

---

### 真实样本静态逆向与代码对抗特征

* **双模远程视图绕过防录屏**：远控核心 `FuncVNC` 类基于无障碍服务与 WebSocket 双向 C2 通道运作，支持两种视觉回传模式——常规场景通过 `MediaProjection` API 实时投屏；面对开启防截屏保护的金融或政务应用时，切换为「UI 树模式」，递归遍历 `AccessibilityWindowInfo` 与 `AccessibilityNodeInfo`，仅提取可见且可交互或含文本的关键节点（含文本、控件类名、屏幕坐标边界与交互属性），序列化为结构化 JSON 回传以支撑精准点击与文本输入。
* **动态覆盖层与潜在 MaaS 化设计**：支持远程动态下发最新覆盖层压缩包及备用 C2 地址；后端通信引入 API Key 鉴权机制，虽尚未公开叫卖，但代码架构显示其持续演进并具备向恶意软件即服务（MaaS）转型的特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Massiv: When your IPTV app terminates your savings - ThreatFabric](https://www.threatfabric.com/blogs/massiv-when-your-iptv-app-terminates-your-savings)
