# [sample] AMOS_CoreImageAgent_3a1ef9d0（仿冒 `CoreImageAgent-1.4.137` 系统守护进程的 macOS 全密文窃密器剖析）

* **攻击类型**：密码框诱导 · 仿冒 Apple 系统图形守护进程的恶意 Mach-O 二进制（全字符串混淆对抗静态检测 + 运行期假系统密码弹窗）
* **活跃时间与地区**：2026-12-06（当日本地归档捕获） · 面向 macOS 终端用户 · 关联定量指标为单包实样 `6,710,672` 字节（约 6.7 MB）双架构通用胖二进制
* **涉事软件与样本**：
  * **伪装标识与家族**：`CoreImageAgent-1.4.137`（Ad-Hoc 本地自签，`version=0x20400, flags=0x2`，无 Apple Developer ID 证书） · 所属家族 `AMOS (AtomicStealer)`
  * **样本名称与格式**：`CoreImageAgent-1.4.137` · `Mach-O Universal Fat`（`arm64` + `x86_64`，magic `cafebabe`，`ncmds=17`）
  * **样本哈希**：SHA-256 `3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb`
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_3a1ef9d0cc9e_3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_3a1ef9d0cc9efbec.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（ClickFix 与假软件下载分发）

* **行为序列与强迫交互**：
  1. 样本依托 AMOS 分发链（如 ClickFix 粘贴命令诱导或假软件下载页面）投递至受害者 macOS 终端，并以 `CoreImageAgent-1.4.137` 模仿 Apple 原生图形处理守护进程命名格式降低用户戒心。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：身份伪装与全密文化静态规避

* **行为序列与强迫交互**：
  1. 二进制在 CodeDirectory 中写入 `CoreImageAgent-1.4.137`，采用与 macOS 系统守护进程高度相似的「名称-版本号」格式，但 `flags=0x2` 表明其仅为纯 Ad-Hoc 临时自签。
  2. 样本仅链接 `dyld`、`libSystem.B.dylib` 与 `libc++.1.dylib`（含 `@loader_path/../Modules`），不直接链接高敏感上层框架，且内部 `16,281` 条字符串被全量替换为高熵 Base64/加密块（可打印字符比例仅 `0.001`），令静态关键词匹配（如 `display dialog`、`dscl`、`Keychain`）失效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与假系统组件更新索密

* **行为序列与强迫交互**：
  1. 尽管静态字符串全量密文化，样本在运行期解密并拉起假系统密码弹窗（由非系统签名的 Ad-Hoc 进程或派生 `osascript` 宿主触发），形成窗口宣称身份与真实进程归属之间的宿主错配。
  2. 按 AMOS 家族动态弹窗交互序列，窗口以系统组件更新或权限配置为由索要登录口令，初次弹窗保留伪双按钮以降低警觉，点击取消或输入错误口令时触发报错重试循环，直至获取真实密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原分析归档记录本样本因全量 Base64 字符串混淆而在静态层无明文文案，按 AMOS 同家族动态行为参考，运行期以系统组件更新或 `CoreImage Agent` 验证名义弹出假系统密码框索取 macOS 登录密码。

![阶段 3 实景（同序列参考 · 初态）：保留 Cancel 与 OK 伪双按钮的高仿 macOS 系统授权弹窗（画面实景：锁图标旁显示“com.apple.audio.driver2 wants to make changes.”与“Enter your password to allow this.”，用户名已填 user，密码框为空，底部有 Cancel 与 OK 按钮）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列参考 · 递进报错态）：本地验密失败后的 System Preferences 风格重输提示框（画面实景：灰色标题栏显示 System Preferences，橙色挂锁图标旁提示“Incorrect password. Please try again. (4/10)”，下方为蓝色边框密码输入框与蓝色 Continue 按钮）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：系统凭据与钱包数据收割

* **行为序列与强迫交互**：
  1. 按 AMOS 家族已知窃密链，成功取得口令后通过 `osascript` 与 `shell` 读取 macOS 钥匙串（Keychain）、Safari/Chrome Cookie 与自动填充凭据以及加密货币钱包数据。
  2. 收集结果打包外传至攻击者 C2 服务端，并尝试建立本地持久化机制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **胖二进制结构与极简链接**：实样 `3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb.macho` 体积 `6,710,672` 字节，magic `cafebabe`（`arm64` + `x86_64` 双架构切片），`ncmds=17`。仅动态链接 `dyld`、`libSystem.B.dylib`、`libc++.1.dylib`，无 ObjC 方法暴露，无上层框架导入。
* **全字符串加密与伪系统签名**：静态元数据 `code_sig.signing_id = CoreImageAgent-1.4.137`（`adhoc=true`、`version=0x20400`、`flags=0x2`）；二进制内抽取 `16,281` 条字符串，`printable_ratio` 仅 `0.001`，抽样均为随机 Base64 样式密文串，未发现明文 URL、路径或 UI 文案，静态分析仅能确认伪系统名自签与全串混淆特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md`）。
* **真实下载样本**：
  * 来源池：本地核验在野归档（捕获日期 `2026-12-06`）
  * 完整 SHA-256：`3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb`
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_3a1ef9d0cc9e_3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_3a1ef9d0cc9efbec.macho`
