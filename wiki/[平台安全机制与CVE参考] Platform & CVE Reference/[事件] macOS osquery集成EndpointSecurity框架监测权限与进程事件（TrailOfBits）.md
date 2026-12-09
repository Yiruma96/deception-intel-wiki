# [事件] macOS osquery集成EndpointSecurity框架监测权限与进程事件（TrailOfBits）

* **攻击类型**：macOS 端侧权限边界与进程遥测架构（面向权限滥用、未公证执行与隐蔽持久化的 EndpointSecurity 实时监测机制）
* **活跃时间与地区**：2021-10-06 首次发布、2021-11-10 博客公开 · 全球 macOS 终端（开源发布 `osquery 5.0.1`，覆盖单机与 MDM 托管企业环境）
* **涉事软件与样本**：`osquery 5.0.1`（应用包路径 `/opt/osquery/lib/osquery.app`、CLI 软链 `/usr/local/bin/osqueryi`、守护进程 `osqueryd`、包标识符 `io.osquery.agent`、Apple 开发者签名 Team ID `3522FA9PXF`）；关联 Apple 安全框架：SIP、Gatekeeper、Entitlements、EndpointSecurity API、TCC `Full Disk Access`（MDM PPPC 载荷 `com.apple.TCC.configuration-profile-policy` / `SystemPolicyAllFiles`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：系统权限收紧与应用包重构（从内核扩展迁移至用户态 EndpointSecurity）

* **行为序列与强迫交互**：
  1. Apple 自 OS X 10.11 引入 SIP 后，逐步强化 Gatekeeper、代码签名、公证及 Entitlements 限制，并废弃传统内核扩展（kext）、`kauth` 与 `OpenBSM` 审计接口，改由用户态 **EndpointSecurity** 框架提供受权限管控的内核事件订阅。
  2. 为满足 Apple 签名与受限 Entitlement 校验要求，`osquery 5.0.1` 由原先的独立命令行二进制重构为标准应用包 `/opt/osquery/lib/osquery.app`（标识符 `io.osquery.agent`），并建立自动化代码签名与公证流水线。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：终端部署与 TCC 完全磁盘访问（Full Disk Access）授权

* **行为序列与强迫交互**：
  1. 在单机交互部署中，用户安装官方 macOS 安装包后，必须进入“系统偏好设置 → 安全性与隐私 → 隐私 → 完全磁盘访问权限（Full Disk Access）”，手动为运行 `osqueryi` 的终端模拟器（如 `Terminal.app`、`iTerm2.app`）勾选授权；该 TCC 权限是启用 EndpointSecurity 的硬性前提。
  2. 在企业 MDM 托管环境中，管理员通过 `codesign` 提取 `osqueryd` 的 `CodeRequirement`，结合 `Identifier=io.osquery.agent`（`bundleID`）与 `SystemPolicyAllFiles` 构造 PPPC 配置描述文件，向受管 Mac 静默下发完全磁盘访问权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方诱骗话术（报告附图展示了 macOS 原生 TCC 权限弹窗界面与 MDM 静默授权配置结构）。

![阶段 2 实景（报告原图）：macOS 系统偏好设置“安全性与隐私”中为 iTerm.app 勾选完全磁盘访问权限（Full Disk Access）的原生授权界面](../assets/report_screenshots/p1_perm/blog-trailofbits-com-d4fcbeb93c_e16713c2.png)

![阶段 2 实景（报告原图）：通过 MDM 推送的 PPPC 配置描述文件示例，以 SystemPolicyAllFiles 向 io.osquery.agent（Team ID 3522FA9PXF）静默授予完全磁盘访问权限](../assets/report_screenshots/p1_perm/blog-trailofbits-com-d4fcbeb93c_f72e8d0d.png)

#### 阶段 3：特权启动与内核进程事件实时订阅

* **行为序列与强迫交互**：
  1. 交互调试时，操作人员以 `root` 权限执行 `osqueryi` 并显式开启事件与 EndpointSecurity 开关（`--disable_events=false`、`--disable_endpointsecurity=false`），激活基于 EndpointSecurity 的 `es_process_events` 虚拟表。
  2. 生产守护模式下，从 `4.9` 升级至 `5.0.1` 需先停止旧版 `launchd` 服务，并通过 `osqueryctl start` 复制样例 `LaunchDaemon` plist 与配置启动 `osqueryd` 守护进程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：进程签名与权限属性实时监测及能力扩展

* **行为序列与强迫交互**：
  1. 具备合法 Entitlement 的用户态 `osquery` 客户端直接从 macOS 内核接收实时进程执行（`exec`）与退出（`exit`）事件流，较传统 `OpenBSM` 具备更高的性能、可靠性与事件覆盖率。
  2. 端侧监测方据此核查异常进程路径、父子进程链、平台二进制标识及代码签名归属，并可依托相同的签名公证基础进一步扩展文件监测、内核扩展加载及 `NetworkExtension` 等受限框架接入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **EndpointSecurity 交互启用命令（防御侧遥测示例）**：
  ```bash
  sudo osqueryi --disable_events=false --disable_endpointsecurity=false
  # 虚拟表查询入口：select * from es_process_events;
  ```
* **PPPC 静默授权代码签名校验提取（`codesign` 原文示例）**：
  ```bash
  codesign -dr - /opt/osquery/lib/osquery.app/Contents/MacOS/osqueryd
  # designated => identifier "io.osquery.agent" and anchor apple generic and
  # certificate 1[field.1.2.840.113635.100.6.2.6] /* exists */ and
  # certificate leaf[field.1.2.840.113635.100.6.1.13] /* exists */ and
  # certificate leaf[subject.OU] = "3522FA9PXF"
  ```
* **关键架构特征**：通过 `com.apple.TCC.configuration-profile-policy` 绑定 `SystemPolicyAllFiles`、`IdentifierType=bundleID` 与 Apple 签名 `CodeRequirement`，构成受控环境下替代交互式 TCC 弹窗的核心授权机制；在 `es_process_events` 中重点记录进程路径、父子关系、命令行及签名/平台二进制标识，用于鉴别未公证载荷与异常提权执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Trail of Bits (2021-11-10) — Announcing osquery 5: Now with EndpointSecurity on macOS](https://blog.trailofbits.com/2021/11/10/announcing-osquery-5-now-with-endpointsecurity-on-macos)
