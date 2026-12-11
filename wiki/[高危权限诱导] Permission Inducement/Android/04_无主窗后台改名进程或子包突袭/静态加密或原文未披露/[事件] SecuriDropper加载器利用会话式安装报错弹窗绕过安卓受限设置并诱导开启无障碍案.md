# [事件] SecuriDropper加载器利用会话式安装报错弹窗绕过安卓受限设置并诱导开启无障碍案

* **攻击类型**：Android 加载器即服务（DaaS）两阶段侧载、会话式安装绕过受限设置（Restricted Settings）与无障碍权限诱导
* **活跃时间与地区**：2023 年 11 月公开披露（ThreatFabric 于 2023 年 11 月 6 日披露，印度 Cyber Swachhta Kendra 于 2023 年 11 月 17 日发布高危通告） · 全球 Android 13 及以上移动终端 · 首个在野大规模利用会话式安装绕过 Android 13“受限设置”机制的 DaaS 家族（同期地下论坛亦出现标价 \$1,000 的同类工具 `Zombinder`）
* **涉事软件与样本**：
  * 加载器样本（`SecuriDropper`）：包名 `com.appd.instll.load`，伪装为 `Google`（SHA-256：`68234450d90668909697893a76fc4a0791b35ba3f7bfc4d9d14f2866706019f3`）与 `Chrome`（SHA-256：`2f64dd679494bdfba962bdc8ec6fb5e13ec4c754f12d494291442dc3e4862a93`），亦伪装为社交或效率类合法应用
  * 二阶段投递载荷：间谍软件 `SpyNote.D`（伪装名 `Google`，包名 `pole.pst.read`，SHA-256：`22630eee4fdf1958e6c98721f0ccc522b2413a6f6c49f315f34c45726bf18b2d`）；银行木马 `Ermac.C`（伪装名 `Chrome`，包名 `com.jakedegivuwuwe.yewo`，SHA-256：`13daf7b94124c142d509b036516eb3d532c22696574d8cd5d65aa9d636c293a9`）
  * 核心请求权限：外部存储读写 / 所有文件访问权限（`READ_EXTERNAL_STORAGE` / `WRITE_EXTERNAL_STORAGE`）、安装未知应用权限（Install & Delete Packages）、二阶段恶意载荷申请无障碍服务（`AccessibilityService`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借钓鱼网站与 Discord 渠道分发伪装合法应用的加载器

* **行为序列与强迫交互**：
  1. 攻击者将 `SecuriDropper` 伪装成表面无害的常见应用（如 `Google`、`Chrome` 或社交、效率工具），通过两类渠道诱导受害者从非官方应用商店侧载 APK：
     * **SpyNote 间谍软件分支**：通过钓鱼网站诱导受害者下载伪装为 `Google` 的加载器。
     * **Ermac 银行木马分支**：滥用游戏与社群常用的合法通讯平台 Discord 及第三方下载站，诱导用户下载伪装为 `Chrome` 的加载器。
  2. 第一阶段加载器本身不包含显性木马行为，以降低安全检测概率并分离安装与攻击逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪造运行报错页诱导点击“重新安装”并连环获取安装权限

* **行为序列与强迫交互**：
  1. 受害者启动加载器后，程序先检测目标二阶段载荷包名是否已安装；若未安装，则根据设备语言与地区动态渲染伪造的红色警示报错界面，谎称应用遇到异常，诱导点击 `"Reinstall"`（重新安装）按钮进行修复。
  2. 受害者点击 `"Reinstall"` 后，加载器依次将用户导向系统设置页，诱导开启外部存储读写 / 所有文件访问权限（`All files access`）以及“允许安装未知应用（Install unknown apps）”权限。
  3. 获取必要权限后，加载器拉取二阶段恶意 APK，调用模拟官方应用商店流程的**会话式包安装接口（session-based package installer）**弹出常规安装确认框，诱导用户点击 `INSTALL` 完成载荷部署。
* **真实诱骗原话 / 界面文案**：

> **【加载器 `InstallActivity` 伪造报错页与按钮原话】**
> * 标题：`"Something went wrong."`（出错了。）
> * 默认正文文案：`"We encountered a problem. To fix it, please tap 'Reinstall' below."`（我们遇到了一个问题。要修复此问题，请点击下方的“重新安装”。）
> * 实景界面变体正文：`"Oops! We encountered a problem. To fix it, please tap 'Reinstall' below."`（糟糕！我们遇到了一个问题。要修复此问题，请点击下方的“重新安装”。）
> * 诱导按钮文案：`"Reinstall"`（重新安装）

![阶段 2 实景（报告原图）：SecuriDropper 两阶段感染交互流程——伪造“Something went wrong”报错页诱导点击“Reinstall”，依次引导授予“All files access”与“Install unknown apps”并触发二阶段载荷安装](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-c4ffed18a1_cb98b852.png)

#### 阶段 3：绕过 Android 13 受限设置锁定并直接诱导开启无障碍服务

* **行为序列与强迫交互**：
  1. 正常情况下，Android 13 的“受限设置（Restricted Settings）”会识别传统侧载应用，将其在系统无障碍菜单中的条目灰化锁定并弹出 `"Restricted setting — For your security, this setting is currently unavailable."` 拦截提示。
  2. 由于 `SecuriDropper` 采用与官方应用商店一致的会话式安装流程部署二阶段载荷，操作系统未能将其区分为非商店侧载来源，从而使恶意载荷直接绕过“受限设置”封锁。
  3. 加载器随即将执行权移交并拉起二阶段载荷，后者立即向受害者弹出授权提示，引导其在系统“无障碍（Accessibility）”设置页直接勾选启用恶意无障碍服务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Android 13 受限设置绕过对比——左图为传统加载器载荷遭“Restricted setting”阻断，右图为 SecuriDropper 会话式安装载荷的无障碍入口正常解锁可点](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-c4ffed18a1_95d100fd.png)

#### 阶段 4：窃取敏感通信隐私与劫持金融交易

* **行为序列与强迫交互**：
  1. 间谍软件载荷（`SpyNote.D`）获得 `AccessibilityService` 权限后，作为远程访问木马（RAT）持续窃取受害者短信内容、通话记录并实施屏幕录制。
  2. 银行木马载荷（`Ermac.C`）借助无障碍权限拦截网银与金融应用登录凭据，并篡改正常金融交易指令，造成直接资金损失风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **两阶段职责解耦与目标检测逻辑**：加载器核心入口类 `InstallActivity` 维护硬编码的目标载荷包名字段 `TargetBaseid`，启动时首先通过 `isAppAvailable` 校验二阶段载荷是否已存在；若已存在则直接通过 `PackageManager.getLaunchIntentForPackage` 携带任务栈标志拉起目标并退出自身，否则切入报错修复诱导界面。
* **本地化动态 UI 欺骗与权限前置门控**：在未安装目标载荷时，`InstallActivity` 按设备区域语言动态填充标题、说明与 `"Reinstall"` 按钮文案；按钮点击监听器中设置权限校验门控（`checkPermissions` / `requestPermissions`），强制用户先授予 `READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE` 及包安装权限，才触发底层 `worker.install` 执行下载与安装。
* **会话式安装绕过机理**：不同于传统侧载加载器直接发起隐式安装 Intent，SecuriDropper 改用模拟官方应用市场的会话式包安装 API 完成二阶段载荷落地，导致 Android 13 无法依据安装来源标记触发受限设置防护，使后续载荷畅通获取无障碍服务与通知监听类高危权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bypassing Android 13 Restrictions with SecuriDropper - Threat Fabric](https://www.threatfabric.com/blogs/droppers-bypassing-android-13-restrictions)
  * [SecuriDropper - Cyber Swachhta Kendra](https://www.csk.gov.in/alerts/SecuriDropper.html)
* [CERT-In Virus Alert CIVA-2024-2174 — SecuriDropper Dropper-as-a-Service](https://www.cert-in.org.in/s2cMainServlet?pageid=PUBVA01&VACODE=CIVA-2024-2174)
