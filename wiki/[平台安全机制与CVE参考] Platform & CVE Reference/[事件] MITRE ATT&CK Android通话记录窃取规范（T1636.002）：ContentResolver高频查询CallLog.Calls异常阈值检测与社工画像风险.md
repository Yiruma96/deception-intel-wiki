# [事件] MITRE ATT&CK 移动终端通话记录窃取技术规范（2026-05 更新）：受保护用户数据访问与检测模型

* **攻击类型**：MITRE ATT&CK 战术类别为 Collection（信息收集），父技术类别为 Protected User Data（受保护用户数据）；利用系统通话记录内容提供者接口或越狱/Root 越权采集通话日志。
* **活跃时间与地区**：规范创建于 2022-04-01，最后更新于 2026-05-12（v1.1）；适用平台为 Android 与 iOS（全球范围）。原文收录 42 项在野恶意软件与攻击活动案例，未披露具体发案总数或涉案金额。
* **涉事软件与样本**：
  * 恶意软件与行动案例（原文披露）：`AbstractEmu`、`Adups`、`AhRat`、`Android/Chuli.A`、`AndroRAT`、`BOULDSPY`、`StrongPity`（`PROMETHIUM` 行动使用）、`Corona Updates`、`DCHSpy`、`DocSwap`、`DoubleAgent`、`Drinik`、`DroidJack`、`Escobar`、`Exodus Two`、`Fakecalls`、`FinFisher`、`GoldenEagle`、`GolfSpy`、`HenBox`、`Hornbill`、`INSOMNIA`、`KoSpy`、`LightSpy`、`Monokle`、`Pallas`、`Pegasus for Android`、`Pegasus for iOS`、`RatMilad`、`Red Alert 2.0`、`SilkBean`、`SpyC23`、`SpyDealer`、`Stealth Mango`、`Sunbird`、`Tangelo`、`TangleBot`、`Tiktok Pro`、`VajraSpy`、`ViceLeaker`、`ViperRAT`、`WolfRAT`（原文未披露包名、签名证书或样本哈希，无本地样本归档）。
  * 涉事权限与接口：`READ_CALL_LOG`、`WRITE_CALL_LOG`；Android 系统 `CallLog.Calls` Content Provider（`ContentResolver` 查询接口）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：权限获取或特权限制突破

* **行为序列与强迫交互**：
  1. 在 Android 平台上，恶意应用（如 `DocSwap`、`Drinik`、`TangleBot`）向用户申请通话记录读取权限，以获取合法接口调用资格。
  2. iOS 平台本身不提供访问通话记录的标准 API；但若 Android 或 iOS 设备已被越狱或 Root，恶意软件可不经用户知情与批准直接读取通话数据（如 `INSOMNIA`、`LightSpy`、`Pegasus for iOS` 等案例）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：系统接口读取与筛选采集

* **行为序列与强迫交互**：
  1. 在 Android 端，恶意进程通过系统标准 Call Log Content Provider 接口查询并导出历史通话记录。
  2. 部分样本采用模块化或特定筛选策略采集数据，例如 `KoSpy` 借助动态加载插件收集通话记录，`HenBox` 针对性收集以 `"86"` 开头的去电号码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：通话数据外传与防御缓解

* **行为序列与强迫交互**：
  1. 窃取的通话日志随后经网络通道外传至攻击基础设施（如 `Adups`、`Exodus Two`、`FinFisher`、`Pallas`、`SpyC23`、`Stealth Mango`、`Sunbird`、`VajraSpy`）。
  2. 由于通话记录访问并非多数常规应用所需，防御侧应提示用户严格审查此类权限授予；在管理与动态监测层面，应重点关注非白名单拨号应用异常高频查询 `CallLog.Calls` 的行为、设备权限与合规状态以及对应的异常网络流量。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Protected User Data: Call Log, Sub-technique T1636.002 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1636/002)
