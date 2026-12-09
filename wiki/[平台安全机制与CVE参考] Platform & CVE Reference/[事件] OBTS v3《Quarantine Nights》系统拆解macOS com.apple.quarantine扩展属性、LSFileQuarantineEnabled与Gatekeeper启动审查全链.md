# [事件] OBTS v3《Quarantine Nights》系统拆解macOS com.apple.quarantine扩展属性、LSFileQuarantineEnabled与Gatekeeper启动审查全链

* **攻击类型**：安全机制绕过与隔离标记缺失利用（macOS File Quarantine / `com.apple.quarantine` 缺失或委托绕过 / 即时通讯与云同步客户端不安全文件打开 UX / Sync'n'Launch 与 `.terminal`、`.url`、`.fileloc` CVE-2009-2811 快捷方式链式执行）
* **活跃时间与地区**：2018 年 10 月 — 2019 年 9 月（Q4 2018 / Q1 2019 跨平台应用实测及 HackerOne 披露，2020 年 OBTS v3 演讲《Quarantine nights》发布） · 全球 macOS 生态 · 实测覆盖至少 15 款主流即时通讯应用与多款云存储同步客户端（Q4 2018/Q1 2019 期间作者未见任何非 App Store 分发应用默认启用 File Quarantine；云存储中彼时仅 Yandex.Disk 启用，Slack 修复耗时 235 天）
* **涉事软件与样本**：
  * **系统核心机制**：macOS File Quarantine（扩展属性 `com.apple.quarantine`、`xattr` 工具、`<sys/xattr.h>`、`Info.plist` 键值 `LSFileQuarantineEnabled`）、`LaunchServices`、`NSWorkspace.open`、Gatekeeper（代码签名校验、公证 Notarization 校验与恶意软件扫描）
  * **实测受影响即时通讯与云存储客户端**：Slack、WhatsApp（含文件名欺骗漏洞 CVE-2019-3571）、Telegram（v1.5.8 前含自动无感下载与直接打开 `.terminal` 问题）、Skype / Microsoft（无 `security@` 邮箱延误至 `secure@` 静默修复）、Signal、Wickr、Keybase（KBFS 文件同步，HackerOne #430463）、Microsoft OneDrive（App Store 版本向 Apple 申请了不打 quarantine 标记的 entitlement 例外）、Dropbox、Google Drive（均支持 OAuth `"App Folder"` 第三方应用集成同步）
  * **高危载体文件类型**：`.terminal`（Terminal.app XML/二进制 plist 配置文件，不可签名且可隐藏窗口执行代码并绕过公证检查）、`.url`（macOS Catalina 前等价于 `open <URL>`）、`.fileloc`（CVE-2009-2811 "10years-day"，在 Catalina 修复 `.url` 后仍可触发打开本地可执行文件）、`.webarchive`、`.action` / `.caction` / `.workflow` / `.wflow`、`.tool` / `.command` / `.dylib`、`.app`、`.dmg` / `.pkg` / `.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：利用非沙箱应用与权限异常免除隔离标记

* **行为序列与强迫交互**：
  1. 在正常 macOS 机制下，App Sandboxed 应用写入的下载文件会自动附加 `com.apple.quarantine` 扩展属性，非沙箱应用则需显式调用 `xattr` / `<sys/xattr.h>` 或在 `Info.plist` 中配置 `LSFileQuarantineEnabled` 为 `<true/>`（注：原文幻灯片笔误写作 `<false/>` 时指出需委托系统打标）以开启文件隔离。
  2. 研究者 Vladimir Metnew（`@vladimir_metnew`）在 Q4 2018 至 Q1 2019 期间测试发现，至少 15 款主流即时通讯应用（Slack、WhatsApp、Telegram、Skype、Signal、Wickr 等）与主流云存储同步客户端（Keybase、Dropbox、Google Drive、OneDrive 等）均未正确对外部接收或同步的文件附加 `com.apple.quarantine` 属性；其中非 App Store 版本几乎全军覆没，Microsoft OneDrive 更通过 MSRC 说明向 Apple 安全团队申请了豁免权（entitlement），使其同步内容不打 quarantine 标记。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段终端用户侧诱骗话术（属客户端生态与系统机制缺陷暴露阶段）。

#### 阶段 2：即时通讯端静默投递与不安全文件预览/打开交互

* **行为序列与强迫交互**：
  1. **无感自动下载**：以 Telegram v1.5.8 之前版本为例，客户端内置 `"auto-downloading"` 特性，无需用户明确同意即可自动将对方发送的文件拉取到本地磁盘。
  2. **文本预览与文件名欺骗绕过**：攻击者投递二进制 plist 格式的 `.terminal` 文件（Terminal.app 配置文件，支持 XML 与 Binary 两种格式；不可签名，但一旦缺失隔离属性即不受签名与公证约束，且可配置启动不可见的 Terminal 窗口运行命令），绕过聊天客户端仅针对纯文本的预览检查；或结合文件名欺骗漏洞（如 WhatsApp CVE-2019-3571）伪装成无害文档诱导点击。
  3. **一键 `NSWorkspace.open` 触发**：大量通讯客户端内置的 `"Open"` 按钮直接调用 `NSWorkspace.open` 且不做文件扩展名与隔离属性校验；因文件缺少 `com.apple.quarantine` 标记，LaunchServices 跳过 Gatekeeper 签名/公证/恶意软件扫描，用户单击图标即实现代码执行。
* **真实诱骗原话 / 界面文案**：原文未披露具体聊天诱骗台词（研究展示了客户端界面 `"Open"` 交互按钮机制）。

#### 阶段 3：云盘生态「Sync'n'Launch」静默同步落盘

* **行为序列与强迫交互**：
  1. 针对云存储客户端场景，研究者提出 **Sync'n'Launch** 两段式攻击链：首先将恶意 `.terminal` 载荷静默同步至受害者本地同步目录。
  2. **向量 A（Keybase KBFS 无授权同步，HackerOne #430463）**：利用 Keybase 文件系统（KBFS）的合法功能，无需受害者点击同意即可将恶意 `.terminal` 文件同步至其本机，且 KBFS 在本地具有可预测的绝对路径。
  3. **向量 B（Dropbox / Google Drive `"App Folder"` OAuth 诱导）**：相比需要受害者手动接受共享文件夹，攻击者诱导受害者授权一个伪装为云端文件转换器、文件预览器或音视频编辑器的第三方应用获得 `"App Folder"` OAuth 权限（或利用现有存在漏洞的集成应用），通过 Web API 将恶意载荷静默推送并同步至受害者本地目录。
* **真实诱骗原话 / 界面文案**：原文未披露第三方 OAuth 授权页具体诱骗文本（点明伪装场景为云端文件转换器、文件预览器、图文与视频编辑器等 `"App Folder"` 集成应用）。

#### 阶段 4：快捷方式跳板触发本地载荷零弹窗执行

* **行为序列与强迫交互**：
  1. 载荷通过云盘无隔离标记同步落盘后，若同步保留 `+x` 权限可直接利用 Windtail 方式触发；否则攻击者只需向受害者发送一个指向该本地可预测路径的快捷方式文件（`.url` 或 `.fileloc`）。
  2. 在 macOS Catalina 修复 `.url`（等价于执行 `$ open <URL>`，且 `.url` 本身不受 Quarantine 追踪）前，受害者双击 `.url` 文件即可启动本地已同步的 `.terminal` 载荷；Catalina 修复 `.url` 后，攻击者转而使用 `.fileloc` 文件（CVE-2009-2811，被称为 `"10years-day"`）指向并直接打开本地无隔离标记的可执行文件或 `.terminal` 配置文件，绕过 Finder 手动执行限制并完成隐蔽代码执行。
* **真实诱骗原话 / 界面文案**：原文未披露快捷方式文件具体命名或诱导打开台词。

---

### 真实样本静态逆向与代码对抗特征

* **macOS File Quarantine 核心API与机制对比**：
  * **主动打标**：调用 `xattr` 命令行工具或 `<sys/xattr.h>` 系统调用为下载文件写入 `com.apple.quarantine` 扩展属性。
  * **委托系统打标**：在应用 `Info.plist` 中配置 `LSFileQuarantineEnabled` 键，使通过 LaunchServices 下载/写入的文件受 Quarantine 管辖。
  * **启动审查触发条件**：文件经 `LaunchServices`（如 `NSWorkspace.open` 或 `open(1)`）启动时，仅当存在 `com.apple.quarantine` 扩展属性才会触发 Gatekeeper 代码签名验证、Notarization 公证检查、恶意软件扫描及第三方应用首次启动确认弹窗。

* **高危载荷与快捷方式利用逻辑（Sync'n'Launch）**：
```bash
# 攻击链等效执行目标：通过 .url 或 .fileloc 触发已静默同步的无隔离标记 .terminal 文件
$ open /path/to/synced/file.terminal
```
  * **`.terminal` 载荷特性**：Terminal.app 首选项配置 plist 文件（支持 XML 与 Binary 双格式），无法进行代码签名，可设置启动不可见窗口并执行任意命令；若客户端缺失 File Quarantine，启动时直接绕过公证与 Gatekeeper。
  * **`.fileloc` 快捷方式（CVE-2009-2811）**：在 Apple 于 macOS Catalina 修复 `.url` 打开本地文件路径后，`.fileloc` 仍可作为本地可执行文件路径跳板使用。

* **主流厂商披露与修复时间线（原文实证记录）**：
  * **Keybase（HackerOne #430463）**：2018-10-29 报告，2018-10-30 聊天端启用 Quarantine，2018-11-02 修复 KBFS 漏洞，2019-02-06 团队完成彻底缓解，2019-09-16 公开披露。
  * **Slack**：2018-12-21 于 HackerOne 报告，2019-06-13 定级为 High，2019-08-16 修复（历时 235 天）。
  * **Telegram**：2018-12-18 报告至 `security@telegram.com`，2019-01-21（v1.5.8）修复为打开 `.terminal` 需用户确认，随后启用 macOS File Quarantine。
  * **WhatsApp**：2018-10-30 报告至 FB，2019-01-11 团队确认解决（配合文件名欺骗 CVE-2019-3571）；团队将其视作平台特性而非单一漏洞。
  * **Skype**：2019-01-22 报告至 `secure@`，2019-01-24 Microsoft 确认后静默修复。
  * **Microsoft OneDrive / Dropbox**：MSRC 回应称已获 Apple macOS 安全负责人例外授权（App Store 版使用不设置 quarantine 位的 entitlement）；Dropbox 团队表示除非无需任何用户交互，否则不将其追踪为漏洞。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Quarantine nights - OBTS v3](https://objectivebythesea.org/v3/talks/OBTS_v3_vMetnew.pdf)
