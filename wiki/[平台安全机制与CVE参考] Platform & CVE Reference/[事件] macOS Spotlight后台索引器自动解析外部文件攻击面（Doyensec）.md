# [事件] macOS Spotlight后台索引器自动解析外部文件攻击面（Doyensec）

* **攻击类型**：高危权限边界绕过 · macOS 后台零点击文件解析攻击面（Spotlight 索引服务）
* **活跃时间与地区**：2017-11-15（Doyensec 公开披露；报告实测崩溃日志记录于 2017-04-01，环境为 Mac OS X 10.12.3） · 全球 macOS 终端 · 原文未披露在野感染规模与涉案金额
* **涉事软件与样本**：macOS 原生组件 `Spotlight`（含 `mds` 守护进程、`mdworker` 后台索引工作进程、`mdimport` 命令行工具及 `/dev/fsevents` 事件接口）；原生与第三方 `.mdimporter` 插件（含 `/System/Library/Spotlight/Font.mdimporter` 及位于 `/Library/Spotlight`、`/System/Library/Spotlight` 与应用包内 `Contents/Library/Spotlight` 的解析器，如 Microsoft Office、iWork、LibreOffice、Xcode、OmniGraffle、GarageBand 等）；报告案例载体为畸形 Datafork TrueType 字体文件（`.dfont`，UTI 为 `com.apple.truetype-datafork-suitcase-font`）。原文未披露恶意样本哈希与 C2。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：外部畸形文件静默落盘

* **行为序列与强迫交互**：
  1. 攻击者通过网页下载、邮件或即时通信软件将畸形构造的文档、媒体或字体文件（如 `.dfont`）写入目标 macOS 磁盘。
  2. 整个送达过程无需受害者双击打开文件，不触发面向可执行文件的 Gatekeeper 提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：内核事件推送与后台索引调度

* **行为序列与强迫交互**：
  1. 文件创建后，macOS 内核向 `/dev/fsevents` 输出文件系统事件流，由 Spotlight 主守护进程 `mds` 持续读取。
  2. `mds` 通过 Mach 消息将待索引任务分发给按需派生的 `mdworker` 后台进程，使外部不可信文件在零交互条件下进入解析流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：解析插件自动加载与越界触发

* **行为序列与强迫交互**：
  1. `mdworker` 依据文件魔数（`/usr/share/file/magic`）识别格式，自动调用对应 `.mdimporter` 插件提取元数据。
  2. 以报告披露的 `Font.mdimporter` 案例为例，畸形 `.dfont` 文件在后台解析阶段即触发非法内存访问异常（`EXC_BAD_ACCESS`），并在 `~/Library/Logs/DiagnosticReports` 中生成崩溃记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：mdworker 后台解析畸形 TrueType 字体文件触发 EXC_BAD_ACCESS 的崩溃日志](../assets/report_screenshots/p1_perm/blog-doyensec-com-c27e027754_41703c41.png)

#### 阶段 4：零点击攻击面影响与收敛边界

* **行为序列与强迫交互**：
  1. 由于 Spotlight 会统一调用大量系统原生及第三方应用附带的本地二进制解析插件，该机制形成跨应用、零点击的本地解析攻击面，可能引发内存破坏或信息泄露风险。
  2. 防御侧可通过及时修补系统及第三方应用插件、在系统偏好设置中将高风险目录加入 Spotlight 隐私排除列表来缩小暴露面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **插件发现与入口机制**：Spotlight 解析插件以 `.mdimporter` 包形式注册于系统及应用目录，核心解析入口符号为 `GetMetadataForFile` 或 `GetMetadataForURL`，接收文件路径并返回 `CFDictionary` 格式元数据；`mdworker` 与命令行工具 `mdimport` 共享大量解析逻辑。
* **缺陷根因抽象**：在报告披露的 `Font.mdimporter`（`SPFontImport_Suitcase`）异常中，解析逻辑直接从映射的字体文件读取未校验整数并用作代码段固定表的查表偏移，引发越界读取崩溃。此类问题本质属于外部不可信输入缺乏边界验证所致的内存安全缺陷，需通过解析器输入校验与权限隔离加以缓解。

![实景（报告原图）：lldb 调试器中复现 Font.mdimporter 解析异常中断点](../assets/report_screenshots/p1_perm/blog-doyensec-com-c27e027754_326ec15c.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Doyensec (2017-11-15) — Staring into the Spotlight (macOS mdworker Attack Surface)](https://blog.doyensec.com/2017/11/15/osx-spotlight.html)
