# [事件] MITRE ATT&CK 通讯录数据窃取规范（T1636.003 v1.1，2026-05更新）：Contacts 权限诱导、SIM 卡采集与社交裂变传播链

* **攻击类型**：Collection（信息收集）/ Post-Adversary Device Access —— 受保护用户数据：通讯录窃取（Protected User Data: Contact List，MITRE ATT&CK Mobile `T1636.003`，母技术 `T1636`，MTC 编号 `APP-13`）
* **活跃时间与地区**：规范创建于 2022-04-01、最近更新于 2026-05-12（Version 1.1） · 全球 Android 与 iOS 移动终端 · 原规范共收录 **55 项在野恶意软件与威胁行动实施记录**（覆盖 53 个恶意软件家族与 2 个威胁行动/组织 `C0033`/`G0112`，未披露统一汇总发案数或涉案金额）
* **涉事软件与样本**：
  * **受滥用系统接口与权限**：Android `Contacts Content Provider`（`ContentResolver.query(ContactsContract)`）、`READ_CONTACTS`、`WRITE_CONTACTS`（`DocSwap` 显式申请）；iOS `Contacts` 框架（`CNContactStore.enumerateContacts` 与 `CNContactFetchRequest.keysToFetch`）；SIM 卡本地联系人存储（`Android/Chuli.A`）及第三方通讯应用联系人列表（`Stealth Mango` 采集 Yahoo、AIM、GoogleTalk、Skype、QQ 等）
  * **原文收录关联伪装形态（见参考文献主题）**：伪装为安全文档查看器（`DocSwap`，Kimsuky 通过二维码分发）、正规录屏应用（`AhRat`）、全球邮政服务应用（`FakeSpy`）、COVID-19 疫情通知与诱饵（`Corona Updates`、`TangleBot`）、世界杯主题应用（`Golden Cup`）、伪装 Netflix（`SpyNote RAT`）、TikTok 仿冒应用（`Tiktok Pro`）及面向安全需求用户的诱饵（`Red Alert 2.0`）
  * **原文收录关联威胁行动与恶意家族（55 项）**：
    * **威胁行动与组织**：`C0033`（`PROMETHIUM` 使用 `StrongPity` 收集通讯录）、`G0112`（`Windshift` 在 `Operation BULL` 恶意应用中植入通讯录外泄功能）
    * **恶意软件家族**：`AbstractEmu`（`S1061`）、`Adups`（`S0309`）、`AhRat`（`S1095`）、`Android/Chuli.A`（`S0304`）、`AndroRAT`（`S0292`）、`Anubis`（`S0422`）、`Asacub`（`S0540`）、`BOULDSPY`（`S1079`）、`Cerberus`（`S0480`）、`Charger`（`S0323`）、`Corona Updates`（`S0425`）、`Crocodilus`（`S9004`）、`DCHSpy`（`S1243`）、`Desert Scorpion`（`S0505`）、`DocSwap`（`S9005`）、`DoubleAgent`（`S0550`）、`eSurv`（`S0507`）、`Exobot`（`S0522`）、`Exodus Two`（`S0405`）、`Fakecalls`（`S1080`）、`FakeSpy`（`S0509`）、`FlexiSpy`（`S0408`）、`FluBot`（`S1067`）、`Ginp`（`S0423`）、`GodFather`（`S1231`）、`Golden Cup`（`S0535`）、`GoldenEagle`（`S0551`）、`GolfSpy`（`S0421`）、`GPlayed`（`S0536`）、`Gustuff`（`S0406`）、`HenBox`（`S0544`）、`HilalRAT`（`S1128`）、`Hornbill`（`S1077`）、`INSOMNIA`（`S0463`）、`LightSpy`（`S1185`）、`Mandrake`（`S0485`）、`Monokle`（`S0407`）、`Pallas`（`S0399`）、`Pegasus for Android`（`S0316`）、`Pegasus for iOS`（`S0289`）、`Phenakite`（`S1126`）、`RatMilad`（`S1241`）、`Red Alert 2.0`（`S0539`）、`Riltok`（`S0403`）、`Rotexy`（`S0411`）、`SilkBean`（`S0549`）、`SpyC23`（`S1195`）、`SpyDealer`（`S0324`）、`SpyNote RAT`（`S0305`）、`Stealth Mango`（`S0328`）、`Sunbird`（`S1082`）、`TangleBot`（`S1069`）、`Tiktok Pro`（`S0558`）、`VajraSpy`（`S9006`）、`ViperRAT`（`S0506`）、`WolfRAT`（`S0489`）（原文未披露具体包名、签名证书或文件哈希，无关联本地样本）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒应用分发与通讯录权限获取 / 提权绕过

* **行为序列与强迫交互**：
  1. 攻击者通过恶意短信钓鱼、二维码分发（如 Kimsuky 投递伪装为安全文档查看器的 `DocSwap`）、企业应用仿冒或混入应用市场等方式将恶意应用植入目标 Android/iOS 设备。
  2. **常规诱导授权路径**：恶意应用在清单中声明并向用户申请访问通讯录权限（例如 `TangleBot` 申请查看设备联系人权限，`DocSwap` 同时请求 `READ_CONTACTS` 与 `WRITE_CONTACTS` 权限）。
  3. **自授权限与越狱/Root 静默绕过路径**：部分家族具备在设备侧自行授权能力（如 `AbstractEmu` 可自行授予联系人列表访问权限）；MITRE 指出，一旦 Android 设备被 Root 或 iOS 设备被越狱（jailbroken），攻击者即可在不经用户知情与批准的前提下直接访问系统通讯录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：调用标准系统接口或遍历第三方应用与 SIM 卡联系人

* **行为序列与强迫交互**：
  1. 获权或突破权限限制后，恶意应用调用操作系统提供的标准通讯录 API 批量导出联系人名单：在 Android 平台通过 `Contacts Content Provider` 查询联系人数据库（对应检测特征 `ContentResolver.query(ContactsContract)`）；在 iOS 平台通过 `Contacts` 框架枚举联系人对象（对应 `CNContactStore.enumerateContacts` 配合全量字段请求 `CNContactFetchRequest.keysToFetch`）。
  2. 除系统原生联系人库外，部分家族进一步扩大采集覆盖面：`Android/Chuli.A` 同时窃取手机机身存储与 **SIM 卡**内的联系人数据；`Stealth Mango` 专项提取设备内多款第三方通讯与社交应用（Yahoo、AIM、GoogleTalk、Skype、QQ 等）中的联系人列表。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：批量外传 C2 与依托真实联系人实施蠕虫式传播

* **行为序列与强迫交互**：
  1. 恶意程序将采集到的通讯录清单打包上传至攻击者控制的命令与控制（C2）服务器（如 `Riltok`、`Rotexy`、`Adups`、`BOULDSPY`、`eSurv`、`Fakecalls`、`Phenakite`、`SpyC23`、`Sunbird`、`VajraSpy` 及 `Windshift` 行动中的恶意应用）。
  2. **利用联系人列表裂变感染**：部分以短信为传播载体的恶意软件在获取通讯录后，直接利用受害者联系人列表向更多目标扩散感染（例如 `FluBot` 利用窃得的通讯录向新设备传播感染链）；银行木马（如 `Anubis`、`Cerberus`、`Crocodilus`、`Exobot`、`Ginp`、`GodFather`、`Gustuff`、`Mandrake`、`Red Alert 2.0`）与间谍木马（如 `Pegasus`、`LightSpy`、`Monokle`、`DocSwap`）亦同步将其用于目标关系测绘与后续欺诈/监控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：权限审查引导与多维管理遥测关联防御（`M1011` & `DET0679`）

* **行为序列与强迫交互**：
  1. **用户侧权限收敛指导（`M1011`）**：MITRE 强调通讯录访问属于极少常规应用才真正需要的权限（uncommonly needed permission），应指导用户在面临联系人授权请求时进行额外严格审查。
  2. **跨端管理与运行时关联检测（`DET0679`）**：避免仅凭设备管理状态孤立推断未知调用，应将应用审查/动态插桩 API 追踪、企业网络流日志与系统权限授信状态进行跨维关联，对偏离设备/应用基线、获批管理策略或预期用户工作流的序列及时告警。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **操作系统 API 与跨端检测分析原语（MITRE `T1636.003` & `DET0679`）**：
  * **Android 平台（`AN1782`）**：
    * **动态 API / 运行时追踪**：通过应用审查（Application Vetting）或插桩动态分析监测 `ContentResolver.query(ContactsContract)` 调用，重点关注 `projection=all_fields` 的全字段遍历查询。
    * **权限状态审查**：通过 Android Enterprise DPC 或应用审查核查 `DevicePolicyManager.getPermissionGrantState()` 与 `PackageManager` 清单/声明权限（如同时声明 `READ_CONTACTS` 与 `WRITE_CONTACTS` 的高风险组合）。
    * **网络流关联**：依托 Android Enterprise Network Logging / 企业 VPN 采集 `DevicePolicyManager.retrieveNetworkLogs()` 中的 `DnsEvent` / `ConnectEvent` 及 VPN 流元数据，识别本地读取后紧跟异常外连的数据外泄链。
  * **iOS 平台（`AN1783`）**：
    * **动态 API / 运行时追踪**：监测未被列入 `$ApprovedContactsApps$` 白名单的应用调用 `CNContactStore.enumerateContacts`，且 `CNContactFetchRequest.keysToFetch` 包含全部联系人键值的异常遍历行为。
    * **权限与签名审查**：通过应用审查核验代码签名权限声明（Code-signing entitlements）及 `Info.plist` 中的隐私使用说明字段（privacy usage-description keys）。
    * **网络流关联**：结合 Apple Network Extension / 企业 VPN（`NEFilterFlow` / 按应用 VPN / 安全 Web 网关流元数据）关联本地枚举与后续出站外传流量。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Protected User Data: Contact List, Sub-technique T1636.003 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1636/003)
