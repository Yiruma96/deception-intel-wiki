# [sample] macOS_FakeBraveTalk_2026Nov_Web3MeetingDMG_8380cf93（2026-11-03 仿 Web3 隐私视频会议 BraveTalk.dmg：3.75 MB 无证书 DMG 借商务通话诱骗绕过 Gatekeeper 与凭据窃密）

* **攻击类型**：密码框诱导 · 仿冒纯网页视频会议桌面安装包与原生 `NSAlert` 模态密码框窃密（`FakeMeeting-BraveTalk` 家族）
* **活跃时间与地区**：首次捕获时间 `2026-11-03`（来源池 `MalwareBazaar_MacLocal`），与同系 `MeetLab.dmg`、`MeetenAppSetup.dmg` 共同构成 2024–2026 年针对加密/Web3 从业者的假视频会议投毒链；原文未披露具体国家地区及感染量、涉案金额等定量指标。
* **涉事软件与样本**：
  * 伪装应用与交付文件：`BraveTalk.dmg`（内层 `Info.plist`：`CFBundleName = BraveTalk`、`CFBundleIdentifier = com.bravetalk.helper`、`CFBundleExecutable = app_installer`、`LSUIElement = false`；注：正版 Brave Talk 为内嵌于 Brave 浏览器的纯网页会议服务，根本不存在独立桌面 DMG 安装包）
  * 恶意家族：`FakeMeeting-BraveTalk`
  * 签名状态：解包后内部 12 个 Mach-O 均无嵌入式签名证书（`certs = []`）
  * 载荷形态与体积：`DMG` 磁盘映像（`3,745,909` 字节 / 约 3.75 MB；解包后约 24.1–29.4 MB，含背景图及 12 个 Mach-O 可执行文件）
  * 样本哈希与本地归档：
    * 主载荷 SHA-256：`8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c`
    * 归档包 SHA-256：`9aa31139cade6b43816dff53e37ab4c3b3aacc2b040ac94f556c9401bc197a9a`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/FakeMeeting-BraveTalk_8380cf936959_8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/FakeMeeting-BraveTalk_8380cf9369598e29.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Web3 商务通话社工引流与假会议桌面 DMG 绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 攻击者利用受害者对「Brave Talk 为纯网页服务、无官方桌面客户端」的信息差，虚构 `BraveTalk.dmg`（`3,745,909` 字节），以参加加密商务洽谈或私人视频会议的紧迫话术定向投放。
  2. 由于内部 Mach-O 未携带签名证书，攻击者配合安装引导诱导受害者通过「右键点击 → 打开」覆盖 Gatekeeper 警告，同时载荷内置 `_removexattr` 与 `safe_xattr_delete` 例程主动清除 `quarantine` 扩展属性以压制系统二次拦截提示。
* **真实诱骗原话 / 界面文案**：原样本自身 DMG 背景图中的具体文字未在静态文件中以明文字符串提取；以下参照截图（同序列假视频会议安装包 `Werkbit Setup` 引导窗）展示该类伪造会议客户端的两步式英文引导文案：`"To install the application, open the installer"`（要安装该应用程序，请打开安装器）、`"1 Right-click — Right-click the installer file."`（1 右键点击——右键点击安装器文件）与 `"2 Choose \"Open\" — Select \"Open\" from the menu."`（2 选择“打开”——从菜单中选择“打开”）。

![图 1：步骤 1（同序列假视频会议安装包引导参照，非本包品牌界面）：展示攻击者借商务通话/远程会议紧迫感诱导安装桌面会议客户端并触发系统索密的通用前置入口（画面实景：macOS 端 Werkbit Setup 安装引导窗，大字提示打开安装器，下方两步图示：先右键点击安装包文件，再从菜单选择打开并确认，末尾带勾选图标。）](../../../../assets/samples/macos/ref_lab_jamf_werkbit_meeting_dmg.png)

#### 阶段 2：前台安装器 `NSAlert` + `NSSecureTextField` 模态假密码框索密

* **行为序列与强迫交互**：
  1. 与后台隐身木马不同，该样本在 `Info.plist` 中明确配置 `LSUIElement = false`，以伪造的前台「BraveTalk 会议客户端安装器（`app_installer`）」身份运行。
  2. 符号表实测证实其调用原生 AppKit 的 `NSAlert` 弹窗与 `NSSecureTextField` 安全密码输入控件，在展示正常会议界面前先弹出模态密码框，将窃密交互伪装成安装会议组件或加入加密会议必需的系统授权步骤，诱导用户输入 macOS 登录密码。（注：弹窗逐字提示文本未从静态二进制明文中直接提取。）
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原档案记录 `FakeMeeting` 系列（Meethub / Zoom / BraveTalk 仿冒）动态侧典型话术以「为加入加密商务会议，请输入 Mac 登录密码以安装会议组件并授予屏幕共享」语义诱导交出口令。
>
> **【同行为序列实景参照界面英文文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置”想要进行更改。键入您的密码以允许此操作。）

![图 2：步骤 2（核心密码框序列3 前置索密态 · 启动/安装首屏即弹 `System Preferences` 模态密码框）：`FakeMeeting-BraveTalk` 在展示任何真实应用主界面之前先行弹出模态口令框，借安装初始化或安全组件校验名义套取开机密码（画面实景：灰色系统弹窗，橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方密码输入框与 OK 按钮。）](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：目录遍历收集、加密编码外传与假损坏尾窗掩护

* **行为序列与强迫交互**：
  1. 二进制内含 `NSWorkspace` 调用以拉起应用或外链，并借助 C++ `std::filesystem::directory_iterator` 递归遍历用户目录，配合 `cloudsync_impl::push_unique` 与 `cloudsync_impl::path_lock_held` 完成路径去重收集与并发锁控，同时集成 `cloudsync_impl::crypto` 的 `base64url` 编解码例程处理载荷及数据。
  2. 按同序列会议仿冒家族动态行为档案，攻击者在收割开机密码与浏览器/加密钱包数据后将其外传至 C2 服务器并建立驻留，最后弹出伪造的「应用已损坏且无法打开、建议推出磁盘映像」报错尾窗掩盖窃密过程。（注：本单包静态解包提取的 `urls` 与脚本数组为空，真实 C2 域名未明文落盘。）
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![图 3：步骤 3（核心密码框序列3 退场掩护态 · 窃密完成后弹出假「应用已损坏建议推出映像」报错尾窗）：凭据收割完毕后主动弹出伪造损坏警告诱导用户自行推出 DMG 镜像，掩盖后台已完成静默窃密的事实（画面实景：深色系统警告弹窗，黄色三角图标，文案称 TinkaOTP 已损坏且无法打开、建议推出磁盘映像，并注明该磁盘映像从 www.virustotal.com 下载，含 Eject Disk Image 与 Cancel 按钮。）](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **DMG 解包结构与 Bundle 伪装元数据**：
  * 磁盘映像体积 `3,745,909` 字节，解包后包含 12 个 Mach-O 文件与背景图（解压记录约 24.1–29.4 MB）；`certs = []`、`scripts = []`、`urls = []`。
  * `Info.plist` 核心字段：
    * `CFBundleIdentifier`: `com.bravetalk.helper`
    * `CFBundleName`: `BraveTalk`
    * `CFBundleExecutable`: `app_installer`
    * `LSUIElement`: `false`
* **关键 Objective-C 控件与 C++ 符号（静态符号表实测直出）**：
  * 原生密码输入弹窗：`_OBJC_CLASS_$_NSAlert`、`_OBJC_CLASS_$_NSSecureTextField`、`NSWorkspace`
  * 清除 Gatekeeper 隔离扩展属性：`_removexattr`、`__ZL17safe_xattr_deleteRKNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEES7_`（`safe_xattr_delete`）
  * 目录遍历与云同步式路径收集：`std::filesystem::directory_iterator`（`__filename`、`__parent_path`、`__root_directory`）、`__ZN14cloudsync_impl11push_uniqueERNSt3__16vectorINS0_4__fs10filesystem4pathENS0_9allocatorIS4_EEEERKS4_`、`__ZN14cloudsync_impl14path_lock_heldERKNSt3__14__fs10filesystem4pathE`
  * 载荷编码例程：`cloudsync_impl::crypto` 模块 `base64url_encode` / `base64url_decode`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为本地独立单包实样分析档案，原始归档未附外部网页 URL（库内关联主事件：`[事件] Crazy Evil团伙伪造GrassCall与Zoom视频面试软件骗取开机密码盗空钱包案`）。
* **真实下载样本**：
  * 样本来源池：`MalwareBazaar_MacLocal`（原始情报标签：`dmg`）
  * 主载荷 SHA-256：`8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c`
  * 归档包 SHA-256：`9aa31139cade6b43816dff53e37ab4c3b3aacc2b040ac94f556c9401bc197a9a`
  * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/FakeMeeting-BraveTalk_8380cf936959_8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/FakeMeeting-BraveTalk_8380cf9369598e29.dmg`
  * 本地解包实体路径：[8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8380cf9369598e29/8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.dmg)
  * 本地加密归档包（密码 `infected`）：[8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/8380cf9369598e292bb8403460f183fd038cb25288f57eccc42c4fc8e6f4399c.zip)
