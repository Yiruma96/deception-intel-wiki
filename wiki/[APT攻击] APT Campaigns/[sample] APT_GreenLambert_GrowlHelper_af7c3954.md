# [sample] APT_GreenLambert_GrowlHelper_af7c3954（Longhorn APT GreenLambert 冒充 GrowlHelper 调用钥匙串 API 窃密实样）

* **攻击类型**：APT 无签名原生植入与系统凭据窃取（macOS 良性进程名仿冒 + 无 UI 静默钥匙串检索 + LaunchDaemons/LaunchAgents 持久化）
* **活跃时间与地区**：Historical / LocalPool 归档样本 · Longhorn（The Lamberts）跨平台 APT 行动 · 实测内层 Mach-O 二进制 1 枚（210,964 字节）
* **涉事软件与样本**：恶意家族 `GreenLambert`（Longhorn）；伪装进程/文件名 `GrowlHelper`（冒充经典 macOS 通知辅助组件 Growl）；未签名 32 位 `i386` Mach-O 二进制（210,964 字节，`code_sig.signed=false`）；动态 C2 格式串含 `8080` 端口及 `Mozilla/5.0` Safari UA；关联母事件档案 `[APT] GreenLambert Longhorn跨平台macOS持久植入与钥匙串凭据窃取`；本地实样 SHA-256 `af7c395426649c57e44eac0bb6c6a109ac649763065ff5b2b23db71839bac655`（样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/GreenLambert_af7c39542664_GreenLambert.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/GreenLambert_af7c395426649c57.bin`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装良性通知组件落地

* **行为序列与强迫交互**：
  1. 归档 `GreenLambert.zip` 包含内层二进制 `GreenLambert/GrowlHelper` 及溯源链接文档 `GreenLambert/readMe.txt`。
  2. 样本将文件与运行进程名伪装为经典 macOS 通知组件 `GrowlHelper`，不携带任何图形窗口或伪造交互界面，仅以文件名与路径形态混入系统后台。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：无签名运行与静默抑制钥匙串弹窗

* **行为序列与强迫交互**：
  1. 样本为无代码签名、无 Entitlements 证书的 32 位小端 Mach-O 二进制（魔数 `cefaedfe`）。
  2. 程序导入 `_SecKeychainSetUserInteractionAllowed` 接口，在访问钥匙串前显式控制并屏蔽用户交互提示，避免触发系统授权确认框暴露恶意行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（样本全程无用户交互弹窗）。

#### 阶段 3：调用 Security 框架检索钥匙串凭据与侦察主机

* **行为序列与强迫交互**：
  1. 导入 `_SecKeychainSearchCreateFromAttributes`、`_SecKeychainFindInternetPassword` 与 `_SecKeychainItemCopyAttributesAndData`，定向检索并提取系统钥匙串中存储的互联网账户口令与属性数据。
  2. 同时导入 `_sysctl` 采集主机信息，并通过 `_dlopen` 与 `_execve` 支持动态加载模块及启动后续载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Launchd 持久化驻留与动态拼接 C2 外传

* **行为序列与强迫交互**：
  1. 二进制内置 `LaunchAgent`、`/Library/LaunchDaemons` 与 `%s/Library/LaunchAgents` 持久化路径字符串，用于在系统级或用户级实现开机自启与后台常驻。
  2. 通过内置 HTTP URL 格式串在运行时拼接动态 C2 地址、端口（含 `:8080` 模板）及认证字段，并伪装 `Mozilla/5.0` Safari User-Agent 回传窃取凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 二进制属性**：内层 `af7c3954_GrowlHelper` 为未加密 32 位 `i386` 小端 Mach-O 可执行文件（魔数 `cefaedfe`），实测体积 210,964 字节，`code_sig.signed=false`（无代码签名与 Entitlements）。
* **Security.framework 钥匙串 API 锚点**：符号导入表与明文字符串直接暴露 `_SecKeychainSearchCreateFromAttributes`、`_SecKeychainFindInternetPassword`、`_SecKeychainItemCopyAttributesAndData` 及静默抑制弹窗接口 `_SecKeychainSetUserInteractionAllowed`。
* **执行、持久化与网络格式串**：导入 `_dlopen`、`_execve`、`_sysctl`；高价值字符串命中 `LaunchAgent`、`/Library/LaunchDaemons`、`%s/Library/LaunchAgents`；明文 C2 格式串包含 `hxxp://%s:%d%s%s`、`hxxp://%s:%s@%s:%d`、`hxxp://%s:8080` 及 `Mozilla/5[.]0` UA 模板（实际 C2 主机与路径在运行时动态拼接，静态字符串中不含硬编码域名）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Objective-See Blog 0x68 (readMe.txt 内附溯源参考)](https://objective-see.com/blog/blog_0x68.html)
  * 关联母事件档案：`wiki/[APT攻击] APT Campaigns/[APT] GreenLambert Longhorn跨平台macOS持久植入与钥匙串凭据窃取.md`
* **真实下载样本**：
  * SHA-256：`af7c395426649c57e44eac0bb6c6a109ac649763065ff5b2b23db71839bac655`
  * 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/GreenLambert_af7c39542664_GreenLambert.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/GreenLambert_af7c395426649c57.bin`
  * 本地语料解包与归档路径：[af7c3954_GrowlHelper](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/af7c395426649c57/inner_extracted/af7c3954_GrowlHelper)、[GreenLambert.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/GreenLambert.zip)
