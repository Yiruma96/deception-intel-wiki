# [sample] Banshee 仿冒 Chrome Ad-Hoc 双架构极简全密文 Mach-O 窃密样本（Chrome_6.53 / f3309b78）

* **攻击类型**：密码框诱导 · macOS 窃密器（Banshee Stealer 家族，Ad-Hoc 伪造浏览器签名标识 + 编译期全字符串加密 + 运行时经 `_popen` 调用脚本触发高仿系统密码框并本地验密窃密）
* **活跃时间与地区**：2026-12-03 捕获首发（档案整理于 2026-12-06） · 面向 macOS 桌面用户的浏览器更新包伪装分发 · 单包实样未披露具体感染量与涉案金额
* **涉事软件与样本**：伪装文件名 `Chrome_6.53`（仿冒 Google Chrome 更新/安装包）；恶意家族 `Banshee`（Banshee Stealer）；二进制格式 Mach-O Universal Fat 双架构（`x86_64 + arm64`，`235,504` 字节）；代码签名 Ad-Hoc（`flags=0x2`，`adhoc=true`，`CodeDirectory` 标识伪造为 `Chrome-55554944d75614fff18d3265bee868443f9285e3`，`entitlements` 与 `certs` 为空）；外部依赖仅链接 `dyld`、`libSystem.B`、`libc++.1`（无 ObjC 类与动态框架依赖）；SHA-256：`f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff`（本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Banshee_f3309b78a408_f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Banshee_f3309b78a408a62d.macho`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Chrome 更新包投递与运行入口

* **行为序列与强迫交互**：
  1. 攻击者将体积压缩至 `235,504` 字节的极简通用双架构（`x86_64 + arm64`）C++ Mach-O 二进制命名为 `Chrome_6.53`，以 Chrome 浏览器更新/安装包名义分发并诱导用户直接运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体投放页面或诱饵文本文案。

#### 阶段 2：Ad-Hoc 身份标识伪造与全字符串静态加密

* **行为序列与强迫交互**：
  1. 样本采用纯 Ad-Hoc 签名（`flags=0x2`，`entitlements` 与 `certs` 均为空），将 `CodeDirectory` 标识（`signing_id`）伪造为 `Chrome-55554944d75614fff18d3265bee868443f9285e3`（正版 Google Chrome 必由 `Developer ID Application: Google LLC` 签发，不会以 Ad-Hoc 形态发布），试图绕过部分基于标识字符串的静态检查。
  2. 全二进制采用编译期字符串加密，可打印字符比例仅 `0.001`（`binary_string_count=347` 但无可读行为串，`objc_classes`、`high_value_strings`、`urls` 均为空），将弹窗话术与业务路径延迟至运行时按需在内存中解密。
* **真实诱骗原话 / 界面文案**：本样本静态二进制采用全字符串加密，未直接暴露明文提示文本。

#### 阶段 3：调用 `_popen` 触发假系统密码框与本地验密重弹（含同族机制参照）

* **行为序列与强迫交互**：
  1. **本包字节实证**：样本符号表（`LC_SYMTAB`）仅导入 `_popen`（`sym_count=64`），可通过 `popen` 调用 shell 执行外部命令（如拉起 `osascript` 弹窗与本地密码校验命令）。
  2. **同族机制参考（源自 Banshee 家族公开档案）**：Banshee 家族在内存解密脚本后，调用 AppleScript `display dialog ... with hidden answer` 弹出标题为 `System Preferences` 的高仿系统模态框；初态刻意保留 `Cancel` 与 `OK` 双按钮模拟真实 macOS `SecurityAgent` 认证框以降低戒心，点击取消会被循环拦截重弹。
  3. **同族机制参考**：用户输入密码后，样本通过本地 `dscl -authonly`（或 `libpam` / `CSIdentity`）核验系统开机密码真伪；若留空或输入错误口令，则切换为递进报错提示框迫使用户交出真实密码。（注：因本样本为全密文二进制，以下原文与截图严格标注为 Banshee 家族同序列机制真实参照。）
* **真实诱骗原话 / 界面文案**：

> **【Banshee 同族参考假系统密码框文案（非本样本静态明文提取，源自家族公开档案）】**
> * 弹窗标题：`"System Preferences"`（系统偏好设置）
> * 弹窗正文：`"To launch the application, you need to update the system settings. Please enter your password."`（要启动该应用程序，您需要更新系统设置。请输入您的密码。）
> * 验密失败递进提示（同序列参照界面可见）：`"Incorrect password. Please try again. (4/10)"`（密码不正确，请重试。）

![阶段 3 实景（同序列真实权限/密码界面参照）：macOS 系统授权弹窗初态，展示锁图标旁提示请求更改、要求输入密码并保留「Cancel」与「OK」双按钮的 SecurityAgent 风格认证框](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列真实权限/密码界面参照）：macOS System Preferences 风格递进报错重试弹窗，展示橙色挂锁图标、「Incorrect password. Please try again. (4/10)」报错文字、蓝色边框密码输入框与「Continue」按钮](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：钥匙串、浏览器凭据与加密钱包窃取外传（同族机制参照）

* **行为序列与强迫交互**：
  1. **同族机制参考**：密码经本地验真后，Banshee 家族利用真实口令访问并复制系统钥匙串 `login.keychain-db`，同时收集浏览器 Cookie 与加密货币钱包文件打包外传。
  2. **静态边界说明**：因本样本全字符串加密，具体外传 C2 地址与路径清单无法从静态字节中直接明文提取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制格式与依赖极简化**：Universal Fat Mach-O（`magic=cafebabe`，含 `x86_64` 与 `arm64` 双架构），总大小 `235,504` 字节，`ncmds=19`，`frameworks=[]`，仅链接 `dyld`、`libSystem.B` 与 `libc++.1`。
* **代码签名伪造细节**：`CodeDirectory` 中 `signing_id=Chrome-55554944d75614fff18d3265bee868443f9285e3`，`adhoc=true`（`flags=0x2`），`entitlements=[]`，`certs=[]`。
* **符号表与静态加密特征**：`LC_SYMTAB` 符号数 `sym_count=64`，可见关键导入为 `_popen`；`printable_ratio=0.001`，`binary_string_count=347`，`objc_classes=[]`、`high_value_strings=[]`、`urls=[]`，无任何可读 UI 或密码框明文串表，呈现编译期全字符串加密特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无外部公开网页报告（本档案基于本地样本静态逆向与 Banshee 同族公开机制整理；归属关联页面：[Banshee 复用 XProtect 算法规避检测案](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%A6%96%E5%B1%8F%E5%BC%B9%E6%A1%86%E5%8D%95%E6%AC%A1%E7%B4%A2%E5%AF%86%E5%90%8E%E9%80%80%E5%9C%BA/%E7%9B%97%E7%94%A8%E7%B3%BB%E7%BB%9F%E5%9B%BE%E6%A0%87%E4%B8%8E%E5%8E%9F%E7%94%9F%E8%AE%BE%E7%BD%AE%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20Banshee%20macOS%E7%AA%83%E5%AF%86%E5%99%A8%E5%A4%8D%E7%94%A8Apple%20XProtect%E5%8A%A0%E5%AF%86%E7%AE%97%E6%B3%95%E8%A7%84%E9%81%BF%E6%A3%80%E6%B5%8B.md)）
* **真实下载样本**：
  * 完整 SHA-256：`f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff`
  * 样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Banshee_f3309b78a408_f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.zip`（解压载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Banshee_f3309b78a408a62d.macho`）
  * 本地归档副本：[f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f3309b78a408a62d/f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.macho) · [f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.zip)（密码 `infected`）
