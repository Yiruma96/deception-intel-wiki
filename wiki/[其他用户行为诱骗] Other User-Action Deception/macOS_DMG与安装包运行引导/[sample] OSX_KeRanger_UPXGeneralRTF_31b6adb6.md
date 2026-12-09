# [sample] OSX_KeRanger_UPXGeneralRTF_31b6adb6（供应链污染 Transmission 镜像：UPX 加壳 Mach-O 伪装成 General.rtf 文稿）

* **攻击类型**：高危权限诱导 / 供应链投毒 · 合法官方软件镜像供应链劫持（Gatekeeper 信任绕过）、文档后缀伪装、UPX 加壳与延迟触发勒索加密
* **活跃时间与地区**：历史在野样本（Objective-See 样本库收录）· 面向全球下载开源 BitTorrent 客户端 Transmission 2.90 的 macOS 用户 · 具体发案数、感染量与涉案金额未披露
* **涉事软件与样本**：
  * **受污染宿主软件**：开源下载工具 Transmission v2.90 官方磁盘映像（归档同包内含 `KeRanger/Transmission-2.90.dmg`，5,213,026 字节，bzip2 压缩镜像魔数 `425a6831`）
  * **恶意家族**：`OSX.KeRanger`
  * **伪装文件名与载体形态**：`KeRanger/General.rtf`（表面伪装为 RTF 富文本文档，实为 UPX 加壳的 64 位 `x86_64` Mach-O 可执行文件）
  * **签名状态**：内层载荷 `General.rtf` 无证书与签名链（`signed=false`、`adhoc=false`、`certs=[]`、`entitlements=[]`），寄生于带合法开发者签名的官方 `Transmission-2.90.dmg` 同包投递
  * **同家族关联持久化与勒索产物**：`/Library/.kernel`、`/Library/LaunchDaemons/com.apple.terror.plist`、勒索说明 `README_FOR_DECRYPT.txt` / `.rtf`（索要 BTC）
  * **核心载荷哈希**：`31b6adb633cff2a0f34cefd2a218097f3a9a8176c9363cc70fe41fe02af810b9`（归档内路径 `KeRanger/General.rtf`，139,264 字节）
  * **归档包哈希**：`6b592f84ab3121abc7f1111d18886c1819f85476b09759e8afba2088987617aa`（`KeRanger.zip`，含 `3` 项：`General.rtf`、`Transmission-2.90.dmg`、`readme.txt`）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.KeRanger_31b6adb633cf_KeRanger.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.KeRanger_31b6adb633cff2a0.rtf`（解包实样：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\31b6adb633cff2a0\inner_extracted\31b6adb6_General.rtf`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（官方下载渠道供应链投毒）

* **行为序列与强迫交互**：
  1. 攻击者入侵开源下载客户端 Transmission 的官方分发渠道（仿冒或污染 `transmissionbt[.]com` 官方下载镜像），将内置恶意载荷的 `Transmission-2.90.dmg` 推送给正常前来更新或安装软件的 macOS 用户。
  2. 用户基于对知名开源软件官方发布源的信任，下载并挂载该 DMG 磁盘映像。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（主要依赖官方下载页与正版应用名称/图标的供应链信任背书）。

![阶段 1 实景（序列实拍参照）：macOS 侧载与终端命令安装引导参照场景（展示攻击链常见的开发者/软件安装指引与原生认证弹窗形态）](../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：文稿后缀伪装与 Gatekeeper 门禁绕过

* **行为序列与强迫交互**：
  1. 在安装归档/镜像中，恶意可执行体被命名为 `General.rtf`（伪装为普通说明或协议文档），实际文件头为 64 位 Mach-O 可执行二进制，并经过 UPX 压缩加壳以抹除常规静态导入符号与字符串。
  2. 在官方签名包体被信任的环境下，用户完成安装或双击打开伪装成文档的载荷；若在现代 macOS 面对未签名/未公证侧载载荷，系统会弹出「Not Opened」拦截警告，典型侧载绕过流程还会进一步引导用户前往「隐私与安全性」点击「仍要打开」以放行执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方独立文字话术。

![阶段 2 实景（官方系统拦截态参照）：macOS Gatekeeper 阻断未公证应用默认警告弹窗（标题 `"Example App" Not Opened`，提示 Apple 无法验证其不含恶意软件，提供「Done」与「Move to Trash」按钮）](../../assets/samples/macos/ref_official_apple_not_opened_alert.png)

![阶段 2 实景（官方系统绕过路径参照）：macOS「隐私与安全性（Privacy & Security）」设置面板中显示被阻止提示及「Open Anyway（仍要打开）」放行按钮](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 3：静默落地与后台持久化（无显式交互弹窗）

* **行为序列与强迫交互**：
  1. 按 `OSX.KeRanger` 家族既有动态行为特征，载荷执行后不弹出任何可见交互对话框，让用户误以为只是正常安装了 Transmission 或打开了普通文档。
  2. 恶意程序随后在后台静默落地 `/Library/.kernel` 副本，并创建 `/Library/LaunchDaemons/com.apple.terror.plist`（仿冒 Apple 官方 `com.apple.*` 命名格式），以高权限守护进程方式驻留系统实现开机自启。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（载荷运行初期以完全静默潜伏为主，未向用户展示显式诱骗文案）。

#### 阶段 4：延迟潜伏与全盘勒索加密收割

* **行为序列与强迫交互**：
  1. 驻留后进入约 72 小时（3 天）的延迟潜伏期，以规避即时沙箱检测并将加密时机与软件安装行为剥离。
  2. 计时到期后，后台守护进程开始遍历加密用户个人目录中的文档与数据文件（追加 `.encrypted` 后缀），并在桌面或目录内投放 `README_FOR_DECRYPT.txt` / `.rtf` 勒索说明文件，要求受害者支付比特币（BTC）换取解密。

*(注：本地二进制 `General.rtf` 经 UPX 加壳导致符号表与明文行为串被剥离，本地字节层直接证实了“`.rtf` 文件名伪装 + 64 位 Mach-O + UPX 壳 + 无签名 + 同包 `Transmission-2.90.dmg`”；72 小时计时器、`/Library/.kernel` 与 `com.apple.terror.plist` 落地路径以及加密勒索细节系依据 `OSX.KeRanger` 同家族公开动态行为特征补齐。)*

---

### 真实样本静态逆向与代码对抗特征

* **UPX 加壳与 Mach-O 结构伪装**：
  * 本地实测 `KeRanger/General.rtf` 大小为 `139,264` 字节，文件魔数为 `0xcffaedfe`（64 位 `x86_64` Mach-O，`ncmds=5`），并非真正的 RTF 文本文档。
  * 代码段文本头可见 `__PAGEZERO`、`__TEXT`、`__LINKEDIT` 及 `UPX!` 加壳标记（`runtimes=["UPX_PACKED"]`），`sym_count=0`，导入 API、Objective-C 类与方法列表全空，高价值行为明文串为空，仅暴露唯一参考 URL：`hxxp://upx[.]sf[.]net`。
* **无签名与供应链同包共存特征**：
  * `General.rtf` 静态签名链与 Entitlements 均为空（`signed=false`、`adhoc=false`、`certs=[]`、`entitlements=[]`）。
  * 同归档内并存 `KeRanger/Transmission-2.90.dmg`（`5,213,026` 字节，文件魔数 `425a6831` 即 bzip2 压缩的 DMG 磁盘映像）及 `KeRanger/readme.txt`，清晰还原了恶意二进制寄生于正规客户端分发容器内同步投递的形态。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立新增外部网页报告（本篇基于本地 Objective-See 样本库实样静态逆向与既有家族行为档案重构）。
* **真实下载样本**：
  * 核心载荷 SHA-256：`31b6adb633cff2a0f34cefd2a218097f3a9a8176c9363cc70fe41fe02af810b9`（`KeRanger/General.rtf`）
  * 归档包 SHA-256：`6b592f84ab3121abc7f1111d18886c1819f85476b09759e8afba2088987617aa`（`KeRanger.zip`）
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.KeRanger_31b6adb633cf_KeRanger.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.KeRanger_31b6adb633cff2a0.rtf`
  * 本地解包实样路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\31b6adb633cff2a0\inner_extracted\31b6adb6_General.rtf`
