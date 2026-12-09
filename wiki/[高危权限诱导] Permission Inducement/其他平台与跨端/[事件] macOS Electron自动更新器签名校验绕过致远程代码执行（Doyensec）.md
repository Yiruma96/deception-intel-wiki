# [事件] Electron自动更新器签名校验绕过致远程代码执行（Doyensec）

* **攻击类型**：供应链与自动更新校验绕过（Fail-Open 签名绕过与命令执行）
* **活跃时间与地区**：2019-11-12（首次私下披露）— 2020-02-24（公开披露，上游 v22.3.5 发布缓解补丁） · 全球桌面端 Electron 生态 · 披露时 `electron-builder` 周下载量约 100k、被约 36k 个项目依赖、GitHub 星标超 8k；确认受影响的 Windows 应用包括 WordPress for Desktop（v4.7.0）、IOTA Trinity Wallet（随后禁用 Windows 自动更新，#2566/#2588）、Alva（v0.9.2）、MyMonero（v1.1.13）及 Cozy Drive（v3.19.0）
* **涉事软件与样本**：打包与更新框架 `electron-builder` 及其自动更新子模块 `electron-updater`（macOS 底层使用 `Squirrel.Mac`，Windows 使用 `NSIS`，Linux 使用 `AppImage`；原文明确指出本次漏洞仅影响 Windows 端 `electron-updater`，macOS 与 Linux 更新包不受影响）；核心更新清单文件 `latest.yml`；涉及提权配置属性 `isAdminRightsRequired`；原文未披露恶意样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：更新通道劫持与恶意清单投递

* **行为序列与强迫交互**：
  1. 攻击者通过入侵应用的更新服务器，或在客户端未实施严格 TLS 证书校验与证书固定（Certificate Pinning）的前提下发起网络中间人劫持，截获 Electron 应用在自动更新检查时发出的 `latest.yml` 请求。
  2. 攻击者下发篡改后的 `latest.yml` 发布定义，指向受控安装程序并匹配相应 SHA-512 校验值，同时在更新文件名中构造可破坏客户端本地校验脚本解析结构的特殊字符。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：涉事开源框架 electron-userland/electron-builder 的 GitHub 仓库页面](../../assets/report_screenshots/p1_perm/blog-doyensec-com-57cfba1492_000e3009.png)

#### 阶段 2：客户端下载与签名校验 Fail-Open 绕过

* **行为序列与强迫交互**：
  1. 存在漏洞的 Windows Electron 客户端按 `latest.yml` 指示将更新包下载至本地用户漫游目录的临时更新路径（`AppData\Roaming\<应用名>\__update__\`）。
  2. `electron-updater` 调用系统 `powershell.exe` 执行 `Get-AuthenticodeSignature`，试图提取更新包签名证书的 Common Name（`CN`）并与当前应用的 `publisherName` 进行字符串比对。
  3. 由于 `${tempUpdateFile}` 文件路径未经严格转义直接拼入校验命令，且错误处理逻辑采用 Fail-Open 设计，当异常文件名引发解析错误或校验进程报错时，更新器仅输出告警日志便默认返回通过状态，完全跳过签名合法性检查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：免告警安装、权限提升与持久化落地

* **行为序列与强迫交互**：
  1. 绕过签名核验后，客户端无任何安全警告即执行攻击者投递的安装包；若特殊文件名在校验调用阶段打破参数边界，亦可在签名检查环节直接派生外部进程实现命令执行。
  2. 在实战场景中，攻击者可对合法安装器植入后门，并利用 `electron-updater` 既有的 `isAdminRightsRequired` 特性诱导安装流程以管理员权限运行，从而以常规软件升级心智掩护恶意载荷落地与持久化驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Doyensec 在 IOTA Trinity Wallet 上复现更新签名校验阶段异常派生进程的监控截图](../../assets/report_screenshots/p1_perm/blog-doyensec-com-57cfba1492_b6344988.png)

---

### 真实样本静态逆向与代码对抗特征

* **Fail-Open 签名校验架构缺陷**：Doyensec 源码审计显示，`electron-updater` 在 Windows 端依赖 `execFile("powershell.exe", ...)` 调用 `Get-AuthenticodeSignature` 并将输出转为 JSON 后解析 `SignerCertificate.Subject` 的 `CN` 字段。当出现 `error != null || stderr` 或抛出异常时，回调直接调用 `resolve(null)` 放行（日志记录 `"Ignoring signature validation due to unknown error."`），导致任意校验失败均可退化为免验放行。
* **非参数化命令拼接边界问题**：更新文件路径 `${tempUpdateFile}` 直接嵌入单引号包裹的 PowerShell 命令字符串中，使外部可控的清单字段能够破坏命令语法结构并影响校验子进程行为。
* **修复边界与缓解方案**：维护者于 2020-02-24 在 `v22.3.5` 中缓解了直接命令注入风险，但 Doyensec 指出 Fail-Open 判定分支仍然存在。报告建议优先迁移至持续维护的 `Electron Forge`（复用内置 `autoUpdater`），在 Windows 端通过应用商店分发或引入 `minisign` 完善签名核验；同时对更新服务器实施加固与监控，并在客户端启用 TLS 证书校验与固定以抵御中间人攻击。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Doyensec (2020-02-24) — Signature Validation Bypass Leading to RCE In Electron-Updater](https://blog.doyensec.com/2020/02/24/electron-updater-update-signature-bypass.html)
