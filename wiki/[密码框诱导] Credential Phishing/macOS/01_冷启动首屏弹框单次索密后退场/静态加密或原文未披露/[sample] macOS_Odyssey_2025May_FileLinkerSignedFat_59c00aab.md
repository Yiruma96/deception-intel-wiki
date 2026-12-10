# [sample] macOS 平台 `Odyssey` 169 KB 极简双架构 `File` 临时签名 Mach-O 窃密样本分析

* **攻击类型**：密码框诱导 · 极简剥离型 C++ 双架构 Mach-O + 假系统密码框窃密
* **活跃时间与地区**：2025-05-12 首次捕获（与 2026-07 / 2026-08 期间 `Poseidon`、`AtomicStealer` 呈相同演进范式） · 面向 macOS 全架构桌面终端；具体发案数与涉案金额原归档未披露
* **涉事软件与样本**：
  * 恶意家族：`Odyssey`（`OdysseyStealer`）
  * 投递文件名：`File`
  * 签名标识与授权：Ad-Hoc 临时签名，`signing_id="File-555549440243acaf445a3a6b86562a46fdcb1a4a"`，`certs=[]`、`entitlements=[]`
  * 载荷形态与体积：`Universal Fat` Mach-O（`x86_64` + `arm64`），168,880 字节（168.9 KB）
  * 核心 SHA-256：`59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad`
  * 归档包 SHA-256：`e9a0159673452d279cd1ebf5e949e7a3227746e414a0b5992e1bd539706cd3b`
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Odyssey_59c00aab2126_59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Odyssey_59c00aab2126eed4.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：文件分享投递与 Gatekeeper 社工绕过

* **行为序列与强迫交互**：
  1. 攻击者通过假文档镜像、文件分享链接或终端复制命令等方式投递名为 `File` 的 168.9 KB 双架构 Universal Fat Mach-O 载荷。
  2. 该可执行文件仅带 `-55554944` 链路生成的 Ad-Hoc 临时签名而无 Apple 开发者证书，首次运行时会触发 Gatekeeper「无法验证开发者」警示；攻击者借社工引导话术诱导用户通过右键「打开」或「仍要打开」放行执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：全剥离静默启动与 `_system` 拉起 `osascript` 假密码框

* **行为序列与强迫交互**：
  1. 载荷执行后不依赖 Objective-C 界面框架（`__objc_classname` 与 `__objc_methname` 均为空，排除自绘 `NSAlert` 路径），而是直接通过静态导入的 `_system` 函数执行外部 shell 命令。
  2. 在 `Odyssey` 家族标准运行路径中，程序通过 `system()` 调用 `osascript` 的 `display dialog`（隐藏输入模式）在屏幕前置弹出仿 Apple 安装器或系统更新样式的模态密码框，要求用户输入登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族动态行为参照）】**
> * 弹窗标题与图标冒用系统安装器或系统更新提示，正文提示“安装程序需要您的密码才能继续”，附隐藏密码输入框及“好 / 取消”按钮（注：本样本 `__cstring` 与静态行为字符串区已剥离/加密为空，该话术口径来源于 `Odyssey` 家族已知动态行为）。

![阶段 2 实景（同序列界面参照）：启动前置弹出的系统偏好设置风格模态密码框，显示橙色挂锁图标及提示 "System Preferences wants to make changes. Type your password to allow this."，下方提供密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：钥匙串、浏览器凭据与加密钱包批量窃取

* **行为序列与强迫交互**：
  1. 取得密码后，载荷按照 `Odyssey` 家族窃密逻辑在后台调起 `security` 命令或直接检索系统钥匙串，同时收集浏览器保存凭据与加密货币钱包扩展数据。
  2. 采集完成后打包通过 HTTP(S) 协议外传至远端 C2 服务器（由于样本静态字符串全量剥离/加密，C2 域名与具体路径在静态层不可见）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：假「应用已损坏」报错尾窗退场掩护

* **行为序列与强迫交互**：
  1. 窃密与数据外传结束后，同序列 macOS 窃密载荷会在前台弹出伪造的「应用已损坏且无法打开、建议推出磁盘映像」系统警告窗口，诱导用户自行关闭或清理挂载载体，掩盖静默失密过程。
* **真实诱骗原话 / 界面文案**：原文未提取到本单样本静态报错文本；同序列退场掩护弹窗见下方参照截图。

![阶段 4 实景（同序列界面参照）：窃密完成后弹出的假损坏警告尾窗，黄色三角图标提示应用已损坏且无法打开、建议推出磁盘映像，含 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **169 KB 极致瘦身 Universal Fat 结构**：本地二进制大小仅 168,880 字节，魔数为 `ca fe ba be 00 00 00 02`（`FAT_MAGIC`，`nfat_arch=2`），同时封装 `x86_64` 与 `arm64` 两个完整硬件架构切片，在极小体积下实现跨架构通吃。
* **链接器临时签名标识**：`adhoc=true`、`signing_id="File-555549440243acaf445a3a6b86562a46fdcb1a4a"`、`certs=[]`、`entitlements=[]`，与 `Poseidon`、`AtomicStealer` 等同系 C++ MaaS 变体沿用一致的 `-55554944` 临时签名特征。
* **极简符号表与明文剥离对抗**：`LC_SYMTAB` 仅存 34 项符号，外部导入符号唯独 `_system`；`__cstring`、`__objc_classname` 与 `__objc_methname` 节区及行为字符串提取结果均为空，完全隐藏静态明文弹窗文案与 C2 域名，使传统基于静态字符串特征的规则扫描面临失效盲区。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原归档未附外部网页报告 URL；关联事件档案：`[事件] Poseidon与Odyssey与Banshee盗用XProtect加密算法及Apple公证签名macOS窃密`；来源池：`MalwareBazaar_Live_2026`
* **真实下载样本**：
  * 实样 SHA-256：`59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad`（归档 SHA-256：`e9a0159673452d279cd1ebf5e949e7a3227746e414a0b5992e1bd539706cd3b`）
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Odyssey_59c00aab2126_59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Odyssey_59c00aab2126eed4.macho`
  * 本地语料解包路径：`corpus/samples/unpacked/59c00aab2126eed4/59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.macho`
