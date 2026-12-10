# [sample] MacStealer_SignedUPXGoldenPDF_2bbf495c（有效 Apple 开发者签名 + UPX 加壳 + 假 PDF 标识 com.golden.pdf 窃密载荷）

* **攻击类型**：密码框诱导 · 滥用合法 Apple 开发者证书签名与 UPX 加壳穿透 Gatekeeper 后的假系统密码框窃密
* **活跃时间与地区**：2025–2026 年 · 跨地区在野分发（MalwareBazaar 收录样本；原档案未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`SignedUPX-MacStealer`
  * **伪装标识与证书链**：CodeDirectory `signing_id` 为 `com.golden.pdf`（伪装 PDF 文档阅读/处理工具）；携带真实有效 Apple 开发者签名证书链 `Apple Certification Authority` → `Developer ID Certification Authority` → `Developer ID Application: Cameron Oreglia (2WC2M4GJJ3)`（`signed=true`，`adhoc=false`）
  * **载荷形态与加壳**：`Mach-O x86_64`（魔数 `cffaedfe`，`993,120` 字节，`ncmds=7`，`sym_count=0`，`runtime=UPX_PACKED`）
  * **核心载荷 SHA-256**：`2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893`
  * **外层归档 SHA-256**：`a1c0349afdfe314a21d07f116b8c05494889570ab759a8ba97c86a45623e290a`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/SignedUPX-MacStealer_2bbf495c59ca_2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.zip`；解包载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/SignedUPX-MacStealer_2bbf495c59ca107e.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假 PDF 工具标识伪装与有效开发者签名投递

* **行为序列与强迫交互**：
  1. 攻击者将 `993,120` 字节的 `x86_64` Mach-O 载荷签名为 `com.golden.pdf`，面向用户伪装为文档/PDF 阅读类工具进行投递。
  2. 与绝大多数采用 Ad-Hoc 临时签名的窃密器不同，该样本使用有效的苹果开发者证书 `Developer ID Application: Cameron Oreglia (2WC2M4GJJ3)` 完成代码签名（`adhoc=false`），借此在视觉信任层面伪装正规商业签名软件。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本阶段具体诱骗话术（外层投递网页或 DMG 文案未随单包 Mach-O 留存）。

#### 阶段 2：穿透 Gatekeeper 与内存中 UPX 脱壳执行

* **行为序列与强迫交互**：
  1. 携带有效 Apple Developer ID 证书链使载荷在用户双击运行时得以规避传统“无法验证开发者”的未签名拦截提示，直接进入执行阶段。
  2. 二进制主体采用 UPX 压缩加壳（`runtime=UPX_PACKED`，全量符号与导入表被剥离），同时在 Entitlements 中声明 `com.apple.security.cs.allow-unsigned-executable-memory` 与 `com.apple.security.cs.disable-library-validation`，为运行期在内存中自解压释放并执行未签名恶意代码扫清硬性限制。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本阶段具体话术。

![阶段 2 实景（同序列准入参照 · 有效 Apple Developer ID 签名零拦截穿透 Gatekeeper）：Objective-See What's Your Sign 签名核验界面显示应用携带有效 Apple Developer ID 签名链并完成公证（validly signed & notarized, Signer: Apple Dev-ID），借合法开发者信任免除未签名警告](../../../../assets/samples/macos/ref_lab_objsee_valid_apple_devid_signed.png)

#### 阶段 3：伪双按钮假系统授权框与输错递进重弹（同家族序列参照）

* **行为序列与强迫交互**：
  1. 在同家族基于内存脱壳的 MacStealer 交互序列中，载荷脱壳后通常调起仿 macOS `SecurityAgent` / `System Preferences` 样式的认证弹窗，以打开受保护文档或完成系统安全校验为由索要登录口令。
  2. 初次弹窗常刻意保留 `Cancel` 与 `OK` 双按钮以模拟原生系统认证窗口并降低戒心，但点击取消会被循环拦截重弹；若用户留空或输入错误口令，经本地验密后弹窗即切换为 `Incorrect password. Please try again.` 递进提示态迫使用户交出真实密码。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本样本解壳后的逐字弹窗文案（因 UPX 加壳阻断，静态字节中 `high_value_strings` 与 `api_symbols` 均不可读；同序列伪双按钮初态及输错递进重弹态参照见下方实景图）。

![阶段 3 实景 1（同序列行为参照 · 初态保留 `Cancel / OK` 伪双按钮的高仿系统授权框）：macOS 系统授权弹窗在锁图标旁显示进程请求更改并提示输入密码允许操作，已预填用户名并留空密码框，底部同时保留 Cancel 与 OK 双按钮以仿冒原生 SecurityAgent 对话框](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景 2（同序列行为参照 · 验密失败后的递进重输报错提示框）：macOS System Preferences 风格灰色弹窗在橙色挂锁旁显示“Incorrect password. Please try again. (4/10)”，下方为蓝色边框密码输入框与蓝色 Continue 按钮，迫使用户提交真实开机密码](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：窃密收割与外传（同家族动态行为推断）

* **行为序列与强迫交互**：
  1. 依据归档情报与同家族动态行为链，载荷在内存解壳并取得登录密码后，随即解锁钥匙串并采集浏览器凭据及加密钱包数据向外回传。
  2. 受限于 UPX 加壳与静态分析边界，本样本具体窃密文件清单、C2 外传地址及是否写入 `LaunchAgents` 持久化项无法从当前未脱壳字节中直接读取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **有效苹果开发者证书链与虚假应用标识**：
  * `Mach-O x86_64`（`993,120` 字节，魔数 `cffaedfe`），`signed=true`、`adhoc=false`，`signing_id=com.golden.pdf`。
  * 完整证书链：`Apple Certification Authority` → `Developer ID Certification Authority` → `Developer ID Application: Cameron Oreglia (2WC2M4GJJ3)`。
* **允许内存解壳的高危 Entitlements 组合**：
  * `com.apple.security.cs.allow-unsigned-executable-memory`
  * `com.apple.security.cs.disable-library-validation`
  * 上述权限组合使带有效签名的壳程序得以在 hardened runtime 下合法分配可执行内存并加载脱壳后的未签名载荷。
* **UPX 二进制加壳特征与静态边界**：
  * `ncmds=7`、`sym_count=0`、`runtime=UPX_PACKED`；二进制明文包含 UPX 壳签名串 `$Info: This file is packed with the UPX executable packer http://upx.sf.net $`、变形压缩段（如 `/usr/lib/dy...`）以及证书链校验地址 `https://www.apple.com/appleca/0`（二者均为加壳器与签名链固有元数据，非恶意 C2）。
  * 加壳使 `api_symbols`、`objc_classes`、`objc_methods` 与 `high_value_strings` 在静态层面近乎完全不可见（仅残留极少量 Go 运行时符号如 `sync/atomic.(*Value).Loa`），具体弹窗逐字文本与外传 IOC 需经内存脱壳或沙箱动态捕获确认。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇基于 MalwareBazaar 在野捕获实样及关联事件 `Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发` 逆向整理）。
* **真实下载样本**：
  * MalwareBazaar 样本检索：[2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893](https://bazaar.abuse.ch/sample/2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893/)
  * 核心载荷 SHA-256：`2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893`（外层归档 SHA-256：`a1c0349afdfe314a21d07f116b8c05494889570ab759a8ba97c86a45623e290a`）
  * 本地样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/SignedUPX-MacStealer_2bbf495c59ca_2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.zip`
  * 本地解包载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/SignedUPX-MacStealer_2bbf495c59ca107e.macho`
