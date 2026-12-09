# [APT] GreenLambert Longhorn跨平台macOS持久植入与钥匙串凭据窃取

* **攻击类型**：国家级 APT 跨平台隐蔽植入与系统组件伪装（冒充 macOS `GrowlHelper` 通知助手，抑制钥匙串交互弹窗静默窃取凭据并借助 LaunchAgents/LaunchDaemons 持久潜伏）
* **活跃时间与地区**：历史长期活跃（归因于 The Lamberts / Longhorn APT 组织，Objective-See 公开披露并收录本地实样） · 高价值定向渗透目标 · 具体受害规模与涉案金额原始档案未披露
* **涉事软件与样本**：
  * **GreenLambert macOS 核心载荷**：`GreenLambert/GrowlHelper`（32 位小端 `i386` Mach-O，魔数 `cefaedfe`，实测体积 `210,964` 字节；无代码签名 `signed=false`，无证书链及 Entitlements；SHA-256：`af7c395426649c57e44eac0bb6c6a109ac649763065ff5b2b23db71839bac655`）
  * **原始归档包**：`GreenLambert.zip`（含 `GreenLambert/GrowlHelper` 与 `GreenLambert/readMe.txt` 两项，归档体积记录 `93,759` 字节，SHA-256：`a0f2593d895e0f5a9f72436468a16c1f1511ee7aed8de70ddb3b1afb80597a9a`）
  * **C2 与网络特征**：未硬编码明文域名，采用运行时格式串动态拼接目标地址（`hxxp://%s:%d%s%s`、`hxxp://%s:%s@%s:%d`、`hxxp://%s:8080`），请求头伪装 `Mozilla/5.0` Safari User-Agent
  * **关键 API 与路径**：`Security.framework`（`_SecKeychainSetUserInteractionAllowed`、`_SecKeychainSearchCreateFromAttributes`、`_SecKeychainFindInternetPassword`、`_SecKeychainItemCopyAttributesAndData`）、`_dlopen`、`_execve`、`_sysctl`、`/Library/LaunchDaemons`、`%s/Library/LaunchAgents`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：良性通知组件伪装与定向落地

* **行为序列与强迫交互**：
  1. Longhorn（The Lamberts）APT 组织面向目标 macOS 主机实施定向投递，将无签名 32 位 `i386` Mach-O 植入体命名为 `GrowlHelper`。
  2. 该命名直接仿冒经典的 macOS 第三方良性桌面通知辅助进程 `GrowlHelper`，使载荷在文件列表、进程监视器与运维排查视野中表现为常见桌面工具组件，从而降低安全人员与受害者的警惕性。
  3. 样本本身不构建任何图形用户界面（无窗口、无提示框、无对话框资源），落地运行后直接转入纯后台静默态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体社工引流话术（伪装主要体现为进程与可执行文件名 `GrowlHelper`）。

#### 阶段 2：抑制钥匙串交互提示与静默凭据读取

* **行为序列与强迫交互**：
  1. 不同于常规应用在读取系统钥匙串敏感口令时会触发 macOS 系统授权确认弹窗，GreenLambert 在二进制中直接导入了 `Security.framework` 提供的 `_SecKeychainSetUserInteractionAllowed` 接口。
  2. 样本在运行过程中通过调用 `_SecKeychainSetUserInteractionAllowed` 控制并屏蔽系统钥匙串用户交互提示弹窗，避免因突兀的系统认证弹框暴露后台窃密动作。
  3. 随后，进程依次调用 `_SecKeychainSearchCreateFromAttributes`、`_SecKeychainFindInternetPassword` 与 `_SecKeychainItemCopyAttributesAndData`，无需用户感知或点击确认，直接检索、枚举并抽取系统钥匙串中存储的互联网账户与口令信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（样本通过 API 主动屏蔽系统钥匙串弹窗，全程零 UI 交互）。

#### 阶段 3：LaunchAgents / LaunchDaemons 持久化驻留

* **行为序列与强迫交互**：
  1. 为确保长期隐蔽控制，二进制内嵌 `LaunchAgent`、`/Library/LaunchDaemons`、`%s/Library/LaunchAgents` 及 `Library/LaunchDaemons`、`Library/LaunchAgents` 等系统自启动路径字符串。
  2. 结合相关同族机制，木马将启动配置写入系统或用户级 `LaunchAgents` / `LaunchDaemons` 目录，使其能够在系统重启或用户重新登录时继续以 `GrowlHelper` 名义自动恢复后台驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 4：主机侦察、载荷执行与动态格式串外联回传

* **行为序列与强迫交互**：
  1. 样本导入 `_sysctl` 接口采集受控主机的系统信息，并导入 `_dlopen` 与 `_execve` 原语，具备在内存中动态加载组件及拉起执行后续载荷的能力。
  2. 在网络外联阶段，GreenLambert 不在二进制中直接保留明文 C2 域名，而是预置 `hxxp://%s:%d%s%s`、`hxxp://%s:%s@%s:%d` 与 `hxxp://%s:8080` 等 URL 格式串，在运行时动态拼接主机地址、端口（如 `8080`）或认证凭据参数，同时结合系统网络代理配置及 `Mozilla/5.0` Safari User-Agent 伪装正常浏览器流量，将窃取的钥匙串口令与主机情报隐蔽回传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 头部与签名属性实测（`af7c395426649c57e44eac0bb6c6a109ac649763065ff5b2b23db71839bac655`）**：
  * **格式与体积**：未加密、未加壳的 32 位小端 Mach-O（魔数 `cefaedfe`，`i386` 架构），落盘实测体积 `210,964` 字节；归档 `GreenLambert.zip` 内除 `GreenLambert/GrowlHelper` 外仅附带 `GreenLambert/readMe.txt`（收录 Objective-See、Securelist、奇安信及 VirusTotal 分析索引链接）。
  * **签名状态**：`code_sig.signed=false`，无签名证书链，无 Entitlements 配置。
* **关键导入符号与明文字符串锚点**：
  * **钥匙串静默检索原语（`Security.framework`）**：`_SecKeychainSetUserInteractionAllowed`（抑制交互弹窗）、`_SecKeychainSearchCreateFromAttributes`、`_SecKeychainFindInternetPassword`、`_SecKeychainItemCopyAttributesAndData`。
  * **主机探测与后继执行原语**：`_sysctl`（主机信息采集）、`_dlopen`（动态库加载）、`_execve`（进程执行）。
  * **持久化与 C2 格式串**：明文字符串命中 `LaunchAgent`、`/Library/LaunchDaemons`、`%s/Library/LaunchAgents`、`Library/LaunchDaemons`、`Library/LaunchAgents`；C2 拼接模板命中 `hxxp://%s:%d%s%s`、`hxxp://%s:%s@%s:%d`、`hxxp://%s:8080` 及 `Mozilla/5.0` Safari User-Agent。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Objective-See Blog: GreenLambert (blog_0x68)](https://objective-see.com/blog/blog_0x68.html)
* **真实下载样本**：
  * **GreenLambert macOS 植入体（`GrowlHelper` 32-bit Mach-O）**：SHA-256：`af7c395426649c57e44eac0bb6c6a109ac649763065ff5b2b23db71839bac655` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/GreenLambert_af7c39542664_GreenLambert.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/GreenLambert_af7c395426649c57.bin`
