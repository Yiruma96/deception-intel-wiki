# [sample] APT_KandyKorn_HLoader_3ea2ead8（朝鲜 Lazarus 假量化套利工具与 KandyKorn 多阶段 macOS 植入体实样）

* **攻击类型**：国家级 APT 开发者定向渗透与多阶段加载链（Discord 假加密货币量化套利工具社工诱饵 + 多组件加载器/植入体 + 原生系统密码框 `CFUserNotificationDisplayAlert` 凭据窃取）
* **活跃时间与地区**：历史在野样本（Objective-See 样本库归档；同族 KandyKorn 行动活跃于 2023 年；关联主事件档案：`[[[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS]]`） · 面向加密货币行业工程师与区块链开发者 · 样本指标：归档 `KandyKorn.zip` 体积 4,409,186 字节（含 5 项成员），核心植入体 `KandyKorn/log` 体积 4,592,664 字节（同归档 `KandyKorn/kandykorn` 体积 379,824 字节）
* **涉事软件与样本**：
  * **归因组织与恶意家族**：朝鲜（DPRK）**Lazarus Group** / `KandyKorn`（关联同族加载器 `SUGARLOADER` / `HLoader`）
  * **归档内成员（`KandyKorn.zip` 共 5 项）**：`KandyKorn/log`（`3ea2ead8...`，4,592,664 字节 64 位 Mach-O）、`KandyKorn/kandykorn`（`927b3564c1cf884d2a05e1d7bd24362ce8563a1e9b85be776190ab7f8af192f6`，379,824 字节 Mach-O）、`KandyKorn/Discord`、`KandyKorn/README.txt`、`KandyKorn/Cross-Platform Bridges.zip`
  * **载荷形态与代码签名**：核心落盘载荷 `KandyKorn/log` 实测为单架构 64 位 Mach-O（魔数 `cffaedfe`，`4,592,664` 字节），无签名证书与 `Entitlements`（`signing_id` 为空）；同族公开报告亦披露配套 `HLoader` Swift Ad-Hoc 签名加载器（`HLoader-5555494485b460f1e2343dffaef9b94d01136320`）
  * **高敏 API 与字符串特征**：`KandyKorn/log` 导入 `_CFUserNotificationDisplayAlert`（静态信号 `PWD_DIALOG` / `TCC_PERM`）、`libcurl.4`（`_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`）、`_dlopen`、`_sysctl`；同归档 `KandyKorn/kandykorn` 明文含 `/bin/sh`、`/bin/zsh`、`_listxattr`、`com[.]apple[.]security[.]get-task-allow`、`com[.]apple[.]application-identifier`
  * **样本哈希与本地样本总库路径**：
    * 主载荷 `KandyKorn/log` SHA-256：`3ea2ead8f3cec030906dcbffe3efd5c5d77d5d375d4a54cca03bfe8a6cb59940`
    * 同归档 `KandyKorn/kandykorn` SHA-256：`927b3564c1cf884d2a05e1d7bd24362ce8563a1e9b85be776190ab7f8af192f6`
    * 原始归档包 `KandyKorn.zip` SHA-256：`4694e335944522b257446394bef41c57b5af171aeb22d1efe6e4328b03a85946`（Objective-See 样本池，密码 `infect3d` / `infected`）
    * 样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/KandyKorn_3ea2ead8f3ce_KandyKorn.zip`
    * 样本总库载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/KandyKorn_3ea2ead8f3cec030.bin`
    * 本地解包实体：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3ea2ead8f3cec030\inner_extracted\3ea2ead8_log`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Discord 社群接触与假量化套利 Bot 诱饵投递

* **行为序列与强迫交互**：
  1. 朝鲜 Lazarus 威胁行为体针对区块链工程师与加密资产从业人员，经 Discord 投递伪装为“Python 量化套利交易 Bot”的压缩包或文档载体（归档内可见 `KandyKorn/Discord`、`KandyKorn/README.txt` 与 `KandyKorn/Cross-Platform Bridges.zip` 等配套文件），诱导受害者解压并执行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族诱饵投递机制）】**
> * 攻击者通过 Discord 私信向加密货币领域工程师发送伪装为“Python 量化套利交易 Bot”的压缩包 `Cross-Platform Bridges.zip` 与文档载体，诱导目标打开运行。（注：本地落盘二进制未包含明文 URL 或聊天记录文本。）

#### 阶段 2：无签名多组件加载与 Shell/环境探测

* **行为序列与强迫交互**：
  1. 归档采用多阶段加载器与植入体组合结构：核心落盘体 `KandyKorn/log`（`3ea2ead8...`，4,592,664 字节）为无签名 64 位 Mach-O，内部 URL、证书与明文行为字符串均被高度遮蔽。
  2. 同归档配套组件 `KandyKorn/kandykorn`（`927b3564...`，379,824 字节）包含 `/bin/sh`、`/bin/zsh`、`_listxattr` 与 `com[.]apple[.]security[.]get-task-allow`、`com[.]apple[.]application-identifier` 字符串，用于运行期 Shell 拉起、文件扩展属性（`xattr`）探测及调试授权对抗；主植入体同时导入 `_sysctl` 执行系统环境与进程探测及反分析检查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：调用原生系统弹框索取 macOS 登录密码（`CFUserNotificationDisplayAlert`）

* **行为序列与强迫交互**：
  1. 本地 Mach-O 导入表实证主植入体调用原生 Carbon 系统警告框 API `_CFUserNotificationDisplayAlert`（静态信号命中 `PWD_DIALOG`），配合同族 KandyKorn / HLoader 阶段常见的 `osascript display dialog` 策略，弹出伪装为系统授权或安全验证的模态对话框，内含不回显的密文输入框与「好/取消」按钮，诱骗受害者输入 macOS 登录密码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段弹窗标题与正文的逐字原话（弹窗字符串疑似在编译期加密或运行时拼接，未以明文形式保留在本地静态字节中；仅通过导入符号 `_CFUserNotificationDisplayAlert` 及 KandyKorn 公开同族分析确认其伪装系统身份验证索取登录密码的交互形态）。

#### 阶段 4：凭据外传与动态加载后续 RAT 模块

* **行为序列与强迫交互**：
  1. 受害者提交密码后，植入体调用 `libcurl.4` 函数链（`_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`）经 HTTP POST 将窃取的凭据外传至远程 C2 服务器。
  2. 依据 KandyKorn 同族动态行为参考，随后借助 `_dlopen` 等机制加载后续 RAT 与下载器模块（如 `WdcoAgent` 等），面向区块链工程师实施加密钱包、私钥文件、浏览器与通讯数据的定向收割与远程终端接管。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心载荷 `KandyKorn/log` 实测元数据与导入表**：
  ```text
  文件路径: KandyKorn/log (3ea2ead8_log)
  文件大小: 4,592,664 bytes
  SHA-256:  3ea2ead8f3cec030906dcbffe3efd5c5d77d5d375d4a54cca03bfe8a6cb59940
  魔数头:   cffaedfe (单架构 64-bit Mach-O)
  代码签名: signing_id 为空，无 Entitlements，无证书链
  静态信号: PWD_DIALOG, TCC_PERM
  ```
  * **核心导入 API**：
    * 原生系统密码框：`_CFUserNotificationDisplayAlert`
    * 网络凭据外传（`libcurl.4`）：`_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`
    * 动态加载与反分析探测：`_dlopen`、`_sysctl`
* **同归档配套组件 `KandyKorn/kandykorn` 实测特征**：
  * 文件大小 `379,824` 字节，SHA-256 `927b3564c1cf884d2a05e1d7bd24362ce8563a1e9b85be776190ab7f8af192f6`；明文命中 `/bin/sh`、`/bin/zsh`、`_listxattr`、`com[.]apple[.]security[.]get-task-allow`、`com[.]apple[.]application-identifier`，体现多组件协作（Shell 拉起、`xattr` 探测与调试权限对抗）。
  * 归档内全部 5 项成员（`Discord`、`kandykorn`、`log`、`README.txt`、`Cross-Platform Bridges.zip`）均未以明文形式保留 C2 URL 或弹窗正文，呈现高度静态字符串遮蔽特性。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样逆向归档（原档案未附外部网页报告 URL；同族完整分析与主事件档案见 `wiki/[APT攻击] APT Campaigns/[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS.md`）。
* **真实下载样本**：
  * `KandyKorn`（`KandyKorn/log`）| SHA-256：`3ea2ead8f3cec030906dcbffe3efd5c5d77d5d375d4a54cca03bfe8a6cb59940` | 同归档 `KandyKorn/kandykorn` SHA-256：`927b3564c1cf884d2a05e1d7bd24362ce8563a1e9b85be776190ab7f8af192f6` | 归档 `KandyKorn.zip` SHA-256：`4694e335944522b257446394bef41c57b5af171aeb22d1efe6e4328b03a85946` | 来源：`Objective-See 本地样本库` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/KandyKorn_3ea2ead8f3ce_KandyKorn.zip`；解包实体：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/KandyKorn_3ea2ead8f3cec030.bin`
