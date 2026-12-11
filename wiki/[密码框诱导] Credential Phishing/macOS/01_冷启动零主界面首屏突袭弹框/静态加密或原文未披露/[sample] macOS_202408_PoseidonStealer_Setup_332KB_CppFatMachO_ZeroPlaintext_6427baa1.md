# [sample] macOS PoseidonStealer 332KB 全加密通用胖二进制安装器假密码框窃密实样

* **攻击类型**：macOS 伪装软件安装侧载 · 假系统密码框诱骗与全量信息窃密（Infostealer）
* **活跃时间与地区**：2024-08-24 首次捕获（来源：MalwareBazaar，标签 `machO, PoseidonStealer`） · 通过搜索引擎竞价广告投放仿冒软件安装器 · 实样大小 `332,784` 字节
* **涉事软件与样本**：
  * **恶意家族**：`PoseidonStealer-MachO`（AMOS 衍生 macOS 商业窃密家族）
  * **原始文件名 / 载体类型**：`setup` / Universal Fat Mach-O 可执行文件（`x86_64` + `arm64`）
  * **签名标识（CodeDirectory）**：`signing_id = setup-5555494451411e6bf4a845ddb8c2d8a353e89de8`（`adhoc=true`，无有效开发者证书）
  * **样本 SHA-256**：`6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/PoseidonStealer-MachO_6427baa1ce5b_6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/PoseidonStealer-MachO_6427baa1ce5ba37f.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索竞价广告引流与安装器投放

* **行为序列与强迫交互**：
  1. 攻击者借助 Google 搜索竞价广告等渠道伪装热门软件下载站，向 macOS 用户投放伪装为安装程序的恶意载荷 `setup`。
  2. 该载荷采用 `x86_64` 与 `arm64` 双架构通用胖二进制格式封装，确保无论 Intel 还是 Apple Silicon 芯片的 Mac 均可直接运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段广告页面具体话术；载荷文件以安装程序名义 `setup` 投放。

#### 阶段 2：诱导用户手动绕过 Gatekeeper 拦截

* **行为序列与强迫交互**：
  1. 由于 `setup` 仅使用临时 ad-hoc 签名（`certs` 证书数组为空，未经过 Apple 开发者公证），用户直接双击运行时会被 macOS Gatekeeper 拦截并提示无法验证开发者。
  2. 攻击者通过下载页指引或镜像背景说明诱导用户执行“右键点击 → 打开”或在“系统设置”中点击“仍要打开”，主动放行未签名二进制执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段引导文案细节。

#### 阶段 3：运行时解密与前置假系统密码框索密（同家族动态行为）

* **行为序列与强迫交互**：
  1. `setup` 启动后在内存中解密核心逻辑（静态字节呈全量编译期字符串加密特征），并通过导入的 libc `_system` 接口派生 shell 执行外部命令。
  2. （同 Poseidon / AMOS 家族动态行为）程序在展示任何正常软件界面之前，先通过 `osascript`（AppleScript）或模态弹窗拉起高仿 macOS `System Preferences` 样式的密码输入框，借安装初始化或组件授权名义要求用户输入开机/管理员密码；若用户点击取消，部分变种会循环弹出直至获取有效口令。
* **真实诱骗原话 / 界面文案**：本样本静态二进制因全量字符串加密（`printable_ratio=0.0`），字节内无可读取的明文弹窗文本；以下为同行为序列 `System Preferences` 假系统密码框参照界面实景文字：

> **【同行为序列参照界面 · 仿 macOS 系统设置前置密码框】**
> * `"System Preferences wants to make changes."`（系统偏好设置想要进行更改。）
> * `"Type your password to allow this."`（请输入密码以允许此操作。）
> * `"Password"` / `"OK"`（密码输入框 / 好）

![阶段 3 实景（同行为序列参照）：启动/安装首屏前置弹出的 System Preferences 模态密码框参照，画面为灰色系统弹窗配橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方含密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：钥匙串、浏览器与钱包窃密外传及假损坏弹窗掩护退场（同家族动态行为）

* **行为序列与强迫交互**：
  1. （同 Poseidon / AMOS 家族动态行为）获取用户登录密码后，恶意载荷在后台静默遍历 macOS 钥匙串（Keychain）、浏览器保存的凭据与 Cookie，以及加密钱包扩展和桌面敏感文件，打包后回传至远端 C2（静态字节中未暴露明文 C2 域名）。
  2. 窃密完成后，攻击链路常主动弹出伪造的“应用已损坏、建议推出磁盘映像”系统级报错尾窗，诱导用户自行点击推出映像并误以为软件安装包损坏，从而掩盖后台已完成的窃密行为。
* **真实诱骗原话 / 界面文案**：本样本静态字节无明文报错字符串；以下为同行为序列退场掩护报错弹窗参照界面实景文字：

> **【同行为序列参照界面 · 假应用损坏退场掩护警告】**
> * `"“TinkaOTP” is damaged and can’t be opened. You should eject the disk image."`（“TinkaOTP”已损坏且无法打开。你应该推出磁盘映像。）
> * `"This item is on the disk image “TinkaOTP.dmg”. Chrome downloaded this disk image today at 8:27 AM from www.virustotal.com."`（此项目位于磁盘映像“TinkaOTP.dmg”上。Chrome 今天 8:27 AM 从 www.virustotal.com 下载了此磁盘映像。）
> * `"Eject Disk Image"` / `"Cancel"`（推出磁盘映像 / 取消）

![阶段 4 实景（同行为序列参照）：窃密完成后退场掩护用的假应用损坏警告尾窗参照，画面为深色系统警告弹窗配黄色感叹号三角图标，提示软件已损坏且无法打开并建议推出磁盘映像，含 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **通用胖二进制与极简动态链接**：文件头魔数为 `0xcafebabe`，实测大小 `332,784` 字节，封装 `x86_64` 与 `arm64` 双架构切片，共含 `17` 个 load command 与 `353` 个符号；静态仅依赖 `/usr/lib/libSystem.B.dylib` 与 `/usr/lib/libc++.1.dylib`，不直接链接 AppKit/SwiftUI 等图形框架。
* **单一敏感导入符号 `_system`**：Mach-O 导入表唯一核心 API 为 libc `_system`，表明所有上层交互（如调用 `osascript` 弹假密码框）及采集/外传命令均通过派生 shell 进程动态执行。
* **ad-hoc 签名指纹**：`CodeDirectory` 字段显示 `signing_id=setup-5555494451411e6bf4a845ddb8c2d8a353e89de8`、`adhoc=true`、`certs=[]`（无第三方开发者签名与公证）。
* **静态全加密不透明边界**：全二进制 `printable_ratio=0.0`，共 `1,877` 条短串中没有任何明文 URL、钥匙串路径或弹窗文本，属于编译期全量字符串加密封装；本报告中阶段 3 与阶段 4 的弹窗交互与窃密清单均属 Poseidon/AMOS 家族动态行为参考，而非从本地字节直接读取。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地归档单包实样静态逆向分析，关联背景见父级事件 `[事件] Poseidon与Odyssey与Banshee盗用XProtect加密算法及Apple公证签名macOS窃密.md`）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：[`6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43`](https://bazaar.abuse.ch/sample/6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43/)
  * 本地样本总库原始压缩包：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/PoseidonStealer-MachO_6427baa1ce5b_6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.zip`
  * 本地样本总库解包文件：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/PoseidonStealer-MachO_6427baa1ce5ba37f.macho`
