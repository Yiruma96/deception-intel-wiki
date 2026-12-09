# [事件] macOS Intego X9 netupdated XPC PID复用与安装包TOCTOU掉包提权Root（Quarkslab 2026）

* **攻击类型**：本地权限提升 / XPC 鉴权绕过与更新包校验竞态（TOCTOU）
* **活跃时间与地区**：2025-11-12（研究验证期）至 2026-03-20（Quarkslab 公开技术报告） · 面向全球 macOS 终端用户 · 由 Quarkslab 研究员 Mathieu Farrell 披露，系 Intego X9 macOS 提权研究系列第三篇
* **涉事软件与样本**：Intego X9 安全套件更新机制，涉事组件包括以 Root 运行的更新守护进程 `com.intego.netupdated`（配置 `/Library/LaunchDaemons/com.intego.netupdate.daemon.plist`，关联 Bundle `com.intego.NetUpdate`，暴露 MachService `com.intego.netupdate.daemon.agent`）、`NetUpdate Installer`、`NetUpdate Checker` 及 `.nupkg` / `.pkg` 更新归档

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：特权更新服务暴露与 XPC 信任边界绕过

* **行为序列与强迫交互**：
  1. Intego X9 在 macOS 中部署了常驻 Root 守护进程 `com.intego.netupdated`，通过 `com.intego.netupdate.daemon.agent` MachService 接收客户端更新管理请求。
  2. 其 XPC 连接校验依赖易被竞态复用的进程标识（PID），而非不可复用的审计令牌，使本地低权限进程可在无管理员密码弹窗的前提下绕过客户端代码签名限制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Binary Ninja 静态分析中 NUDaemonAgent 监听器及其暴露的 NUNetUpdateSettingsInterface 协议结构](../assets/report_screenshots/p1_perm/blog-quarkslab-com-c720db0f55_ae2af69e.png)

#### 阶段 2：篡改更新器配置并重定向至本地更新源

* **行为序列与强迫交互**：
  1. 绕过 XPC 鉴权后，低权限调用方得以访问 `NUDaemonAgent` 暴露的配置读写接口，查询并改写 NetUpdate 运行参数。
  2. 通过启用本地检查开关并指定本地目录路径，将原本面向官方远端服务器的更新拉取流程重定向为读取本地提供的 `.nupkg` 更新文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：NUNetUpdateSettingsInterface 协议中暴露的更新配置读取与写入方法列表](../assets/report_screenshots/p1_perm/blog-quarkslab-com-c720db0f55_2b8144c2.png)

#### 阶段 3：安装包验签与 Root 安装间的 TOCTOU 竞态提权

* **行为序列与强迫交互**：
  1. 本地更新流程解析 `.nupkg` 属性列表，提取并还原其中的 `.pkg` 安装包至非特权用户可访问的 `/private/tmp` 目录，随后由 `NetUpdate Installer` 调用签名校验逻辑核验该文件合法性。
  2. 由于签名校验（Time-of-Check）与后续 Root 权限执行安装（Time-of-Use）之间存在竞态时间窗，且未在仅 Root 可写的隔离目录中绑定校验对象，更新器在通过合法包签名校验后可能安装被替换的未签名恶意包，最终在无用户交互状态下以 Root 权限执行安装逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **守护进程与暴露服务**：`/Library/LaunchDaemons/com.intego.netupdate.daemon.plist` 配置 `RunAtLoad` 与 `KeepAlive` 常驻启动 `/Library/Intego/netupdated.bundle/Contents/MacOS/com.intego.netupdated`，并注册 MachService `com.intego.netupdate.daemon.agent`。
* **核心 Objective-C 类与方法**：`NUDaemonAgent` 通过 `NUNetUpdateSettingsInterface` 协议暴露 `requestNetUpdateSettingsWithCompletionHandler:` 与 `setNetUpdateSettings:completionHandler:`，内部交由 `NUNetUpdateSettings` 完成配置字典（含 `localCheckOnOff`、`localCheckPath`、`backgroundUpdateOnOff` 等键）的同步与通知（`synchronize`、`notifySettingsDidChange`）。
* **更新归档结构与防御要点**：`.nupkg` 本质为 XML Property List，包含 `PACKAGE`、`PRODUCT_INFO` 及 `VERSION` 键，经 `NUPackage` 类 `encryptDecryptData:` 处理后释放 `.pkg` 至 `/private/tmp`，再由 `NetUpdate Installer` 结合内嵌公钥调用 `validateBase64Signature:key:` 验签。架构修复需淘汰基于 PID 的 XPC 鉴权（改用 `audit_token_t`），并在验签与安装全周期内将安装包隔离至仅 Root 可写目录以消除 TOCTOU 竞态。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Quarkslab — Intego X9: Never Trust My Updates (netupdated XPC PID Reuse + Package TOCTOU Root LPE)](https://blog.quarkslab.com/intego_lpe_macos_3.html)
