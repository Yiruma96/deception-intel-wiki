# [sample] Purrglar/Kitty 原生 ARM64 假密码框与 Exodus 钱包窃密样本分析（SHA-256: 33f0387e）

* **攻击类型**：凭据钓鱼与密码框诱导（macOS 原生 Apple Silicon ARM64 轻量化窃密器 + `NSAlert` 假密码弹窗 + 钥匙串/Chrome 凭据与 Exodus 钱包窃取）
* **活跃时间与地区**：Kandji 披露并由 Objective-See 归档之在野样本（原始样本归档未披露具体首发日期、受害地区、发案数或涉案金额）
* **涉事软件与样本**：
  * 载荷文件名与路径：`kitty`（归档 `Kitty.zip` 内路径 `Purrglar/kitty`，`55,298` 字节 / 55.3 KB，纯 Apple Silicon `arm64` Mach-O）
  * 恶意家族：`KittyStealer`（`Purrglar` / `Kitty`）
  * 签名与权限声明：Ad-Hoc 临时签名（`adhoc=true`、`signing_id=kitty`、`certs=[]`、`entitlements=[]`）
  * 关联 C2 端点：`hxxp://localhost:8000/api/%@/%ld`（本地字节明文端点，另含 `/exodus/%@`；同家族公开披露变体亦见 `/api/` 与 `passwords/%@` 路径）
  * 关键 API 与目标路径：`_OBJC_CLASS_$_NSAlert`（`runModal`）、`_SecItemCopyMatching`、`_curl_easy_init`/`_setopt`/`_perform`、Chrome `Cookies` 与 `Login Data`、Exodus 钱包 `passphrase[.]json` / `seed[.]seco` / `storage[.]seco`
  * 主载荷 SHA-256：`33f0387ea327203ce9c38289d14cf26c14fe24862440b525a9de320111c7a0c3`
  * 归档包 SHA-256：`d2968a2616b8a73ea417c1694e08d509f0e22d760056569288b9fe905c91a8a4`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/KittyStealer_33f0387ea327_Kitty.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/KittyStealer_33f0387ea327203c.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（伪装独立小应用定向投递）

* **行为序列与强迫交互**：
  1. 攻击者面向 Apple Silicon（ARM64）Mac 设备投放体积仅 `55.3 KB` 的轻量化独立可执行文件 `kitty`，仅包含原生 `arm64` 单架构，无额外捆绑臃肿资源以降低静态扫描与运行时的资源足迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段外部投放或下载引导话术。

#### 阶段 2：系统原生外观伪装与执行

* **行为序列与强迫交互**：
  1. 载荷采用 Ad-Hoc 临时签名（`signing_id=kitty`、`certs=[]`、`entitlements=[]`），直接链接 `AppKit`、`Cocoa`、`Foundation` 与 `Security` 等 macOS 原生系统框架。
  2. 启动后不构建复杂自定义图形界面，而是直接复用系统原生 `AppKit` 弹窗外观，借此降低目标用户的视觉戒心。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与原生 `NSAlert` 假密码弹窗

* **行为序列与强迫交互**：
  1. 程序通过 `_OBJC_CLASS_$_NSAlert` 与 `runModal` 弹出模态密码提示框，内嵌明文字面量 `"Please enter password"`，诱导用户直接输入口令以完成所谓“应用授权/组件修复”。
  2. 在同序列 macOS 无退路单按钮死循环索密模型中，弹窗常伪装为 `System Preferences` 样式，剥离 `Cancel` 取消按钮而仅保留单一蓝色 `Continue` 或 `OK` 按钮；若超时或未通过口令校验即原位重弹同款窗口直至获取有效密码。
* **真实诱骗原话 / 界面文案**：

> **【本样本二进制实测明文字面量】**
> * `"Please enter password"`（请输入密码）
>
> **【同序列无退路单按钮参照弹窗文案（非本包静态明文直出）】**
> * `"Required Application Helper. Please enter password for continue."`（需要应用程序辅助工具。请输入密码以继续。）
> * `"System Preferences wants to make changes. Type your password to allow this."`（系统偏好设置想要进行更改。输入您的密码以允许此操作。）

![阶段 3 实景（同序列真实权限/密码界面参照）：剥离取消键的单按钮 System Preferences 死循环索密框，仅保留单一蓝色 Continue 按钮，超时或校验失败即原位重弹（画面实景：System Preferences 灰色弹窗，橙色挂锁图标，提示 Required Application Helper. Please enter password for continue.，下方为空白密码输入框与蓝色 Continue 按钮）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_step1.png)

![阶段 3 实景变体对照（同序列真实权限/密码界面参照）：剥离 Cancel 按钮的单 OK 按钮模态索密框（画面实景：灰色系统弹窗，橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为密码输入框与 OK 按钮）](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：钥匙串、Chrome 与 Exodus 钱包凭据收割及 HTTP 回传

* **行为序列与强迫交互**：
  1. 用户提交输入后，木马调用 `Security` 框架函数 `_SecItemCopyMatching` 查询系统钥匙串条目。
  2. 遍历并读取 Chrome 浏览器路径 `Google/Chrome/Default/Cookies` 与 `Google/Chrome/Default/Login Data`，同时定向采集 Exodus 加密钱包核心文件：`~/Library/Application Support/Exodus/exodus[.]wallet/passphrase[.]json`、`seed[.]seco` 与 `storage[.]seco`。
  3. 借助链接库 `libcurl.4`（`_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`）将搜集的敏感文件按序号打包发往本地回传端点 `hxxp://localhost:8000/api/%@/%ld`（及 `/exodus/%@`）。未在二进制中检出持久化驻留代码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的交互话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与签名特征**：
  * 主载荷 `kitty` 为纯 Apple Silicon `arm64` 单架构 Mach-O（magic `cffaedfe0c000001`），体积 `55,298` 字节。
  * 代码签名：`adhoc=true`、`signing_id=kitty`、`certs=[]`、`entitlements=[]`。
* **关键导入符号与链接框架**：
  * 链接框架与动态库：`AppKit`、`Cocoa`、`Foundation`、`Security`、`libcurl.4`。
  * 弹窗与凭据读取符号：`_OBJC_CLASS_$_NSAlert`、`runModal`、`_SecItemCopyMatching`。
  * 网络外传符号：`_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`。
* **解包高价值明文字符串**：
  * 弹窗提示语：`"Please enter password"`。
  * 浏览器与钱包敏感路径：`Google/Chrome/Default/Cookies`、`Google/Chrome/Default/Login Data`、`~/Library/Application Support/Exodus/exodus[.]wallet/passphrase[.]json`、`seed[.]seco`、`storage[.]seco`。
  * 外传端点：`hxxp://localhost:8000/api/%@/%ld`、`/exodus/%@`。
* **静态分析边界说明**：本地静态字节直接证实了 `"Please enter password"` 明文字面量、`NSAlert` + `runModal`、`_SecItemCopyMatching`、Chrome/Exodus 敏感路径及 `localhost:8000/api/%@/%ld` 外传接口；但符号表中未检出 `NSSecureTextField` 与具体单按钮标题文案，且本地字节未见 `passwords/%@` 字符串（该路径源自 Kandji 对 `Kitty/Purrglar` 家族的外部披露），`localhost:8000` 端点亦表明该样本可能用于本地评测或需配合本地代理转发。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部独立网页报告链接（本篇为基于本地持久化实样与 Objective-See 归档元数据重构的样本档案，技术背景参考 Kandji `Purrglar/Kitty` 披露）。
* **真实下载样本**：
  * 样本家族 / 平台：`KittyStealer` / `macOS ARM64`（Objective-See 样本池）
  * 主载荷 SHA-256：`33f0387ea327203ce9c38289d14cf26c14fe24862440b525a9de320111c7a0c3`
  * 原始归档 SHA-256：`d2968a2616b8a73ea417c1694e08d509f0e22d760056569288b9fe905c91a8a4`
  * 本地样本总库路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/KittyStealer_33f0387ea327_Kitty.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/KittyStealer_33f0387ea327203c.bin`
