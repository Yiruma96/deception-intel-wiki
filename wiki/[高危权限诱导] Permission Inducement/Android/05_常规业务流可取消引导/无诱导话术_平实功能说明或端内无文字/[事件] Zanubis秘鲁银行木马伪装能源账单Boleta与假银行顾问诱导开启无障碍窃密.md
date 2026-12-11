# [事件] Zanubis秘鲁银行木马伪装能源账单Boleta与假银行顾问诱导开启无障碍窃密

* **攻击类型**：恶意 APK 侧载与机构仿冒 / Android 无障碍服务权限诱导 / 移动银行凭据窃密与设备劫持
* **活跃时间与地区**：2022 年 8 月首次在野观测，历经 2023—2024 年多轮迭代，2025 年 1 月发起新波次并由 Kaspersky GReAT 于 2025 年 5 月 28 日披露 · 秘鲁（拉丁美洲；累计监测受害者约 1,250 名，2025 年最新波次超 130 人；早期覆盖 40 款金融应用，2024 年新增 14 款虚拟卡与加密钱包，2025 年重新收窄聚焦本地核心银行与金融机构）
* **涉事软件与样本**：
  * 恶意家族：Zanubis（Android 银行木马，持续由疑似秘鲁本土团伙维护演进）
  * 仿冒对象与诱饵载体：早期仿冒知名 PDF 阅读器及秘鲁国家税务海关总署（SUNAT）官方应用；2025 年仿冒秘鲁本地能源公司电子账单核验工具（命名如 `Boleta_XXXXXX.apk`、“账单”或 `Factura_XXXXXX.apk`、“发票”）及秘鲁本地银行客户端
  * 高危权限与代表指标：核心依赖 Android 无障碍服务（Accessibility Services）、默认短信应用劫持、电池优化豁免与静默包安装权限；2025 年变体代表样本 MD5 包括 `81f91f201d861e4da765bae8e708c0d0`、`fd43666006938b7c77b990b2b4531b9a`、`8949f492001bb0ca9212f85953a6dcda` 等（Kaspersky 共披露 30 枚 2025 变体 MD5 哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（仿冒能源电子账单与假银行顾问社工）

* **行为序列与强迫交互**：
  1. 攻击者绕过官方应用商店，通过两类强本地化场景向秘鲁用户投放侧载 APK：在能源账单场景中，将安装包命名为 `Boleta_XXXXXX.apk` 或 `Factura_XXXXXX.apk`，诱骗用户以为是在打开待缴电子账单或发票；在银行场景中，假冒本地银行顾问直接指导受害者下载并安装高仿银行应用。
  2. 该路径延续自 2022—2023 年仿冒知名 PDF 阅读器与秘鲁官方税务应用 SUNAT 的分发模式，借助高频民生与金融业务场景降低戒心。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（2025 能源账单与假银行顾问场景）】**
> * 仿冒能源账单工具诱导用户相信需安装该应用并填写客户信息，以核验和查询名下未结清的账单或发票。
> * 仿冒银行场景下，假冒银行顾问以协助办理业务为名指导用户下载安装指定应用并按其提示操作。

#### 阶段 2：侧载启动、高仿核验表单与静默载荷释放

* **行为序列与强迫交互**：
  1. 受害者侧载并打开伪装 APK 后，界面展示冒用的能源公司或银行徽标，提示正在执行必要核验；能源账单变体同时弹出高仿账单查询表单收集客户基础信息（2023 年 SUNAT 变体则通过内嵌官方真实网站 WebView 掩人耳目）。
  2. 在 2025 年波次中，伪装应用作为 Dropper 在前台展示核验画面的同时，于后台调用系统包安装接口从内部资源静默释放并安装最终版 Zanubis 核心木马，避免触发常规安装告警。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（启动核验画面）】**
> * 启动界面展示冒用的正规机构徽标，宣称系统正在执行必要的核验检查（"stating that necessary checks are in progress"）。

#### 阶段 3：端内强迫交互与无障碍权限诱导授权

* **行为序列与强迫交互**：
  1. 应用检查未获无障碍权限时，立即展示分步引导页，以“完成流程/查看文档/应用正常运行所必需”为借口要求开启无障碍权限，并通过醒目按钮将用户直接跳转至 Android 系统无障碍设置项。
  2. 受害者手动点击允许完全控制后，木马随即自动绕过系统电池优化以实现后台长驻；收到 C2 指令时还可将自身设为默认短信应用，并阻断用户手动切回原默认短信应用的操作。
* **真实诱骗原话 / 界面文案**：

> **【2025 假银行应用无障碍引导界面原话（拉美西语）】**
> * `"Se requieren permisos para terminar el proceso, sigue los pasos detallados a continuación."`（需要权限以完成流程，请按照以下详细步骤操作。）
> * `"- Ve a Accesibilidad / - Selecciona '[已隐去]la' / - Activa el permiso / - Sigue las instrucciones de tu asesor"`（前往无障碍 / 选择“[已隐去]la” / 开启权限 / 按照您的顾问指示操作）
> * 按钮文案：`"Ir a accesibilidad"`（前往无障碍）
>
> **【2023 SUNAT 变体无障碍引导文案（报告英译与原词）】**
> * `"Steps to view documents"`（查看文档步骤） / `"1. Select the downloaded file"`（1. 选择已下载的文件） / 按钮 `"Ir a Accesibilidad"`（前往无障碍）

![阶段 3 实景（报告原图）：Zanubis 假银行应用诱导开启无障碍的分步引导界面（左）及 Android 系统无障碍完全控制授权确认框（右）](../../../../assets/report_screenshots/p1_perm/www-kaspersky-com-a4183481dd_e0723ef5.png)

#### 阶段 4：假系统更新遮蔽、全维度凭据窃密与金融收割

* **行为序列与强迫交互**：
  1. 后台持续监测目标金融应用运行及锁屏认证事件，综合运用仿冒覆盖层、按键与触摸事件记录、屏幕实时录制以及锁屏 PIN/密码/手势图案捕获，全面窃取网银登录凭据与钱包密钥，并静默截获与删除银行双因素短信验证码。
  2. 需要后台高危操作时，木马先推送紧急更新通知，随后触发全屏假系统更新锁屏遮罩（`bloqueoUpdate`）阻断用户锁屏或触控操作；在“更新中”界面掩护下，攻击者静默完成卸载安全软件、修改系统权限及资金盗转。
* **真实诱骗原话 / 界面文案**：

> **【假系统更新锁屏遮罩文案（报告英译）】**
> * `"Some screen components are being updated, please keep your device connected to the internet and wait approximately 30 minutes for the update to finish"`（部分屏幕组件正在更新，请保持设备联网并等待约 30 分钟以完成更新。）
> * `"Do not lock or interact with the device"`（请勿锁屏或操作设备。）

---

### 真实样本静态逆向与代码对抗特征

* **多代演进的混淆与加密体系**：Zanubis 从 2022 年无混淆明文样本快速演进：2023 年引入 Obfuscapk 框架结合类重命名、垃圾代码插入、控制流混淆及基于 RC4 的 C2 加密；2024 年升级为基于 PBKDF2 派生密钥的 AES 动态字符串解密，并对每次 C2 通信随机生成 32 字节密钥加密传输，大幅增强静态查杀与逆向对抗能力。
* **Dropper 静默投递与无障碍核心能力链**：2025 年样本采用前置伪装应用配合内部资源（`res/raw/`）与 Android `PackageInstaller` 机制在后台无感落盘最终载荷；核心恶意逻辑深度依托无障碍服务，集成覆盖层凭据捕获、锁屏解锁凭证追踪、屏幕录制、默认短信接管以及防交互假更新遮罩（`bloqueoUpdate`）等功能。
* **通信架构与本土化运营特征**：C2 通信由早期硬编码 Pastebin 与 WebSocket 演进为 Socket.IO 周期轮询，并针对三星、华为、摩托罗拉等机型开展适配与电池优化绕过；代码长期保持拉美西班牙语风格并精准跟踪秘鲁本地税务、能源与银行机构。
* **端侧防御要点**：重点拦截脱离官方商店的账单/发票命名侧载 APK，对无辅助功能需求的新装应用申请无障碍完全控制权、默认短信接管及静默包安装调用组合实施强阻断与风险提示。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kaspersky Press Release: Zanubis Posing as Invoice Steals Banking Credentials](https://www.kaspersky.com/about/press-releases/mobile-malware-posing-as-an-invoice-steals-banking-credentials-from-users)
  * [Kaspersky Securelist: Evolution of Zanubis Banking Trojan for Android](https://securelist.com/evolution-of-zanubis-banking-trojan-for-android/116588)
