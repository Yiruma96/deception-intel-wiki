# [sample] AMOS_ComAppleHelper_78642c46（伪造 `com.apple.helper` 苹果命名空间的 macOS 窃密器实样剖析）

* **攻击类型**：密码框诱导 · 冒充 Apple 系统助手组件的恶意 Mach-O 原生二进制（运行期拉起假系统密码弹窗窃取开机口令与凭据）
* **活跃时间与地区**：2026-12-06（MalwareBazaar 捕获） · 面向 macOS 终端用户 · 关联定量指标为单包实样 `6,825,904` 字节（约 6.83 MB）双架构通用胖二进制
* **涉事软件与样本**：
  * **伪装标识与家族**：`com.apple.helper`（Ad-Hoc 临时自签，`adhoc=true`，无 Apple 官方签名证书链） · 所属家族 `AMOS (AtomicStealer)`
  * **样本名称与格式**：`macho_78642c461ed5.bin` · `Mach-O Universal Fat`（`x86_64` + `arm64`，magic `cafebabe00000002`，UPX 加壳）
  * **样本哈希**：SHA-256 `78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d`
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_78642c461ed5_78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_78642c461ed5447a.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（恶意广告与 ClickFix 分发链）

* **行为序列与强迫交互**：
  1. 攻击者依托 AMOS 分发链（包括 ClickFix 诱导页面、仿冒软件下载页或恶意搜索广告）诱导受害者下载并解包运行 6.83 MB 的恶意载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：身份伪装与静态对抗加载

* **行为序列与强迫交互**：
  1. 样本以 `Mach-O Universal Fat` 形态落地，在 CodeDirectory 中直接填报苹果保留命名空间 `com.apple.helper`，但实际为纯 Ad-Hoc 临时签名（无有效证书链），以此冒充 Apple 官方系统助手组件。
  2. 二进制采用 UPX 加壳并结合高熵密文块封装核心逻辑（原分析记录仅链接 `CoreServices` 及 `libc++` 以减少静态特征暴露），将假密码弹窗脚本与外传配置推迟至运行期内存中解密执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与假系统密码框诱骗

* **行为序列与强迫交互**：
  1. 运行期解包后，依据 AMOS 家族动态行为模式，通过 `osascript display dialog` 或原生 `NSAlert` 弹出高仿 macOS 系统认证密码框，以系统助手需要验证身份为由索取本机登录密码。
  2. 对话框在初次展示时保留「Cancel / OK」伪双按钮降低用户防备，点击取消会被循环拦截重弹；用户输入密码后界面伪装校验并可连续弹出以强化可信度，若输错或留空则经本地校验后触发递进报错重输提示，直至拿到正确开机口令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原分析归档记录本样本在 UPX 加密边界内遵循 AMOS 家族动态模式，窗口身份冒充 `com.apple.helper` 系统助手并弹出一行密码输入框与「好 / 取消」按钮，以验证系统身份或允许系统操作为由索取 macOS 登录密码（具体逐字文案未在静态字节中明文暴露）。

![阶段 3 实景（同序列参考 · 初态）：保留 Cancel 与 OK 伪双按钮的高仿 macOS 系统授权弹窗（画面实景：锁图标旁显示“com.apple.audio.driver2 wants to make changes.”与“Enter your password to allow this.”，用户名已填 user，密码框为空，底部有 Cancel 与 OK 按钮）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列参考 · 递进报错态）：本地验密失败后的 System Preferences 风格重输提示框（画面实景：灰色标题栏显示 System Preferences，橙色挂锁图标旁提示“Incorrect password. Please try again. (4/10)”，下方为蓝色边框密码输入框与蓝色 Continue 按钮）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：凭据收割、外传与持久化

* **行为序列与强迫交互**：
  1. 获取真实密码后，载荷按 AMOS 家族典型窃密路径调用 `osascript` 与 `shell` 命令遍历读取 macOS 钥匙串、浏览器 Cookie 与保存密码、加密货币钱包及用户文件。
  2. 窃取数据经加密压缩后回传至 C2 服务器，并尝试写入 `LaunchAgent` 实现持久化驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **文件结构与体积特征**：本地实样 `78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.macho` 体积为 `6,825,904` 字节，magic 为 `cafebabe00000002`（`x86_64` + `arm64` 双架构通用胖二进制）。
* **伪签名与符号屏蔽特征**：元数据记录 `code_sig.signing_id = com.apple.helper`（`adhoc=true`，`certs=[]`），链接框架精简（`CoreServices`）；由于具备 `UPX_PACKED` 加壳与密文封装特性，静态 `api_symbols`、`objc_methods` 与高价值明文字符串均不可见，系统命名空间与无 Apple 开发者证书状态之间的冲突构成核心静态矛盾点。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（捕获日期 `2026-12-06`）
  * 完整 SHA-256：`78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d`
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_78642c461ed5_78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_78642c461ed5447a.macho`
