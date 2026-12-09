# [事件] Objective by the Sea v8深入剖析Sploitlight借未签名Spotlight插件动态UTI拦截穿透TCC窃取Photos.sqlite与knowledgeC.db案

* **攻击类型**：高危权限诱导 · macOS 系统索引插件机制滥用与零弹窗 TCC 隐私绕过（`Sploitlight` / `CVE-2024-54533`）
* **活跃时间与地区**：2025 年 7 月（Microsoft 安全博客披露）及 2025 年 10 月（Objective by the Sea v8 会议专题演讲深度剖析） · 全球（macOS 及 Apple Intelligence 启用环境） · 具体在野利用规模未披露，涉及跨设备 iCloud 同步敏感数据暴露风险
* **涉事软件与样本**：受影响系统组件为 macOS `Spotlight` 索引服务架构（`mds`、`mdworker`、`mdworker_shared`、`corespotlightd`、`mdimport`、`mdfind`、`mdutil`）及 `Transparency, Consent and Control (TCC)` 隐私数据库（`tccd`、`TCC.db`）；漏洞编号 `CVE-2024-54533`；恶意利用载体为部署于用户目录 `~/Library/Spotlight/*.mdimporter` 的未签名或临时签名自定义 Spotlight 插件包（含 `Info.plist`、`schema.xml` 及 `GetMetadataForFile` 导出实现）；受威胁敏感数据包括 `Photos.sqlite`（含 Apple Intelligence 图片标注缓存）、`knowledgeC.db`、`TCC.db`、Safari/iMessage 聊天数据、邮件取证数据及天气位置信息

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置落地与高权进程上下文锚定

* **行为序列与强迫交互**：
  1. 在普通用户态权限下，恶意程序利用 macOS 允许用户在无需 root 权限的情况下于 `~/Library/Spotlight/` 目录部署自定义 `.mdimporter` 扩展插件的设计特性准备窃密载体。
  2. 由于系统默认并不对 `.mdimporter` 插件强制实施严格的数字签名校验（与受 SIP 保护的 `/System/Library/Spotlight/` 内置插件不同），攻击者无需提权即可放置未签名或仅篡改 XML 配置的插件包，瞄准拥有苹果私有授权（`kTCCServiceSystemPolicyAllFiles`，等效于“完全磁盘访问权限 Full Disk Access”及通讯录/日历/提醒事项访问权限）的系统工作进程 `mdworker_shared`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的前端界面话术（该漏洞攻击链全程在后台静默利用系统组件权能，不向用户弹出任何 TCC 隐私授权提示框）。

#### 阶段 2：动态 UTI 探测与插件元数据配置文件篡改

* **行为序列与强迫交互**：
  1. 恶意程序通过系统工具（如 `uttype` 或 `mdls`）探测目标受保护敏感文件所属的统一类型标识符（UTI）；对于未匹配已知公开类型（如 `public.jpeg`、`com.adobe.pdf`）的私有数据库或 Apple Intelligence 缓存文件，系统会为其生成以 `dyn.` 开头的不透明哈希动态 UTI（例如 `dyn.ah62d4rv4ge81g3pubsvge4v`），且该动态标识在不同主机间可能存在差异。
  2. 由于所部署的 `.mdimporter` 插件无需签名，攻击者无需重新编译二进制代码或修补签名，只需直接改写插件包内的 `Info.plist` 与 `schema.xml` 纯文本配置，声明拦截目标文件或对应动态 UTI（`dyn.*`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

#### 阶段 3：触发 `mdimport` 索引器实现零弹窗 TCC 绕过

* **行为序列与强迫交互**：
  1. 恶意程序在普通权限下调用系统命令行工具 `mdimport`（尤其结合 `-i` 参数对目标目录实施定向或递归索引）。
  2. Spotlight 协调进程 `mds` 响应索引请求并拉起沙箱化的 `mdworker_shared` 进程，通过 XPC 通道将原本受 TCC 严格隔离保护的敏感文件内容传递给匹配对应 UTI 的恶意 `.mdimporter` 插件接口 `GetMetadataForFile`。
  3. 整个过程完全依托系统级索引服务的合法受托权限完成，受害者桌面全程不会出现任何隐私访问授权弹窗（绕过 `System Preferences -> Privacy & Security -> Privacy` 的用户知情同意控制）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（核心对抗特征即为“零弹窗静默绕过”）。

#### 阶段 4：跨沙箱侧信道渗漏与跨设备 iCloud/Apple Intelligence 隐私收割

* **行为序列与强迫交互**：
  1. 尽管 `mdworker_shared` 在运行时受制于 `mds` 强制执行的沙箱规则（禁止直接发起网络连接、禁止 `fork` 子进程，仅能读取经 XPC 传入的文件），但恶意插件的 `GetMetadataForFile` 在获得文件读取内容后，仍可通过多种侧信道或系统日志（演讲团队演示采用标准日志输出，亦指出可利用 CPU 峰值等信号通道）将数据渗漏至沙箱外由恶意主进程收集。
  2. 攻击者借此越权读取多类高敏本地与 iCloud 同步数据：包括受“访问照片”权限保护的 Apple Intelligence 图片缓存与 `Photos.sqlite`（内含精确地理位置、照片/视频元数据、人脸与人物识别数据、用户活动与事件上下文、已删除照片及视频、搜索历史与用户偏好，且通过同一 iCloud 账号跨设备同步）、Safari 浏览与 iMessage 聊天数据、邮件取证信息、天气应用记录的当前位置信息、`knowledgeC.db` 用户活动轨迹记录以及 `TCC.db` 等私有文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **macOS TCC 与 Spotlight 权限架构要点**：
  * **核心守护与数据库**：`tccd` 守护进程维护系统级 `TCC.db`（读取需完全磁盘访问权限，受 SIP 保护不可写入）与用户级 `TCC.db`（读取/写入均需完全磁盘访问权限）。
  * **高危私有授权（Entitlements）**：`mdworker_shared` 携带苹果私有授权 `kTCCServiceSystemPolicyAllFiles`（等价于 Full Disk Access）及通讯录、日历、提醒事项访问权限（同属苹果私有 TCC 授权机制如 `com.apple.private.tcc.allow` / `com.apple.private.tcc.manager` 范畴）。
  * **Spotlight 核心组件分工**：`mds`（元数据协调服务器，负责在运行时启动 `mdworker_shared` 并施加沙箱限制）、`mdworker` / `mdworker_shared`（沙箱内执行特定类型文件索引）、`corespotlightd`（向 Siri 与 Apple Intelligence 输送索引知识）、索引存储库 `.Spotlight-V100`（受 TCC 保护）。

* **恶意 `.mdimporter` 插件关键接口与格式结构**：
  * 部署路径：`~/Library/Spotlight/*.mdimporter`
  * 声明与拦截结构：通过包内 `Info.plist` 与 `schema.xml` 声明捕获的目标文件类型（包含标准 UTI 如 `public.jpeg`、`com.adobe.pdf`、`com.microsoft.word.doc` 或动态 UTI `dyn.*`）；二进制实现 `GetMetadataForFile` 函数接收 `mdworker_shared` 经 XPC 传入的文件句柄并外泄内容。

* **OBTS v8 披露的终端检测高置信度指标（Detection Opportunities）**：
  * **高优先级进程指标**：监控非系统预期进程调用 `mdimport`（特别是携带 `-i` 参数对敏感路径执行索引）。
  * **插件落地与篡改指标**：检测 `~/Library/Spotlight/` 下出现未签名（或仅临时 ad-hoc 签名）的 `.mdimporter` 插件包；审计 `.mdimporter` 内部 `schema.xml` 与 `Info.plist` 的异常修改行为；监控插件对动态 UTI（`dyn.*`）的异常声明与拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Sploitlight: Exploiting Spotlight to Bypass TCC on macOS and Leak Private Data from Apple Intelligence - OBTS v8](https://objectivebythesea.org/v8/talks/OBTS_v8_cFossaceca.pdf)
