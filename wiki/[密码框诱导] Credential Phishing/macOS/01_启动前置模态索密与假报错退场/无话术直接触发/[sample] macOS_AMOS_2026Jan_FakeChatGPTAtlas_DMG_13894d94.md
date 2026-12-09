# [sample] macOS_AMOS_2026Jan_FakeChatGPTAtlas_DMG_13894d94（2026-01-19 AMOS 仿冒 OpenAI 智能体浏览器 ChatGPT_Atlas.dmg 实样）

* **攻击类型**：密码框诱导（macOS 假系统模态密码框）· 热点 AI 浏览器品牌仿冒 DMG + 引导右键绕过 Gatekeeper 窃密
* **活跃时间与地区**：2026-01-19 首次捕获 · 蹭 OpenAI 推出的 macOS 智能体浏览器 **ChatGPT Atlas** 首发热度，针对尝鲜开发者与办公人群精准投毒 · 压缩 DMG 仅 `266,327` 字节（解压后 `1,255,424` 字节，远小于正常百兆级官方浏览器安装包；未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **伪装交付文件名**：`ChatGPT_Atlas.dmg`（266,327 字节 zlib 压缩 DMG，解压后 1,255,424 字节，含背景诱导图）
  * **仿冒目标与包配置**：仿冒 OpenAI 智能体浏览器 **ChatGPT Atlas**；`Info.plist` 中 `CFBundleExecutable = "ChatGPT_Atlas"`、`LSUIElement = false`
  * **恶意家族**：`AMOS`（`Atomic macOS Stealer` / `AmosStealer`；MalwareBazaar 标签：`AmosStealer`、`dmg`）
  * **签名与标识**：外层 DMG 未公证；内层 3 个 Mach-O sliver（`x86_64` × 2 + `arm64`）均为 Ad-Hoc 临时签名，`signing_id = "ChatGPT_Atlas-55554944b3b789814bcf4647b34ebcbf0fdf4a48"`（`adhoc = true`、`certs = []`、`entitlements = []`，缺失 `OpenAI, L.L.C.` 官方签名与公证）
  * **高危能力与 API**：内层 stub 仅导入 `_system`，配合 DMG 背景图引导绕过 Gatekeeper 后触发二阶段弹框与钥匙串、浏览器凭据、API 密钥窃密
  * **样本 SHA-256**：`13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77`
  * **归档包 SHA-256**：`05d898dd6a63ad4ccbdddcf4d9f62c2ef9b63091179ace479db90af8f0859a21`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_13894d9441c7_13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_13894d9441c78486.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：AI 热点品牌仿冒与搜索引擎/社媒引流

* **行为序列与强迫交互**：
  1. 攻击者紧跟 OpenAI 推出 macOS 智能体浏览器 **ChatGPT Atlas** 的市场热度，搭建仿冒官网或投放搜索广告与社媒引流链接。
  2. 诱骗早期尝鲜开发者与办公人员下载体积仅 266 KB 的假安装包 `ChatGPT_Atlas.dmg`（正版桌面浏览器安装包通常超过百兆字节且带有 `OpenAI, L.L.C.` 官方公证）。
* **真实诱骗原话 / 界面文案**：原文未披露引流落地页的具体网页文案。

#### 阶段 2：DMG 背景图指导右键「打开」绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 受害者双击挂载 `ChatGPT_Atlas.dmg` 后，Finder 窗口直接呈现内嵌的背景诱导图（`has_bg_image = true`）。
  2. 背景图通过两张圆角步骤卡片和弧形指示箭头，明确指导受害者不要直接双击，而是先右键点击图标、再选择「Open（打开）」，以此手动绕过 macOS Gatekeeper 对未公证应用的安全拦截。
* **真实诱骗原话 / 界面文案**：

> **【DMG 安装背景图界面文案（本样本实提原图）】**
> * `"1 step Right click"`（“第 1 步 右键点击”）
> * `"2 step Click “Open”"`（“第 2 步 点击‘打开’”）

![阶段 2 实景（本样本实提 DMG 背景原图）：macOS DMG 安装背景图左侧包含两个圆角步骤卡片分别标注 1 step Right click（带鼠标指针图标）与 2 step Click “Open”（带手型点击图标），上方一条弧形灰色箭头指向右侧的圆角正方形应用图标位置](../../../../assets/samples/macos/13894d9441c7_dmg_background.png)

#### 阶段 3：启动 Stub 并弹出前置系统模态假密码框

* **行为序列与强迫交互**：
  1. 受害者按提示右键打开 `ChatGPT_Atlas` 后，内层 3 架构 stub 通过 `_system` 拉起二阶段 `AMOS` 载荷。
  2. 依据 `AMOS` 同家族交互序列，恶意程序在展示浏览器界面之前先行弹出仿冒 `System Preferences`（系统设置）或安装授权的模态密码框，以完成安装设置或账户验证为由索取 macOS 登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 启动后弹出原生样式隐藏回显密码框，借 ChatGPT Atlas 安装设置授权或系统安全组件校验名义要求用户输入 macOS 登录密码（内层 Mach-O 为无明文字符串 stub，以下配图为同家族序列真实系统权限密码框界面参照）。
>
> **【同家族序列参照界面文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。输入您的密码以允许此操作。”）

![阶段 3 实景（同家族序列真实界面参照）：AMOS 在展示任何真实应用主界面之前先行弹出灰色系统样式模态口令框，附橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为隐藏回显密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：钥匙串、浏览器凭据与开发者 API 密钥窃密外传

* **行为序列与强迫交互**：
  1. 依据 `AMOS` 同家族二阶段窃密链，程序获取开机密码后进一步提取 macOS 钥匙串（Keychain）、浏览器 Cookie 与保存凭据、加密钱包及开发者本地 API 密钥和文档。
  2. 窃取数据打包为 ZIP 后通过 `curl` 等外传通道上传至 C2 服务器（本样本静态层未包含明文 C2 URL）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：假「版本不兼容/缺少组件」报错退场掩护

* **行为序列与强迫交互**：
  1. 依据 `AMOS` 同家族退场掩护序列，在后台打包外传钥匙串与敏感数据后，前台故意弹出伪造的兼容性错误页面，假装安装包因缺少组件或扩展而无法在当前系统运行。
  2. 借此消除尝鲜用户未能看到 `ChatGPT Atlas` 主界面的怀疑，完成静默退场掩护。
* **真实诱骗原话 / 界面文案**：

> **【同家族序列参照界面文案】**
> * `"Please click the ▶ button on the top bar to continue. The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing. Launching the \"Compatibility Wizard\" with ▶ (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions."`（“请点击顶栏的 ▶ 按钮继续。由于兼容性问题无法打开该文件，这通常发生在缺少所需组件或扩展时。使用 ▶（或 ⌘+R）启动‘兼容性向导’将解决该问题，它将自动安装最新组件和所需扩展。”）

![阶段 5 实景（同家族序列真实界面参照）：后台窃密完成后前台弹出白底假兼容性报错页面，顶部提示点击顶栏按钮继续，正文称文件因缺少组件或扩展无法打开并引导按快捷键启动 Compatibility Wizard，页面无实体按钮](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **外层 DMG 与容器结构**：zlib 压缩 DMG（魔数 `78da`），压缩体积 `266,327` 字节，解压后 `1,255,424` 字节；含自定义背景引导图（`has_bg_image = true`）。
* **应用包 `Info.plist` 元数据**：`CFBundleExecutable = "ChatGPT_Atlas"`、`LSUIElement = false`；静态文本扫描命中 Apple 标准 plist DTD 声明（`http://www.apple.com/DTDs/PropertyList-1.0.dtd`）。
* **内层 Mach-O 多架构 Stub**：共提取出 3 个 Mach-O sliver（`x86_64` × 2 + `arm64`），符号表规模极精简（`sym_count` 为 `15` / `16`）；`api_symbols` 仅导入 `["_system"]`，`objc_classes = []`、`objc_methods = []`。
* **签名与极简对抗特征**：`code_sig.signing_id = "ChatGPT_Atlas-55554944b3b789814bcf4647b34ebcbf0fdf4a48"`，`adhoc = true`，`certs = []`，`entitlements = []`；`scripts = []`、`urls = []`、`high_value_strings = []`，通过超小体积无公证 stub + 背景图社工引导绕过 Gatekeeper 实现投递与静态规避。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本档案基于本地捕获样本与 MalwareBazaar 情报归档整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：[AMOS `13894d9441c78486` 样本页](https://bazaar.abuse.ch/sample/13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77/)
  * 样本 SHA-256：`13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77`（加密归档包 SHA-256：`05d898dd6a63ad4ccbdddcf4d9f62c2ef9b63091179ace479db90af8f0859a21`）
  * 本地总库加密包路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_13894d9441c7_13894d9441c784862e899a88bdbe6dd206c86c0f3a4fa08c1610a44aa40fdc77.zip`
  * 本地总库解包载荷路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_13894d9441c78486.dmg`
