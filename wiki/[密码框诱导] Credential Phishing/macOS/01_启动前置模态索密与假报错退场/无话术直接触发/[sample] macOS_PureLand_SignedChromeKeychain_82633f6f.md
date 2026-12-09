# [sample] macOS_PureLand_SignedChromeKeychain_82633f6f（持有有效 Apple 开发者签名的 MUCKE N.S. DOO PureLand 安装器窃密样本）

* **攻击类型**：macOS 密码框诱导与静默窃密（Credential Phishing / Infostealer）· 合法 Apple Developer ID 签名绕过 Gatekeeper + 伪装安装器窃取钥匙串与 Exodus 加密钱包
* **活跃时间与地区**：归档自 Objective-See 本地恶意样本库（`2026-12-07` 核验） · 针对 macOS 桌面端及加密货币钱包用户（原文未披露具体受害人数与涉案金额）
* **涉事软件与样本**：伪装应用 `PureLand / Installer.app`（可执行路径 `PureLand/Installer.app/Contents/MacOS/Installer`，体积 `459,248` 字节，Mach-O Universal Fat / x86_64）；Bundle ID `com.example.www`（`LSUIElement=None`）；签名证书 `Developer ID Application: MUCKE N.S. DOO (XFQL4XQZYW)`（由 `Apple Developer ID CA` 签发）；恶意家族 `PureLand`（关联主事件：`[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包`）；硬编码 C2 `hxxp://193[.]168[.]141[.]107:8888/`、出口 IP 查询接口 `hxxps://api[.]ipify[.]org/`；样本 SHA-256 `82633f6fec78560d657f6eda76d11a57c5747030847b3bc14766cec7d33d42be`（归档包 SHA-256 `5783c74124b1d8712e1b9ced9a1822f35822228ad0b0797a5232f0a7aa5f9305`）；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/PureLand_82633f6fec78_PureLand.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/PureLand_82633f6fec78560d.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：合法签名穿透 Gatekeeper 准入

* **行为序列与强迫交互**：
  1. 攻击者将窃密载荷打包为外观呈通用软件安装器的 `Installer.app` 投递给受害者。
  2. 由于载荷携带由 `Apple Developer ID CA` 签发的有效开发者证书 `Developer ID Application: MUCKE N.S. DOO (XFQL4XQZYW)`，用户双击运行即可直接穿透 Gatekeeper 检查，不会触发“无法验证开发者”的拦截告警。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（同序列参照）：持有有效 Apple Developer ID 开发者签名时系统核验放行穿透 Gatekeeper](../../../../assets/samples/macos/ref_lab_objsee_valid_apple_devid_signed.png)

#### 阶段 2：前置系统模态密码框诱导输入口令

* **行为序列与强迫交互**：
  1. 按同族动态行为序列，安装器启动后不展示正常安装界面，而是借助 `osascript`（`with administrator privileges`）或系统认证面板形态弹出置顶模态密码框。
  2. 对话框以安装初始化或安全组件变更授权名义要求用户输入登录/钥匙串密码，点击确认后无安装成功反馈，程序转入后台静默执行。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照界面文案 · 假系统授权弹窗】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。输入您的密码以允许此操作。”）

![阶段 2 实景（同序列参照）：启动首屏即弹出 System Preferences 模态密码框索取系统口令](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：文件系统枚举与钱包/钥匙串数据定向收集

* **行为序列与强迫交互**：
  1. 载荷通过 `std::__fs::filesystem::directory_iterator` 与存在性探测函数遍历用户本地目录。
  2. 调用 `searchExodus` 等内部例程检索 `/Library/Application Support/Exodus/exodus[.]wallet/` 加密钱包目录；另据情报档案关联，该家族还会读取浏览器配置并调用 `security find-generic-password -ga 'Chrome' | awk '{print $2}'` 导出 Chrome Safe Storage 主密钥（注：本地字节静态字符串直接证实为 Exodus 钱包定向检索）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：硬编码 IP 外传与假兼容性报错退场

* **行为序列与强迫交互**：
  1. 载荷先请求 `hxxps://api[.]ipify[.]org/` 获取受害主机公网出口 IP。
  2. 随后通过内置 `libcurl.4` 将收集到的钱包及敏感数据以 HTTP POST 直连发送至硬编码 IP C2 `hxxp://193[.]168[.]141[.]107:8888/`，以此避开基于域名的 DNS 监测与黑名单拦截（静态未见 LaunchAgent 持久化符号，呈一次性窃密后退出特征）。
  3. 按同族退场掩护序列，前台同步弹出假「版本不兼容/缺少组件」报错提示，使受害者误以为安装包损坏或系统不兼容而停止深究。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照界面文案 · 退场掩护兼容性报错页】**
> * `"Please click the ▶️ button on the top bar to continue."`（“请点击顶部栏的 ▶️ 按钮以继续。”）
> * `"The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing. Launching the \"Compatibility Wizard\" with ▶️ (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions."`（“由于兼容性问题，无法打开该文件。这通常在缺少必需组件或扩展时发生。使用 ▶️（或 ⌘+R）启动‘兼容性向导’将解决此问题，它会自动安装最新组件和所需扩展。”）

![阶段 4 实景（同序列参照）：后台外传数据后弹出假兼容性报错页消除受害者怀疑](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **二进制格式与签名特征**：实测文件 `459,248` 字节，Magic 为 `cafebabe00000002`（Mach-O Universal Fat，x86_64 切片含 `ncmds=19`、`sym_count=1927`），未加壳且符号表完整可读，`LSUIElement=None`；携带有效签名链 `Developer ID Application: MUCKE N.S. DOO (XFQL4XQZYW)`（由 `Apple Developer ID CA` 签发），但 Bundle ID 仍为占位测试串 `com.example.www`。
* **导入符号与 C++ 内部函数**：链接 `libcurl.4` 框架用于 HTTP(S) 外传；导入标准库目录遍历符号 `__ZNSt3__14__fs10filesystem18directory_iteratorC1ERKNS1_4pathE` 与 `__Z11demo_existsRKNSt3__14__fs10filesystem4pathENS1_11file_statusE`；包含钱包定向检索函数 `__Z12searchExodusNSt3__112basic_stringIcNS_11char_traitsIcEENS_9allocatorIcEEEE`。
* **明文路径、IOC 与证据边界**：二进制明文直接可见 `/Library/Application Support/Exodus/exodus[.]wallet/`、`hxxps://api[.]ipify[.]org/` 及 `hxxp://193[.]168[.]141[.]107:8888/`；本地字节静态提取中未见 `find-generic-password`、`Chrome` 或 `osascript` 弹窗原文字符串，相关假密码框交互与 Chrome 钥匙串导出行为属于同族动态特征与关联情报记录。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页报告（本篇基于 ObjectiveSee_Local 单包实样逆向与档案归档整理）
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local` · 样本 SHA-256：`82633f6fec78560d657f6eda76d11a57c5747030847b3bc14766cec7d33d42be`（归档 SHA-256：`5783c74124b1d8712e1b9ced9a1822f35822228ad0b0797a5232f0a7aa5f9305`）
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/PureLand_82633f6fec78_PureLand.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/PureLand_82633f6fec78560d.bin`
