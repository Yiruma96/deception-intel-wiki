# [事件] Achilles漏洞利用受限ACL归档阻止Safari写入隔离属性诱导双击突破Gatekeeper与锁定模式案

* **攻击类型**：macOS 隔离属性绕过与高危执行拦截突破（利用 AppleDouble 扩展属性恢复机制植入限制性 ACL，阻断 `com.apple.quarantine` 写入以绕过 Gatekeeper 与锁定模式）
* **活跃时间与地区**：2022 年 7 月 27 日由微软发现并报告，2022 年 12 月 19 日公开披露（CVE-2022-42821） · 全球范围（影响未修补全版本 macOS 及开启 macOS Ventura 锁定模式的设备） · 微软安全团队构造完整概念验证利用链（PoC）“Achilles”，披露 macOS 恶意软件长期以假冒应用作为主要初始入口载体，并在漏洞公告中汇总了 2014–2022 年间 6 个历史同类 Gatekeeper 绕过漏洞（CVE-2014-8826、CVE-2019-8656、CVE-2021-1810、CVE-2021-30657、CVE-2021-30853、CVE-2022-22616）
* **涉事软件与样本**：伪装应用载体（如假冒 Flash Player，或采用 PDF 图标并命名为 `Resume` 的假冒应用包） · AppleDouble 辅助文件（`._` 前缀文件，内含 `com.apple.acl.text` / `XATTR_SECURITY_NAME` 扩展属性） · 关联漏洞与规则：CVE-2022-42821（Achilles）、限制性 ACL 规则 `everyone deny write,writeattr,writeextattr,writesecurity,chown` · 原文未披露具体在野样本 SHA-256/MD5 哈希或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装载体构造与限制性 ACL 打包

* **行为序列与强迫交互**：
  1. 攻击者首先构造具有任意伪装图标与恶意载荷的假冒 macOS 应用目录结构（例如伪装为 Flash Player 等常用软件，或使用 PDF 文档图标并将应用命名为 `Resume` 伪装成简历等常见文件）。
  2. 攻击者利用 macOS 自 1994 年引入的 AppleDouble 元数据持久化格式（在原文件旁生成以 `._` 为前缀的元数据伴随文件），写入名为 `com.apple.acl.text`（对应源码常量 `XATTR_SECURITY_NAME`）的特殊扩展属性。
  3. 攻击者通过 macOS `acl_to_text` API 生成合法二进制格式的限制性访问控制列表（ACL），其等价规则为拒绝所有人执行写属性及修改安全规则操作（`everyone deny write,writeattr,writeextattr,writesecurity,chown`），随后对 `ditto` 生成的 AppleDouble 文件执行二进制修补并连同假冒应用一并打入 ZIP 归档上传至 Web 服务器。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 微软安全研究报告指出，恶意应用捆绑包常伪装成其他合法应用程序（如 `"Flash Player"`）或正常文档（例如使用 PDF 图标并将应用包命名为 `"Resume"`），以诱使受害者在无意中运行恶意程序。

#### 阶段 2：诱导 Safari 下载与归档自动解压

* **行为序列与强迫交互**：
  1. 受害者被诱导通过 Safari 浏览器访问攻击者托管恶意 ZIP 归档的网页链接并下载该压缩包。
  2. 在 Safari 默认开启“下载后打开安全文件”或由受害者调用系统“归档实用工具”（Archive Utility）解压该 ZIP 包时，macOS 解压流程会自动解析压缩包内附带的 `._` AppleDouble 伴随文件。
  3. 解压组件（`copyfile_unpack`）依照 AppleDouble 文件内容，在目标文件及目录上还原并写入攻击者预置的限制性 ACL。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：ACL 阻断隔离属性写入与锁定模式防线失效

* **行为序列与强迫交互**：
  1. 正常情况下，Safari 等浏览器会在下载文件及其解压产物上写入 `com.apple.quarantine` 扩展属性（格式为 `flag;date;agent_name;UUID`，其中标志位 `0083` 用于强制触发 Gatekeeper 检查）。
  2. 由于阶段 2 解压恢复的限制性 ACL 明确拒绝所有主体对目标文件执行 `writeextattr`（写入扩展属性）等权限，Safari 及系统解压进程无法为落地后的伪装应用附加 `com.apple.quarantine` 隔离属性。
  3. 即便高危用户已在 macOS Ventura 中开启 Apple 专为应对零点击远程代码执行攻击设计的“锁定模式”（Lockdown Mode），该模式仍无法阻止此类依赖用户手动交互触发的隔离属性缺失漏洞。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：诱导双击执行与零告警绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 受害者在访达（Finder）或下载目录中看到已解压落地的伪装应用图标（如 PDF 图标的 `Resume` 或假冒 `Flash Player`）。
  2. 受害者双击启动该文件时，由于应用包缺失 `com.apple.quarantine` 扩展属性，macOS Gatekeeper 与公证（Notarization）拦截策略不会被触发——系统既不会弹窗提示未受信任阻止运行，也不会要求用户二次确认授权，恶意载荷随即以零警告状态直接执行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 受害者面对使用 PDF 图标、命名为 `"Resume"` 或伪装为 `"Flash Player"` 的假冒应用文件，因系统未弹出任何 Gatekeeper 拦截警告，在常规双击操作下直接启动了恶意载荷。

---

### 真实样本静态逆向与代码对抗特征

* **隔离属性格式与正常拦截基线**：
  macOS 文件系统（APFS、HFS+）通过 `com.apple.quarantine` 扩展属性记录来源并由 Gatekeeper 强制校验，其标准结构如下（标志位 `0083` 触发拦截）：
  ```text
  flag;date;agent_name;UUID
  ```
* **AppleDouble 与 `copyfile_unpack` 任意 ACL 注入机制**：
  - macOS 解压归档时会解析 `._` 前缀的 AppleDouble 二进制伴随文件并还原元数据。
  - 在系统 `copyfile_unpack` 实现中，若 AppleDouble 包含键名为 `com.apple.acl.text`（源码常量 `XATTR_SECURITY_NAME`）的扩展属性，系统会据此为解压文件设置任意 ACL。
  - 攻击者在 `chmod` 手册定义的扩展授权项中选取 `write`、`writeattr`、`writeextattr`、`writesecurity` 与 `chown`，构建拒绝策略：
  ```text
  everyone deny write,writeattr,writeextattr,writesecurity,chown
  ```
* **PoC 构造中的工程对抗细节**：
  1. AppleDouble 内部存储的 ACL 文本格式与 `chmod` 命令行格式存在差异，攻击者通过调用 macOS `acl_to_text` API 转换为合规范式后写入。
  2. 直接使用 `ditto` 工具生成 AppleDouble 时会丢失 `com.apple.acl.text` 扩展属性，需先用 `ditto` 生成模板再手动对生成的 `._` 二进制文件进行修补（patching），最后打包为 ZIP 归档。
  3. 报告指出 AppleDouble 总大小超过 2 GB 时会被系统忽略，因此早先通过填充海量扩展属性挤占空间的思路不可行，而基于限制性 ACL 阻断 `writeextattr` 可精巧且通用地屏蔽隔离标记写入。
* **同类历史 Gatekeeper 绕过对照（微软报告梳理）**：
  - 归因于 `com.apple.quarantine` 分配缺失的绕过：`CVE-2022-22616`（BOM 归档中的 gzip 未被打标）、`CVE-2021-1810`（超 886 字符长路径配合符号链接绕过）、`CVE-2019-8656`（归档内符号链接指向外部 NFS 共享位置）。
  - 归因于策略检查组件（如 `syspolicyd`）缺陷的绕过：`CVE-2021-30657`（缺失 `Info.plist` 且主程序为 shell 脚本）、`CVE-2021-30853`（`#!` Shebang 头解析缺陷）、`CVE-2014-8826`（Java 运行的 JAR 文件未校验隔离属性）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Gatekeeper's Achilles Heel: Unearthing a macOS Quarantine Bypass Vulnerability](https://www.microsoft.com/en-us/security/blog/2022/12/19/gatekeepers-achilles-heel-unearthing-a-macos-vulnerability)
