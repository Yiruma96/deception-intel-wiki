# [事件] 微软安全博客深度剖析Sploitlight：篡改~与Library与Spotlight无签名mdimporter清单借mdimport -r越过macOS TCC窃取Apple Intelligence隐私案

* **攻击类型**：权限绕过与隐私数据窃取（macOS TCC 同意机制规避 × Spotlight 索引插件滥用 × 本地 AI 缓存与 iCloud 关联数据泄露）
* **活跃时间与地区**：2025 年 3 月 31 日（Apple 于 macOS Sequoia 安全更新中修复 `CVE-2025-31199`）→ 2025 年 7 月 28 日（Microsoft Threat Intelligence 公开披露技术研究） · 全球 macOS（尤其是默认搭载 Apple Intelligence 的 ARM 架构设备） · 漏洞披露报告，未公开野外受害统计数据
* **涉事软件与样本**：
  * **漏洞编号与代号**：`CVE-2025-31199`（研究代号 `Sploitlight`；同类先例包括 `CVE-2021-30970 / powerdir`、`CVE-2024-44133 / HM-Surf` 及 `CVE-2024-54533`）
  * **受滥用系统组件**：macOS `Spotlight` 索引体系（系统守护进程 `mds`、受限工作进程 `mdworker`、原生工具 `mdimport` / `uttype` / 系统统一日志 `log`）、用户目录插件路径 `~/Library/Spotlight`、未签名 `.mdimporter` 插件包及其清单 `Info.plist` 与 `schema.xml`
  * **受波及敏感载体**：TCC 保护目录（`Downloads`、`Pictures`、`Desktop` 等）及 Apple Intelligence 缓存数据库（`Photos.sqlite`、`photos.db`、邮件摘要、借助 ChatGPT 撰写的备忘录及同账号 iCloud 关联设备元数据）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：普通权限初始执行与零弹窗权限规避前提

* **行为序列与强迫交互**：
  1. 在正常 macOS 安全模型下，第三方应用访问 `Downloads`、`Pictures`、`Desktop` 等受 TCC（透明、同意与控制）保护的目录时，必须弹出系统级隐私授权对话框或由用户在系统设置中手动放行。
  2. 攻击者只需获取本地普通用户态代码执行权限（无需 Root 权限、无需诱导用户点击任何 TCC 授权提示），即可依托系统内置 Spotlight 索引服务固有的高特权文件读取能力开展越权探测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：篡改无签名 `.mdimporter` 清单并注册至用户态 Spotlight 目录

* **行为序列与强迫交互**：
  1. Spotlight 采用生产者-消费者索引架构，系统守护进程 `mds` 调度高特权且受沙箱约束的 `mdworker` 加载 `.mdimporter` 插件包，依据插件清单决定所处理的统一类型标识符（UTI）。
  2. 攻击者利用本地类型查询机制解析目标敏感文件（含动态类型，如受保护目录中的 `Photos.sqlite`）对应的 UTI，随后直接修改未签名 `.mdimporter` 插件包中的 `Info.plist` 与 `schema.xml`，无需重新编译即可适配任意目标文件类型。
  3. 将该未签名插件包部署到当前用户可写的 `~/Library/Spotlight` 目录，并借助系统原生索引管理工具强制刷新加载列表，使系统索引器接纳该自定义插件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：典型 macOS 系统中通过 mdimport -L 列出的 Spotlight .mdimporter 插件加载列表](../assets/report_screenshots/p1_perm/www-microsoft-com-597c08e906_29323772.png)

#### 阶段 3：借 `mdworker` 特权索引触发受限目录扫描并经日志侧信道外泄

* **行为序列与强迫交互**：
  1. 尽管现代 macOS 对 `mdworker` 施加了严格沙箱限制（禁止插件读写当前被扫描文件以外的其他文件），但低权限调用方仍可主动触发针对受 TCC 保护路径的索引操作。
  2. 由于实际读取操作由具备特权的 `mdworker` 进程代为执行并回调插件的 `GetMetadataForFile` 入口，整个过程完全不触发面向用户的 TCC 同意弹窗。
  3. 恶意插件在回调函数内将读取到的受保护文件字节通过系统统一日志通道分块输出，随后由外部无特权进程读取日志重组完整文件内容，实现跨沙箱数据外泄。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：收割 Apple Intelligence 个人上下文与 iCloud 关联设备隐私

* **行为序列与强迫交互**：
  1. 攻击者将目标从常规 `Downloads` 目录转向 `Pictures` 目录下由 Apple Intelligence 生成的索引与数据库文件（如 `Photos.sqlite` 与 `photos.db`），以及邮件摘要和结合 ChatGPT 撰写的笔记缓存。
  2. 解析窃取的数据库后，可还原用户的精确 GPS 轨迹与逆地理编码地址、拍摄时间与设备型号元数据、人脸识别与联系人聚类标签、相册与共享库成员、近期删除媒体元数据、图像分类标签及历史搜索偏好。
  3. 由于同一 iCloud 账号下的多台苹果设备会跨端同步人脸标注及其他元数据，攻击者控制单一 macOS 终端即可间接推断受害者名下 iPhone 等其他关联设备的远端隐私信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **特权边界模糊机理**：`Sploitlight` 的根因在于操作系统特权组件（`mds`/`mdworker`）与非系统第三方扩展（用户态未签名 `.mdimporter`）之间的信任边界被穿透——插件无需代码签名即可被特权索引器加载，且 `Info.plist` / `schema.xml` 支持免重编译动态指定目标 UTI，使低权限进程可按需枚举并读取任意受 TCC 保护文件。
* **沙箱侧信道绕过**：虽然 macOS 沙箱阻断了插件直接进行文件写入或常规外联，但插件仍可利用系统统一日志接口作为隐蔽数据出口，从而规避沙箱文件读写隔离策略。
* **修复与检测防御要点**：Apple 已于 2025 年 3 月 31 日在 macOS Sequoia 安全更新中修补 `CVE-2025-31199`；端侧防御应重点监控 `~/Library/Spotlight` 下异常或未签名 `.mdimporter` 插件包的落盘、非预期重载指令调用，以及针对 `Pictures`、`Downloads` 等高敏目录的异常 Spotlight 索引操作与日志外泄行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Sploitlight: Analyzing a Spotlight-Based macOS TCC Vulnerability Leaking Apple Intelligence & iCloud Data - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2025/07/28/sploitlight-analyzing-a-spotlight-based-macos-tcc-vulnerability)
