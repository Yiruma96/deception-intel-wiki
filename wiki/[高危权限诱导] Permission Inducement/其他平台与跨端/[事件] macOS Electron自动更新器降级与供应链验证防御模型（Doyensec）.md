# [事件] macOS Electron自动更新器降级与供应链验证防御模型（Doyensec）

* **攻击类型**：供应链与自动更新机制威胁（版本降级回滚、更新包完整性篡改、本地竞态替换与未测试版本注入）
* **活跃时间与地区**：2026-02-16（公开披露，历经 6 个月以上联合研究） · 全球桌面端 Electron 生态（Doyensec 与西班牙瓦伦西亚理工大学合作研究，面向 macOS 设计并可扩展至 Windows 与 Linux） · 架构级威胁建模与防御参考研究，原文未披露具体实网发案量或涉案金额
* **涉事软件与样本**：Electron 内置 `autoUpdater`（常通过 `update-electron-app` 封装并依赖 `Squirrel.Mac` / `Squirrel.Windows`）、`Electron-Builder` 的 `electron-updater`（基于 `latest.yml` 清单）；Doyensec 提出的参考防御原型 `SafeUpdater`（设计借鉴 Signal Desktop 更新思路，声明非生产就绪包）；核心受保护资产包括更新二进制（ZIP/DMG）、更新清单（`versions.json` / `<version>.yml`）、Ed25519 签名密钥与分发通道（自建更新源、Amazon S3、CDN、GitHub Releases）；无恶意样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：版本降级与未测试构建投递

* **行为序列与强迫交互**：
  1. **降级（回滚）攻击**：攻击者入侵更新服务器或通过网络中间人拦截更新清单请求，篡改版本元数据并向客户端返回旧版但携带合法签名的安装包；由于默认更新器仅核验二进制签名本身而缺乏版本单调性与清单密码学绑定，客户端自动安装存在已知历史漏洞的旧版应用，随后攻击者即可利用重新引入的旧漏洞突破端侧防线。
  2. **未测试版本注入**：当开发/预发布环境与生产发布共用相同签名密钥或更新渠道时，攻击者拦截更新流程并下发带有效签名的 alpha/beta/dev 构建，使客户端因无法从密码学或策略层面区分发布环境而引入未经审查的调试接口或新缺陷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Electron 应用自动更新遭遇版本降级（Downgrade/Rollback）攻击的交互时序图](../../assets/report_screenshots/p1_perm/blog-doyensec-com-31fdce7857_1df2daf2.png)

#### 阶段 2：分发链路与更新产物完整性篡改

* **行为序列与强迫交互**：
  1. 攻击者借助被控 CDN、更新服务器、构建流水线或在传输层保护不足时实施中间人攻击，篡改静态存储或传输过程中的更新二进制、安装器或清单元数据。
  2. 由于操作系统层面（尤其是 Windows）缺乏可靠的运行时软件完整性原生验证，而应用层补偿控制常实现不一，客户端误信篡改包来自可信来源并将其下载进入安装阶段，最终引发任意代码执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：中间人或被控分发源篡改更新二进制实施完整性攻击（Integrity Attack）的时序图](../../assets/report_screenshots/p1_perm/blog-doyensec-com-31fdce7857_0e4798ec.png)

#### 阶段 3：本地临时目录竞态替换（TOCTOU）与静默安装执行

* **行为序列与强迫交互**：
  1. Electron 自动更新器通常以完整用户权限运行，将远程下载的更新包暂存于本地临时目录并完成签名与哈希校验，随后在极少或无需用户交互的情况下应用更新。
  2. 在多用户或共享终端环境中，具备本地访问权限的攻击者利用签名校验与实际安装未基于同一文件描述符原子化执行的窗口期，将临时目录内已验证的合法更新包替换为恶意文件，导致客户端安装并执行被替换的载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：本地攻击者在校验后与安装前替换临时目录更新包的竞态攻击（Race Condition）时序图](../../assets/report_screenshots/p1_perm/blog-doyensec-com-31fdce7857_f51a6011.png)

---

### 真实样本静态逆向与代码对抗特征

* **主流更新方案能力差异**：原文对比了 Electron 官方 `autoUpdater`（仅 macOS 支持代码签名校验、需自建 HTTP/S 端点与手动管理元数据）与 `electron-updater`（支持 macOS/Windows 校验、自动生成上传 `latest.yml` 与分阶段发布），指出二者均未能系统覆盖降级、完整性篡改、本地竞态与未测试版本四类威胁。
* **SafeUpdater 纵深验证架构**：
  * **Ed25519 签名与版本强绑定**：客户端通过配置文件内置 64 位十六进制 Ed25519 公钥（`updatesPublicKey`），对清单与安装包统一验签；待签消息由 `generateMessage()` 构造为确定性格式 `${sha256Hex}-${version}`，经 `ed.verify()` 核验，从密码学层面将更新产物与特定版本号绑定以阻断未授权降级。
  * **SHA-512 端到端完整性与不可变清单**：在验签之外，对本地缓存及下载文件执行 `createHash('sha512')` 校验并与签名清单中的 `expectedSHA512` 比对；更新流程依次验证全局清单（`${updatesUrl}/releases/versions.json`）与单版本元数据（`${updatesUrl}/releases/${version}/${version}.yml`）签名，macOS 端验证通过后写入 feed JSON 再移交 `autoUpdater` 安装。
  * **受限临时存储与已知边界**：下载产物写入仅所有者具备写权限的受限临时目录，并在校验与安装环节复用同一路径以压缩竞态面；作者同时说明，由于尚未在同一文件描述符上实现完全原子化校验与安装，TOCTOU 风险不能保证彻底消除。
  * **核心安全配置控制**：`config/default.json` 提供 `updatesEnabled`、`certificateAuthority`（PEM 格式 X.509 证书，支持生产环境 TLS 证书固定）、`allowInsecureTLS`（默认 `false`，严禁生产启用）及 `downgradeEnabled`（默认 `false`，仅在显式开启运维恢复时提供受控版本选择并强制最低版本下限）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Doyensec (2026-02-16) — Building a Secure Electron Auto-Updater (SafeUpdater)](https://blog.doyensec.com/2026/02/16/electron-safe-updater.html)
