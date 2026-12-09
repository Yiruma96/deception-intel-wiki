# [事件] OBTS v8深度拆解Gatekeeper四大绕过路径与CDHash吊销失效风险及gatekeeper_user_override事件审计

* **攻击类型**：macOS Gatekeeper 准入绕过与吊销对抗（内置脚本工具链诱导执行、系统设置手动放行、供应链/包管理器旁路、Ad-hoc 签名与嵌套结构吊销绕过）
* **活跃时间与地区**：2025 年 10 月（Objective by the Sea v8 披露，含 2025 年修补漏洞 `CVE-2025-43296`）· 全球；报告未披露总感染设备数或经济损失，重点分析 `AMOS`、`ChillyHell` 等活跃恶意软件家族及 3 条本机已吊销票据缓存样本。
* **涉事软件与样本**：关联恶意家族含 `AMOS`（Atomic macOS Stealer）、`ChillyHell`（Ad-hoc 签名恶意软件）、公证窃密木马、后门及下载器；滥用载体涵盖 `Script Editor`、`Automator`、`Terminal`、`.dmg` 镜像、`Xcode` 项目及 `NPM` / `PyPI` 恶意软件包；涉事系统机制与关键标识包括 `Gatekeeper`、`Notarization`（公证）、`Ad-hoc Signing`（ARM64 架构强制要求）、`CDHash`（CodeDirectory SHA-256 指纹）、Endpoint Security `gatekeeper_user_override` 事件与 `CVE-2025-43296` 漏洞。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工诱导借助 macOS 内置工具链执行

* **行为序列与强迫交互**：
  1. 攻击者通过恶意 GitHub 仓库、搜索引擎赞助广告或伪装资源，诱导用户在非软件双击安装路径下借助 macOS 原生工具触发代码执行，从而彻底避开 Gatekeeper 拦截告警。
  2. 典型诱骗载体覆盖四类内置执行面：`Script Editor` 远程拉取脚本、`Automator` 工作流伪装压缩/文档提取器、`Terminal` 拖入 `.dmg` 内隐藏脚本或直接粘贴执行网络命令，以及在 `Xcode` 工程构建阶段中嵌入远端下载执行脚本。
* **真实诱骗原话 / 界面文案**：

> **【Automator 伪装界面引导文案】**
> * `"Click ‘Run’ button at the top right to extract and open PDF"`（中文直译：点击右上角的“Run”按钮以提取并打开 PDF）
>
> **【原文转述话术】**
> * 攻击者借恶意 GitHub 仓库、赞助广告或 `.dmg` 挂载镜像，诱导用户将隐藏脚本拖入 `Terminal`、直接执行终端下载命令，或通过 `Script Editor` 与打开 `Xcode` 项目触发无 Gatekeeper 告警的载荷执行。

#### 阶段 2：人工设置覆盖放行与多渠道旁路绕过

* **行为序列与强迫交互**：
  1. 除内建工具外，攻击者还常通过四类常规路径绕过准入：诱导用户在“系统设置”中手动覆盖拦截放行不可信应用（系统会在 Endpoint Security 层生成 `gatekeeper_user_override` 事件）；借供应链污染复用既有可信软件信任；通过 `NPM` 或 `PyPI` 恶意包绕过浏览器下载隔离标识；以及直接向 Apple 申请开发者签名与公证以合法身份投递窃密或后门载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：CDHash 吊销对抗与嵌套包绕过（CVE-2025-43296）

* **行为序列与强迫交互**：
  1. 当恶意软件被威胁情报捕获后，Apple 可依次吊销其开发者签名证书、吊销公证票据（Notary Ticket），甚至针对无证书且无公证的 ARM64 Ad-hoc 签名恶意软件（如 `ChillyHell`）通过 CloudKit 签发标记为“已吊销”的票据实施事后封杀。
  2. 然而在 `CVE-2025-43296` 修补前，攻击者可将已被吊销 CDHash 的恶意应用嵌套打包于正常应用目录结构内，或利用 `Script Editor` 模板构造签名不匹配场景，导致 Gatekeeper 在校验嵌套结构时失灵，使已被吊销的样本重新得以运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：CloudKit 票据核验与用户覆盖事件审计

* **行为序列与强迫交互**：
  1. 防御端不再单纯信任静态签名或事后吊销响应，而是将 CloudKit 公证票据状态核验、本地吊销缓存排查与 Endpoint Security 的 `gatekeeper_user_override` 覆盖行为监控串联起来，追踪已入网终端上的存量放行风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **CDHash 生成原理与 Ad-hoc 签名对抗**：`CDHash` 并非完整二进制文件的哈希，而是将可执行代码划分为 4 KB 分页并计算各页 SHA-256 后，连同代码标识符、标志位、授权（Entitlements）、资源与 `Info.plist` 哈希共同封装进 `CodeDirectory` 结构，再对该结构计算 SHA-256 所得。因 ARM64 架构强制所有代码至少具备 Ad-hoc 签名，攻击者在未持证时使用伪身份签发仍会生成确定性的 CDHash 指纹，既使得情报平台（如 VirusTotal）可按 CDHash 精准索引恶意变体，也成为 Apple 针对无证书样本下发“已吊销公证票据”的技术前提。
* **公证票据结构与防御审计方法**：
  1. **CloudKit 远端吊销状态查询**：通过 Apple CloudKit 票据投递服务（`com.apple.gk.ticket-delivery`）提交 CDHash 索引并解析返回的票据头与内容标志位（校验 `flags & 0x1` 位是否置位），可从外部独立验证特定 Ad-hoc 或公证恶意软件（如 `ChillyHell`）的吊销生效状态。
  2. **本地缓存数据库排查**：终端取证可通过查询系统本地缓存数据库 `/private/var/db/SystemPolicyConfiguration/Tickets` 中标志位为 `flags = 1` 的记录，快速核实终端是否曾接触并缓存过已被官方吊销的 CDHash 实体。
  3. **覆盖放行与补丁防线**：端侧检测规则应强订阅 `gatekeeper_user_override` 事件以实时预警人工绕过操作，并结合系统安全更新修复 `CVE-2025-43296` 消除嵌套包签名校验差异。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [When CDHash Revocation Fails to Kill - OBTS v8](https://objectivebythesea.org/v8/talks/OBTS_v8_fSaljooki.pdf)
