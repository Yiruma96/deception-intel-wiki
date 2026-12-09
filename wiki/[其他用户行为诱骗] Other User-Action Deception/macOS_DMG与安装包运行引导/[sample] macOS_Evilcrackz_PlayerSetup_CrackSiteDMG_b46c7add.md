# [sample] macOS_Evilcrackz_PlayerSetup_CrackSiteDMG_b46c7add（盗版破解站Evilcrackz投毒PlayerSetup.dmg实样：418KB伪媒体播放器镜像诱导绕过拦截装马）

* **攻击类型**：macOS 侧载安装绕过（Gatekeeper 社工绕过）与盗版破解站投毒载荷（Fake Media Player DMG / 极简 `_system` Shell Loader）
* **活跃时间与地区**：2022-10-30 首次捕获 · 经盗版破解软件站面向 Mac 用户的 SEO 投毒分发渠道（MalwareBazaar 捕获，具体地区与感染量未披露）；原始镜像体积 `417,884` 字节（约 418 KB），解压后体积 `1,570,816` 字节
* **涉事软件与样本**：伪装安装镜像 `PlayerSetup.dmg`（伪媒体播放器安装器）；分发渠道与情报标签 `Evilcrackz`、`wazusoft`（标签 `dmg, Evilcrackz, wazusoft`）；恶意家族 `Evilcrackz-DMG`；内嵌载荷为 1 个完全未签名 x86_64 Mach-O（`signed=false`、`adhoc=false`、`certs=[]`、`entitlements=[]`，唯一导入关键系统 API 为 `_system`）；样本 SHA-256 `b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed`；归档包 SHA-256 `d5a01be3a363465eba1329edc7bf87fe290625980e52bb1ad15b3df57fee01e5`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Evilcrackz-DMG_b46c7add864f_b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Evilcrackz-DMG_b46c7add864f9bc8.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：破解站 SEO 引流与纯图安装镜像挂载

* **行为序列与强迫交互**：
  1. 攻击者通过 `Evilcrackz` / `wazusoft` 等盗版破解软件站点，以「免费破解媒体播放器」名义投放体积仅 `417,884` 字节的 `PlayerSetup.dmg`。
  2. 受害者挂载镜像后，卷内无任何 `.plist` 配置文件、安装脚本或常规说明文档，全部交互诱导均直接绘制在挂载窗口的自定义背景图上，指导用户执行绕过操作。
* **真实诱骗原话 / 界面文案**：

> **【本样本 DMG 内嵌诱导背景图原话】**
> * `"1 Right-click this icon and choose Open"`（1 右键点击此图标并选择“打开”）
> * `"2 Click Open"`（2 点击“打开”）
> * 附带模拟系统确认框图文示意：`"“AdobeFlashPlayer.app” is from an unidentified developer. Are you sure you want to open it? Opening “AdobeFlashPlayer.app” will always allow it to run on this Mac."`（“AdobeFlashPlayer.app”来自身份不明的开发者。您确定要打开它吗？打开“AdobeFlashPlayer.app”将始终允许它在此 Mac 上运行。）及 `"Open"` / `"Cancel"` 按钮引导。

![阶段 1 实景（本机实拍/样本实提）：提取自本样本（SHA-256 前缀 `b46c7add864f`）的 DMG 背景图，展示“1 Right-click this icon and choose Open”与“2 Click Open”绕过 Gatekeeper 图文教程](../../assets/samples/macos/b46c7add864f_dmg_background.png)

#### 阶段 2：Gatekeeper 拦截与「仍要打开」防线拆解

* **行为序列与强迫交互**：
  1. 内嵌 x86_64 Mach-O 二进制完全未签名且未公证，直接双击运行将被 macOS Gatekeeper 拦截。
  2. 受害者依据背景图两步图文指引执行右键「打开（Open）」，或在较新 macOS 版本中依引导进入「系统设置 → 隐私与安全性」点击「仍要打开（Open Anyway）」，人工覆盖系统拦截防线。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 破解站投放镜像配合绕过指引，引导用户执行右键打开或进入「系统设置 → 隐私与安全性 → 仍要打开」完成未签名安装包的手动放行。

![阶段 2 实景（同行为序列实拍参考）：macOS 系统设置「隐私与安全性」面板，展示未公证应用被阻止提示及用于人工绕过的「Open Anyway（仍要打开）」按钮](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 3：极简 `_system` Shell Loader 执行与管理员提权诱导

* **行为序列与强迫交互**：
  1. 人工放行运行后，DMG 内唯一 Mach-O 二进制作为极简 Loader 执行（全文件仅含 5 个符号，无 ObjC 类与方法，唯一导入系统 API 为 `_system`），直接将命令行控制权转交 `/bin/sh` 拉起后续载荷。
  2. 在同渠道 `Evilcrackz` 破解站 DMG 的常见投放链中，二阶段载荷往往进一步伪装系统组件弹出变更授权密码框，诱骗用户输入管理员密码以完成系统级持久化或钥匙串解锁。
* **真实诱骗原话 / 界面文案**：原文未在本样本内层二进制中提取到二阶段弹窗明文话术。

![阶段 3 实景（同行为序列实拍参考）：macOS 系统授权弹窗，伪装为 `com.apple.*` 系统组件请求更改并要求用户输入密码允许此操作](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 4：二阶段窃密载荷投放与外传（同族动态行为参考）

* **行为序列与强迫交互**：
  1. 本样本静态提取未见明文 C2 域名或窃密提示字符串（仅见 Adobe XMP 命名空间字段）；结合 `Evilcrackz` 破解站 DMG 在野投放统计，二阶段 `/bin/sh` 命令行通常用于远程拉取并执行 AMOS / Poseidon 类 macOS 信息窃密木马，窃取系统钥匙串、浏览器凭据与加密资产后外传至攻击者服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DMG 容器与纯图引导结构**：
  * 磁盘实样 `417,884` 字节（文件头魔数 `78da636018054318`，解包块类型涵盖 `0x2(raw)`、`0x80000005(zlib)`、`0xffffffff` 终止符），解压后文件系统总计 `1,570,816` 字节。
  * 容器确认存在引导背景图（`has_bg_image=true`），且 `dmg.plists` 与 `dmg.scripts` 均为空数组，仅包含 1 个内层 Mach-O，构成典型的「纯背景图社工引导 + 极简二进制加载器」结构。
* **内层 Mach-O 签名与极简符号表**：
  * 签名属性：`code_sig = {signed: false, adhoc: false, certs: [], entitlements: []}`（完全无签名、无临时签名、无公证）。
  * 符号与 API 特征：`sym_count=5`，`objc_classes=[]`、`objc_methods=[]`，唯一导入的关键系统 API 符号为 `_system`，专门用于委托 `/bin/sh` 执行外部命令。
  * 字符串边界：`high_value_strings` 为空，URL 列表仅检出图像元数据的 Adobe XMP 命名空间 `hxxp://ns[.]adobe[.]com/exif/1[.]0/`，二阶段载荷完全依赖 `_system` 运行期拉取。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部独立网页报告链接（本篇为基于本地 MalwareBazaar 实样静态解包取证与同族情报关联的单包独立分析档案）。
* **真实下载样本**：
  * MalwareBazaar 归档样本（标签 `dmg, Evilcrackz, wazusoft`，原始交付文件名 `PlayerSetup.dmg`）：SHA-256 `b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed`（归档包 SHA-256 `d5a01be3a363465eba1329edc7bf87fe290625980e52bb1ad15b3df57fee01e5`）
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Evilcrackz-DMG_b46c7add864f_b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Evilcrackz-DMG_b46c7add864f9bc8.dmg`
  * 原本地解包及加密归档路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b46c7add864f9bc8\b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.dmg`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.zip`
