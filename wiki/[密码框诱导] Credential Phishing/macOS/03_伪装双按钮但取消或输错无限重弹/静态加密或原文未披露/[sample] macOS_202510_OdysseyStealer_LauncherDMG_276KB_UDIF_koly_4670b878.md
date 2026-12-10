# [sample] macOS OdysseyStealer Launcher.dmg 磁盘镜像诱导与假密码框窃密实样

* **攻击类型**：macOS 磁盘镜像（DMG）诱导侧载 · Gatekeeper 右键打开绕过与假系统密码框窃密
* **活跃时间与地区**：2025-10-13 首次捕获（来源：MalwareBazaar，标签 `dmg, macOS, OdysseyStealer, traff1`） · 伪装软件下载页投放 DMG 镜像 · 镜像压缩大小 `276,703` 字节（解压后 `1,255,424` 字节）
* **涉事软件与样本**：
  * **恶意家族**：`OdysseyStealer-DMG`
  * **原始镜像文件名 / 内层程序**：`Launcher.dmg`（UDIF `koly` zlib 压缩镜像） / 内含 `Launcher` 三切片 Mach-O（`x86_64` + `arm64`，`macho_count=3`）
  * **签名标识（CodeDirectory）**：`signing_id = Launcher-55554944dafd01c73d244b968ad1b73b6c510615`（`adhoc=true`，`certs=[]`，`entitlements=[]`）
  * **样本 SHA-256**：`4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OdysseyStealer-DMG_4670b878a898_4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OdysseyStealer-DMG_4670b878a89813d2.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒下载页投放与 Finder 背景图两步“右键打开”诱导

* **行为序列与强迫交互**：
  1. 攻击者通过仿冒软件下载页或搜索广告向 macOS 用户投放 `Launcher.dmg` 压缩磁盘镜像（`276,703` 字节）。
  2. 受害者双击挂载 `.dmg` 后，Finder 挂载窗口自动展示内置引导背景图（`has_bg_image=true`），卷内无 `Info.plist` 或 PKG 安装脚本，仅放置内层 `Launcher` 可执行体与图形化两步操作提示。
  3. 鉴于内层 `Launcher` 为无证书 ad-hoc 签名且无 Apple 公证，直接双击会被 Gatekeeper 阻断，镜像背景图以极简白色圆角卡片与弧形箭头引导受害者右键点击程序并选择“打开”（`Right click` → `Click “Open”`），从而手动绕过 Gatekeeper。
* **真实诱骗原话 / 界面文案**：本样本 DMG 内实提背景引导图真实英文界面文案如下：

> **【本样本实提 DMG Finder 背景图诱导文案】**
> * `"1 step Right click"`（第一步：右键点击）
> * `"2 step Click “Open”"`（第二步：点击“打开”）

![阶段 1 实景（本样本实提）：SHA-256 前缀 4670b878a898 磁盘镜像内置 Finder 背景引导图，浅灰渐变背景左侧放置两个白色圆角卡片分别标注 1 step Right click（带鼠标箭头图标）与 2 step Click “Open”（带手型点击图标），灰色弧形箭头指向右侧空白应用图标放置框](../../../../assets/samples/macos/4670b878a898_dmg_background.png)

#### 阶段 2：无提示静默启动与 shell 命令派生

* **行为序列与强迫交互**：
  1. 受害者按镜像背景图引导完成“右键 → 打开”确认后，macOS 放行运行 `/Volumes/` 挂载卷内的 `Launcher` 二进制。
  2. `Launcher` 自身未链接 Objective-C 类或图形界面框架，仅通过唯一导入符号 `_system` 调用 `/bin/sh -c` 执行运行期解密或下发的后续载荷命令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（静默启动阶段无静态文本）。

#### 阶段 3：前置假 `System Preferences` 模态密码框索密（同家族动态行为）

* **行为序列与强迫交互**：
  1. （同 OdysseyStealer 家族动态行为）程序在运行期通过 `osascript` 调用 `display dialog ... with hidden answer` 拉起系统原生风格的模态密码框，图标与口吻冒充 `System Preferences` 或系统安装助手，声称需要管理员密码以允许安装/变更。
  2. 若受害者尝试取消弹窗，恶意脚本通常会反复重弹直至受害者输入真实登录密码。
* **真实诱骗原话 / 界面文案**：内层 `Launcher` 静态字节不含明文弹窗文本；以下为同行为序列 `System Preferences` 假系统密码框参照界面实景文字：

> **【同行为序列参照界面 · 仿 macOS 系统设置前置密码框】**
> * `"System Preferences wants to make changes."`（系统偏好设置想要进行更改。）
> * `"Type your password to allow this."`（请输入密码以允许此操作。）
> * `"Password"` / `"OK"`（密码输入框 / 好）

![阶段 3 实景（同行为序列参照）：启动/安装首屏前置弹出的 System Preferences 模态密码框参照，画面为灰色系统弹窗配橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方含密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：钥匙串/钱包窃密外传、持久化与假损坏警告掩护退场（同家族动态行为）

* **行为序列与强迫交互**：
  1. （同 OdysseyStealer 家族动态行为）恶意脚本利用骗取的登录密码解锁用户钥匙串（Keychain），搜集浏览器凭据、加密货币钱包数据与桌面文档并外传至 C2 服务器，同时可配置 `LaunchAgent` 实现持久化驻留。
  2. 收割结束后弹出伪造的“应用已损坏、应推出磁盘映像”系统警告尾窗，诱导用户点击推出 DMG 镜像以掩盖窃密事实。
* **真实诱骗原话 / 界面文案**：静态样本字节内无明文报错字符串；以下为同行为序列退场掩护报错弹窗参照界面实景文字：

> **【同行为序列参照界面 · 假应用损坏退场掩护警告】**
> * `"“TinkaOTP” is damaged and can’t be opened. You should eject the disk image."`（“TinkaOTP”已损坏且无法打开。你应该推出磁盘映像。）
> * `"This item is on the disk image “TinkaOTP.dmg”. Chrome downloaded this disk image today at 8:27 AM from www.virustotal.com."`（此项目位于磁盘映像“TinkaOTP.dmg”上。Chrome 今天 8:27 AM 从 www.virustotal.com 下载了此磁盘映像。）
> * `"Eject Disk Image"` / `"Cancel"`（推出磁盘映像 / 取消）

![阶段 4 实景（同行为序列参照）：窃密完成后退场掩护用的假应用损坏警告尾窗参照，画面为深色系统警告弹窗配黄色感叹号三角图标，提示软件已损坏且无法打开并建议推出磁盘映像，含 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **UDIF zlib 压缩容器与镜像布局**：样本文件头魔数为 `0x78da636018054318`，尾部遵循标准 UDIF `koly` 格式，压缩体积 `276,703` 字节，解包后为 `1,255,424` 字节。镜像内 `has_bg_image=true`，而 `plists`、`scripts`、`certs`、`urls` 与明文行为字符串均为空，属纯 Finder 拖拽/右键启动型容器（与同日捕获的 184 KB `OdysseyStealer Launcher` 形成“外层 DMG 载体 → 内层 Mach-O 载荷”配对关系）。
* **内层 Mach-O 三切片与单符号导入**：解包出 `3` 个 Mach-O 切片（覆盖 `x86_64` 与 `arm64`），唯一导入符号为 libc `_system`；`objc_classes`、`objc_methods`、`high_value_strings` 与 `urls` 全部为空，表明视觉弹窗与网络外传完全依赖运行时载荷。
* **ad-hoc 签名特征**：内层程序 `CodeDirectory` 标注 `signing_id=Launcher-55554944dafd01c73d244b968ad1b73b6c510615`、`adhoc=true`、`certs=[]`、`entitlements=[]`。
* **静态边界说明**：DMG 容器布局、背景图 `4670b878a898_dmg_background.png`、三切片 Mach-O 计数、ad-hoc 签名与 `_system` 导入均由本地磁盘样本实测证实；`osascript` 假密码框原文、窃密清单与 C2 地址属 OdysseyStealer 家族运行期动态行为参照，无法从压缩 DMG 静态字节直接读取。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地归档单包实样静态逆向分析，关联背景见父级事件 `[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md`）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：[`4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe`](https://bazaar.abuse.ch/sample/4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe/)
  * 本地样本总库原始压缩包：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OdysseyStealer-DMG_4670b878a898_4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.zip`
  * 本地样本总库解包文件：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OdysseyStealer-DMG_4670b878a89813d2.dmg`
