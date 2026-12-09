# [sample] macOS 假杀毒恐吓软件 MacDefender/MacSecurity 自动弹色情页恐吓与诱导绑卡剖析

* **攻击类型**：密码框诱导 / macOS 假杀毒恐吓软件（SEO 投毒下载 + 登录项持久化 + 浏览器自动弹成人页恐吓 + 假杀毒注册页套取信用卡与系统凭证）
* **活跃时间与地区**：2011 年经典里程碑样本（本地样本入库分析于 2026-12-07） · 活跃地区原文未披露 · 单样本载荷体积 311,588 字节（Mach-O Universal Fat `x86_64`/`i386` 双架构）
* **涉事软件与样本**：
  * **恶意家族与伪装应用**：`OSX.MacDefender`（同族别名 `MacDefender` / `MacProtector` / `MacSecurity`）；载荷路径 `MacSecurity.app/Contents/MacOS/MacSecurity`
  * **Bundle 与签名属性**：无签名（`signed=false`、`certs=[]`）；原档案记录 Bundle ID `com.alppe.it`、隐身标记 `LSUIElement=True`（本地裸二进制切片未附带 `Info.plist` 原文）
  * **内置恐吓与回连域名**：`hxxp://mac-defence[.]com`、`hxxp://www[.]porn[.]com`、`hxxp://gay[.]porn[.]com`、`hxxp://buy-viagra-now[.]net`；模板化回连路径 `hxxp://%@/mac[.]php%@`、`hxxp://%@/i[.]php%@`、`hxxp://%@`
  * **高敏类与 API**：`_OBJC_CLASS_$_NSAlert`、`_OBJC_CLASS_$_NSWorkspace`、`_LSSharedFileListInsertItemURL`、`_kLSSharedFileListSessionLoginItems`、ObjC 类 `MainWnd` / `Scanner`
  * **SHA-256 哈希**：主载荷 `feb61676d645b4a419f0e80d5313911e58362332a2f787937b8ff80300053992`；加密归档包 `44efe0a8da89ddd59653e40fec6694cbc3eb6e24489f470ef8121059879c22d6`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.MacDefender_feb61676d645_MacDefender (MacProtector, MacSecurity).zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.MacDefender_feb61676d645b4a4.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：SEO 投毒投递与登录项持久化隐身

* **行为序列与强迫交互**：
  1. 通过 SEO 投毒与自动下载 `.pkg` 诱导用户在目标 Mac 上安装伪装杀毒软件 `MacDefender / MacProtector / MacSecurity`；主执行体 `MacSecurity` 为 311,588 字节的未签名 `x86_64/i386` Universal Fat Mach-O。
  2. 原档案记录其应用包配置 `LSUIElement=True` 以隐藏 Dock 图标；程序运行后调用 `_LSSharedFileListInsertItemURL` 与 `_kLSSharedFileListSessionLoginItems` 将自身写入会话登录项（Login Items），实现开机自启持久化。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：后台弹成人页面制造感染恐慌与假扫描弹窗

* **行为序列与强迫交互**：
  1. 程序调用 `_OBJC_CLASS_$_NSWorkspace` 在受害者默认浏览器中自动弹出内置成人色情及医药推广网页（包括 `hxxp://www[.]porn[.]com`、`hxxp://gay[.]porn[.]com`、`hxxp://buy-viagra-now[.]net`），人为制造“Mac 已中毒并出现异常弹窗”的恐慌场景。
  2. 前台同步通过 `MainWnd`（`scanSystemNotifyFromControlCenter`、`cleanupSystem`）与 `Scanner`（`SystemCleanedup`）窗口及 `_OBJC_CLASS_$_NSAlert` 模拟杀毒扫描进程，宣称发现多条病毒或安全威胁，并呈现清除/注册操作按钮。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族动态交互记录）】**
> * 假杀毒窗口伪装为 `Mac Defender` 安全扫描器，界面列出发现若干病毒/威胁并给出 `Remove`、`Register`、`Continue` 等按钮，配合浏览器后台弹出的色情页面制造「已感染」恐慌。（注：本地二进制明文未提取到逐字扫描弹窗正文，以上为同族动态交互记录。）

#### 阶段 3：诱导跳转支付页与假认证框套取信用卡及系统凭证

* **行为序列与强迫交互**：
  1. 当受害者点击清除或注册按钮时，程序通过 `NSWorkspace` 或 WebKit 加载远端推广回连页面 `hxxp://mac-defence[.]com` 及其模板化路径 `hxxp://%@/i[.]php%@`、`hxxp://%@/mac[.]php%@`。
  2. 据原档案同族交互记录，假杀毒注册/支付页要求用户填写姓名、信用卡号、有效期与 CVV 安全码以购买所谓完整清理授权；在同行为序列诱导场景中，亦常伴随仿 macOS 系统设置（`System Preferences`）模态密码框以清除威胁为名套取系统登录密码。
* **真实诱骗原话 / 界面文案**：原文未披露逐字付费页及密码框原话（远端 `i.php`/`mac.php` 为动态下发页面）；以下截图为同序列前置模态索密界面参照。

![阶段 3 实景（同序列真实权限/密码界面参照）：仿系统模态密码框，灰色系统弹窗配橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与单 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：持续弹窗追收与假损坏退场掩护

* **行为序列与强迫交互**：
  1. 借助登录项持久化机制，恶意进程在后续开机或会话期间持续弹出假感染告警并诱导升级付费（同族后续变种进一步升级收费话术）。
  2. 在同序列掩护模式中，亦会以假系统损坏警告诱导用户忽视异常或自行推出安装映像，掩盖后台留存与凭据外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术；以下为同序列假损坏报错尾窗参照。

![阶段 4 实景（同序列真实权限/密码界面参照）：同序列假「应用已损坏建议推出映像」报错尾窗参照，深色警告弹窗配黄色三角图标，提示“"TinkaOTP" is damaged and can't be opened. You should eject the disk image.”，含 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构与签名**：`311,588` 字节 Mach-O Universal Fat（魔数 `cafebabe`，`x86_64`/`i386` 双架构），`code_sig.signed=false`、`bin_certs=[]`（完全未签名）。
* **Objective-C 类、方法与系统 API 锚点**：
  * 原生 UI 与浏览器唤醒：`_OBJC_CLASS_$_NSAlert`、`_OBJC_CLASS_$_NSWorkspace`
  * 登录项持久化：`_LSSharedFileListInsertItemURL`、`_kLSSharedFileListSessionLoginItems`
  * 伪装扫描与清理方法：`-[MainWnd scanSystemNotifyFromControlCenter]`、`-[MainWnd cleanupSystem]`、`-[Scanner SystemCleanedup]`
* **实测内置 URL 与模板化 C2 路径**：
  * 恐吓与推广域：`hxxp://mac-defence[.]com`、`hxxp://www[.]porn[.]com`、`hxxp://gay[.]porn[.]com`、`hxxp://buy-viagra-now[.]net`
  * 参数化回连模板：`hxxp://%@/mac[.]php%@`、`hxxp://%@/i[.]php%@`、`hxxp://%@`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增独立网页报告（本档案基于本地样本静态逆向与事件档案 `[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram` 整理）。
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local`（原始归档 `MacDefender (MacProtector, MacSecurity).zip`，解包路径 `MacDefender (MacProtector, MacSecurity)/MacSecurity.app/Contents/MacOS/MacSecurity`）
  * 主载荷 SHA-256：`feb61676d645b4a419f0e80d5313911e58362332a2f787937b8ff80300053992`
  * 加密归档包 SHA-256：`44efe0a8da89ddd59653e40fec6694cbc3eb6e24489f470ef8121059879c22d6`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.MacDefender_feb61676d645_MacDefender (MacProtector, MacSecurity).zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.MacDefender_feb61676d645b4a4.bin`
