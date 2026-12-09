# [sample] APT28 macOS 首阶段捆绑加载器 OSX.Komplex（binder / 2a06f142）

* **攻击类型**：国家级 APT 定向间谍软件投递（macOS 无签名首阶段捆绑加载器 + 系统更新同名 LaunchAgent 持久化驻留）
* **活跃时间与地区**：2016 年 9 月起由 Unit 42 公开披露 · 靶向外交机构、航天规划与特定社会活动人士等 macOS 终端目标 · 原档案未披露具体发案起数、感染总量或涉案金额。
* **涉事软件与样本**：
  * **威胁组织与恶意家族**：APT28（Sofacy）/ `OSX.Komplex`
  * **归档组件清单（`Komplex.zip`）**：首阶段载荷 `Komplex/binder`（实测 `1,766,908` 字节 x86_64 Mach-O）、第二 Mach-O 组件 `Komplex/kextd`（`89,116` 字节，SHA-256 前缀 `227b7fe4...`）及 `Komplex/readme.txt`
  * **系统持久化伪装名**：`/Users/Shared/com.apple.updates.plist`、`~/Library/LaunchAgents/com.apple.updates.plist`（同族报告亦见 `apple_update.plist` 命名）
  * **硬编码外联探测与 DTD 字符串**：`http://www.google.com`、`http://www.iec.ch`、`http://www.apple.com/DTDs/PropertyList-1.0.dtd`
  * **签名证书**：无代码签名证书与公证信息（`code_sig.signed=false`，`signing_id`、Entitlements 与证书列表均为空）
  * **高危系统符号与框架**：`CoreFoundation`、`Foundation`、`libobjc.A`、`_OBJC_CLASS_$_NSTask`、`_system`、`_dlopen`、`launchctl`
  * **样本哈希**：核心载荷 `Komplex/binder` SHA-256 `2a06f142d87bd9b66621a30088683d6fcec019ba5cc9e5793e54f8d920ab0134`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.Komplex_2a06f142d87b_Komplex.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.Komplex_2a06f142d87bd9b6.bin`（本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/2a06f142d87bd9b6/inner_extracted/2a06f142_binder`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：鱼叉邮件投递与文档捆绑伪装接触

* **行为序列与强迫交互**：
  1. 根据 Unit 42 针对 APT28 `OSX.Komplex` 家族的公开披露背景，攻击者面向外交及社会活动人士目标，通过鱼叉邮件或定向链接投递内含恶意 `.app` 与诱饵 PDF 的捆绑压缩包或 DMG 镜像，将执行体伪装为地缘政治主题文档或 PDF 图标以诱导点击。
  2. 在本地落盘归档 `Komplex.zip` 中，实测解出核心加载器 `Komplex/binder`、第二 Mach-O 组件 `Komplex/kextd` 及 `Komplex/readme.txt`（该归档仅包含载荷与说明文件，未打包诱饵 PDF 原件）。
* **真实诱骗原话 / 界面文案**：原文与本地实样归档未收录鱼叉邮件正文或诱饵 PDF 标题原话；实测二进制中明文可见 `http://www.iec.ch`（国际电工委员会域名）与 `http://www.google.com` 等探测/主题字符串线索。

#### 阶段 2：无签名加载器执行与掩护界面呈现

* **行为序列与强迫交互**：
  1. 由于 `Komplex/binder` 为未签名、未公证的 x86_64 Mach-O 二进制（`signed=false`），目标终端若启用 Gatekeeper 拦截，首次运行需依赖用户右键“打开”确认放行。
  2. 按同族公开行动行为特征，用户双击捆绑应用后，前台仅调用系统预览全屏打开正常诱饵 PDF 文档，不渲染任何自绘弹窗、安全警告或交互按钮；恶意加载器则同步在后台静默执行。
* **真实诱骗原话 / 界面文案**：本样本未在二进制中自绘诱骗弹窗或提示按钮；前台仅依托同族诱饵文档阅读界面作为掩护。

#### 阶段 3：系统更新马甲持久化与子进程加载

* **行为序列与强迫交互**：
  1. 加载器通过导入符号 `_OBJC_CLASS_$_NSTask` 与 `_system` 创建子进程执行内嵌 Shell 脚本，并结合 `_dlopen` 实现运行时动态加载后续模块。
  2. 内嵌脚本在当前用户目录创建 `~/Library/LaunchAgents/` 文件夹，将伪装为苹果系统更新组件名的 `/Users/Shared/com.apple.updates.plist` 复制至 `$HOME/Library/LaunchAgents/`，并调用 `launchctl load -w ~/Library/LaunchAgents/com.apple.updates.plist` 建立登录自启持久化驻留。
* **真实诱骗原话 / 界面文案**：

> **【持久化配置伪装标识】**
> * `com.apple.updates.plist`（借用 `com.apple.*` 苹果系统更新命名格式掩盖后台自启任务）

#### 阶段 4：后台二阶段加载与远控回连

* **行为序列与强迫交互**：
  1. 完成 `LaunchAgents` 自启注册后，`Komplex` 持久化服务在系统启动或定时周期内激活，配合同包组件 `Komplex/kextd`（`89,116` 字节）及二阶段载荷（据 Unit 42 披露用于回连 C2 并支撑后续文档搜集与间谍监控，与 APT28 `XAgent` 共同构成 macOS 杀伤链）。
  2. 本地二进制静态提取中未直接见完整 C2 控制域名明文，仅检出连通性探测/主题域名 `http://www.google.com` 与 `http://www.iec.ch`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 二进制基础属性与归档结构**：
  * `Komplex/binder` 实测为 64 位 `x86_64` Mach-O（魔数 `cffaedfe`，`CPUTYPE=0x01000007`），文件大小 `1,766,908` 字节，`ncmds=17`，`sym_count=484`；`code_sig.signed=false`，无 `signing_id`、无 Entitlements、无签名证书链。
  * 同包 `Komplex.zip` 共含三个成员：`Komplex/binder`（`1,766,908` 字节）、`Komplex/kextd`（`89,116` 字节，SHA-256 前缀 `227b7fe4...`）与 `Komplex/readme.txt`。
* **链接框架与导入符号**：
  * 链接系统框架 `CoreFoundation`、`Foundation` 与 `libobjc.A`。
  * 导入关键执行与加载符号：`_OBJC_CLASS_$_NSTask`（子进程创建）、`_system`（Shell 命令执行）与 `_dlopen`（运行时动态加载）。
* **明文内嵌 LaunchAgent 持久化脚本与 URL 字符串**：
  ```sh
  mkdir -p ~/Library/LaunchAgents/ &> /dev/null
  cp /Users/Shared/com.apple.updates.plist $HOME/Library/LaunchAgents/
  launchctl load -w ~/Library/LaunchAgents/com.apple.updates.plist
  ```
  * 二进制字符串常量中检出 `http://www.google.com`、`http://www.iec.ch` 以及 Apple Property List DTD 定义 URL `http://www.apple.com/DTDs/PropertyList-1.0.dtd`。
* **静态分析边界说明**：本地静态字节核验直接证实了 `Komplex/binder` 的未签名 `x86_64` Mach-O 结构、导入符号、内嵌持久化 Shell 脚本及 `com.apple.updates.plist` 伪装名；归档内未附带诱饵 PDF 原件，亦未在 `binder` 中检出浏览器/钱包凭据或 TCC/钥匙串读取特征，诱饵 PDF 展示与 C2 回连细节系结合 Unit 42 同族公开披露背景补充。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unit 42: Sofacy's 'Komplex' OS X Trojan](http://researchcenter.paloaltonetworks.com/2016/09/unit42-sofacys-komplex-os-x-trojan/)
* **真实下载样本**：
  * 主载荷 `Komplex/binder` SHA-256：`2a06f142d87bd9b66621a30088683d6fcec019ba5cc9e5793e54f8d920ab0134`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.Komplex_2a06f142d87b_Komplex.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.Komplex_2a06f142d87bd9b6.bin`（本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/2a06f142d87bd9b6/inner_extracted/2a06f142_binder`；关联母事件档案：`[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md`）
