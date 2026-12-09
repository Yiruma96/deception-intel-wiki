# [事件] Android权限安全模型十年演进与潜在有害应用（PHA）预装、OTA捆绑及篡改默认设置挑战系统综述

* **攻击类型**：系统机制与对抗生态综述 · Android 权限安全模型演进、潜在有害应用（PHA）/移动非预期软件（MUwS）与欺骗性过度申权应用（Over-privileged & Deceptive Apps）绕过手法及权限检查机制分析
* **活跃时间与地区**：2008 年 Android 发布至 2022 年（论文系统梳理 2010–2022 年安全、隐私与软件工程顶会及期刊文献，arXiv:2601.00252v1） · 全球（Google Play 拥有超过 250 万款应用运行于数十亿台设备；2023 年全球移动应用经济预计营收超 9,350 亿美元；2018 年 6 月 Google Play 单次清理近 100 万款不良应用；2018 年 Android 安全报告披露仅从 Google Play 下载应用的设备中仍有 0.08% 受 PHA 感染；研究统计 PHA 在 Google Play 平均活跃存活 **77 天**、在第三方应用商店平均存活 **34 天**；Project Strobe 实施一年内获取 SMS 与通话记录权限的应用数量下降 **98%**；Felt 等对 940 余款应用测试发现 **1/3** 存在过度申权；Paolo 等研究显示 **56%** 的应用在应用描述未说明用途的情况下使用了权限组自动授予的权限）
* **涉事软件与样本**：论文实证与图例涉及应用、库及包名：`com.whatsapp`（`AndroidManifest.xml` 四大组件与权限结构图例，含 `com.whatsapp.AppShell`、`com.whatsapp.Main`、`LocationSharingService`、`BootReceiver`、`ContactProvider`）、`Notes`（运行时短信权限弹窗图例）、`Glucosio` 糖尿病应用（因集成第三方库 `InstaBug` 意外携带 `RECORD_AUDIO` 录音权限）、`Unity framework v5.1`（向构建的应用自动注入网络与读取手机状态权限）、`Firebase` 分析与广告库；代表性研究工具与框架 `Stowaway`（Felt et al., CCS'11）、`PScout`（Au et al., CCS'12）、`Bartel et al.`（TSE'14）、`Axplorer`（Backes et al., USENIX Sec'16）、`DPSpec`（Bogdanas et al., 2017）、`Dypermin`（Lyvas et al., Computers & Security'18）、`ARCADE`（Yousra et al., CCS'18）、`Kirin`、`Ded`、`RefineDroid`、`WHYPER`、`AutoCog`、`MapperDroid`、`APER`、`AppCensus`；关键受滥用权限与 API `READ_PHONE_STATE`、`CALL_PHONE`、`READ_SMS`、`ACCESS_FINE_LOCATION`、`ACCESS_COARSE_LOCATION`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`SYSTEM_ALERT_WINDOW`（`ACTION_MANAGE_OVERLAY_PERMISSION`、`Settings.canDrawOverlays()`）、`WRITE_SETTINGS`（`ACTION_MANAGE_WRITE_SETTINGS`、`Settings.System.canWrite()`）、`BIND_ACCESSIBILITY_SERVICE`（Fratantonio 等 Cloak and Dagger 攻击组合）、`getDeviceId()`、`sendTextMessage()`、`getWifiMacAddress()`（无特定恶意样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：生态碎片化入口与多渠道植入（预装、OTA 捆绑与第三方 SDK 搭便车）

* **行为序列与强迫交互**：
  1. **设备出厂预装与 OTA 捆绑**：论文第 II-D.5 节指出，由于 Android 生态高度碎片化，潜在有害应用（PHA，涵盖木马、间谍软件、勒索软件、广告软件、钓鱼应用与点击欺诈应用）不仅靠用户主动下载，还可作为**设备预装应用（pre-installed apps）**出厂落地，或与合法系统更新一起**捆绑在空中下载更新（over-the-air updates, OTA）**中静默进入终端。
  2. **官方与第三方商店长期潜伏**：尽管 Google 引入了实时扫描器 Google Play Protect（2018 年 6 月 Play Store 移除近 100 万款不良应用），2018 年 Android 安全报告仍显示仅从 Google Play 下载应用的设备中有 0.08% 受到 PHA 影响；实证研究表明，PHA 在 Google Play 上平均可维持活跃 **77 天**，在第三方应用商店平均活跃 **34 天**。
  3. **第三方广告/分析 SDK 共享宿主权限**：免费应用普遍集成第三方广告网络、追踪器与数据经纪商库（如 `Firebase`）。由于第三方库与宿主应用代码运行在同一 UID 进程沙箱中，自动继承宿主全部权限。例如，`Unity framework v5.1` 会在开发者不知情的情况下为每款打包应用加入互联网与读取手机状态权限；糖尿病管理应用 `Glucosio` 因集成了第三方库 `InstaBug` 而携带了 `RECORD_AUDIO` 录音权限。
  4. **多 API 版本并存削弱新防护**：自 2014 年以来，市场上始终同时存在 7 个及以上活跃 Android API 级别（2018–2020 年活跃 API 级别数量较 2013–2015 年的 5–6 个翻倍；截至 2021 年初，API 30 已发布，但 2013 年发布的 API 19–23 仍占不可忽视的份额）。设备制造商缺乏快速升级大版本的动力，迫使应用长期声明宽泛的最低/最高 API 兼容范围，导致新系统的隐私管控难以落地。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：2009–2022 年 Google Play 商店可用应用数量变化趋势（2018 年 6 月清理近 100 万款不良应用形成首次显著回落，对应论文 Fig. 3）](../assets/report_screenshots/p1_perm/arxiv-org-614a74510f_cca9771c.png)

![阶段 1 实景（报告原图）：Android 应用清单（com.whatsapp）结构示例，展示权限声明与 Activity/Service/Broadcast Receiver/Content Provider 四大组件（对应论文 Fig. 4）](../assets/report_screenshots/p1_perm/arxiv-org-614a74510f_3d0b550a.png)

#### 阶段 2：安装期隐蔽、权限组自动继承与界面诱权绕过

* **行为序列与强迫交互**：
  1. **安装期全量强迫授权与细节深埋**：在 Android 6.0（API 23）之前，采用安装期“全有或全无（all-or-none）”机制，用户必须同意清单中的全部权限才能安装且无法事后撤权。即便引入运行时权限后，`normal` 级别权限（包括在 API 22 被降级为 `normal` 的网络与联网权限）仍被折叠隐藏在折叠面板下静默授予；且权限详情往往藏在距离安装按钮多次点击之外，连有经验的用户也难以在安装前核查。
  2. **权限组粒度过粗导致的自动继承滥用**：自 API 23 至 API 30，危险权限按组授予（API 27 前共 9 组：Calendar、Camera、Contacts、Location、Microphone、Phone、Sensors、SMS、Storage；API 28 新增 Call Log，API 29 新增 Activity Recognition）。应用只要获批同组内任一权限（如 `READ_PHONE_STATE`），即可自动访问同组内的 `CALL_PHONE` 等其余权限；Paolo 等研究显示，**56%** 的应用在应用描述未解释用途的前提下使用了系统自动授予的权限。
  3. **特殊权限与“Cloak and Dagger”界面劫持**：Android 6.0 引入 `SYSTEM_ALERT_WINDOW`（悬浮窗，`ACTION_MANAGE_OVERLAY_PERMISSION`）与 `WRITE_SETTINGS`（修改系统设置，`ACTION_MANAGE_WRITE_SETTINGS`）；Android 6.0 早期版本曾默认向所有应用授予 `SYSTEM_ALERT_WINDOW`。Fratantonio 等人证实仅凭 `SYSTEM_ALERT_WINDOW` 与 `BIND_ACCESSIBILITY_SERVICE` 两个权限，即可实施 **Cloak and Dagger** 系列 UI 欺骗与界面劫持攻击。
* **真实诱骗原话 / 界面文案**：原文未披露欺诈方诱导话术；文中图 5 标注了 Android 6.0+ 运行时权限弹窗的标准界面文本结构（应用 `Notes` 请求短信权限）：`"Allow Notes to send and receive text messages?"`（允许 Notes 发送和接收短信吗？）、`"Never ask again"`（不再询问复选框，在用户连续两次拒绝后出现）、`"1 of 2"`（多弹窗计数指示器）、`"DENY"`（拒绝）与 `"ALLOW"`（允许）。

![阶段 2 实景（报告原图）：Android 6.0（API 23）起引入的运行时权限请求弹窗结构标注（图标、应用名、两次拒绝后出现的“Never ask again”复选框、计数及 DENY/ALLOW 按钮，对应论文 Fig. 5）](../assets/report_screenshots/p1_perm/arxiv-org-614a74510f_dec8ff92.png)

#### 阶段 3：默认设置篡改、静默监听与跨应用协同窃密

* **行为序列与强迫交互**：
  1. **篡改默认设置与关闭安全功能**：部分 PHA 在被用户安装或激活后，立即修改系统默认设置、禁用内置安全防护功能、对设备进行 Root 提权，或削弱既有安全策略以实现跨周期长期潜伏。
  2. **持久化标识符追踪与后台传感器窃听**：欺骗性或过度申权应用通过 `READ_PHONE_STATE` 读取 IMEI（如 `getDeviceId()`）、SIM 订阅号、SIM 卡序列号、硬件序列号，并结合 `ANDROID_ID`、Google 服务框架 ID（GSF ID）及 Wi-Fi/蜂窝基站数据实施跨应用用户画像与位置追踪；研究亦证实部分视频会议应用甚至在用户处于静音状态时仍可监听麦克风与用户活动。即便 Android 8.0 引入 MAC 地址随机化，追踪网络仍转向其他标识符，且 Android 10（API 29）允许企业设备管理应用通过 `getWifiMacAddress()` 读取 MAC。
  3. **多应用合谋与移动非预期软件（MUwS）**：Google 将冒充其他应用，或未经用户同意收集设备手机号、主邮箱地址、查询已安装应用列表及关联第三方账号信息的应用界定为移动非预期软件（MUwS）。论文第 VI-G 节特别指出，现有静态与动态分析往往一次只检视单个应用，容易漏过同一或不同开发者名下**多个应用之间的协同窃密**（一个应用不直接外传，而是借助设备上另一已获权应用完成敏感信息外泄），从而违背“情境完整性（Contextual Integrity）”与“通知与同意框架（NCF）”。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：十年演进防护体系与 API-权限映射/检查研究缺口

* **行为序列与强迫交互**：
  1. **系统侧演进缓解措施**：Android 陆续引入 SELinux 强制访问控制（默认拒绝）、API 19 外置存储读写分离（注意声明 `WRITE_EXTERNAL_STORAGE` 仍隐式授予 `READ_EXTERNAL_STORAGE`）、API 23 运行时权限、API 26 MAC 随机化、API 29 情境化定位权限（`Allow only while using the app`、`Only this time` 一次性权限）与分区存储（Scoped Storage）、API 30 强制分区存储及相机/麦克风前台限定与闲置应用权限自动重置（Auto-reset）；Google Play Project Strobe 要求提交 6 页必要性文档后，一年内使用 SMS 与通话记录权限的应用锐减 **98%**。
  2. **权限检查碎片化与黑盒限制**：权限检查分散在应用二进制（`checkSelfPermission()` / `requestPermissions()`）、Java API 框架层、Native C/C++ 库乃至 Linux 内核层；部分设备驱动、精简内核与系统守护进程由 Google、蜂窝运营商与 OEM 闭源控制，导致外部难以完整还原真实鉴权逻辑。
  3. **过度申权五大结构性成因**：① 开发者误将网络/Wi-Fi 权限成对打包申请；② 官方 API 文档不完整/滞后及存在隐藏 API（hidden APIs）；③ 升级 `targetSdkVersion` 时未清理已废弃权限（IDE 不强制告警，用户对休眠权限在升级中被静默激活毫不知情）；④ 活跃 API 级别跨度过大；⑤ 逐项审计和修正清单过度声明的人力成本高。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. Android API–权限映射与过度申权检测代表性学术研究对比（论文 Table II & III）**

| 研究工作 / 工具 | 发表年份与会议 | 覆盖 Android 版本 / API 级别 | 分析方法与核心技术特征 | 源码与数据集可用性 |
| :--- | :--- | :--- | :--- | :--- |
| **Stowaway**（Felt et al.） | 2011 · ACM CCS | Android 2.2（API 8） | 基于 Randoop API 模糊测试的动态分析；测试 940+ 款应用发现 1/3 过度申权，受限于反射调用与代码覆盖率 | 源码与数据集均不可用，无法扩展 |
| **PScout**（Au et al.） | 2012 · ACM CCS | Android 2.2.3–5.1（API 10–22） | 基于 Soot 的静态分析，使用 CHA 生成控制流图（CFG）并做反向可达性遍历 | 源码与数据集均可用，不支持后续扩展 |
| **Bartel et al.** | 2014 · IEEE TSE | Android 4.0.1（API 14） | 基于 Soot + Spark 的类层次（CHA）与域敏感（field-sensitive）静态分析 | 源码与数据集均不可用 |
| **Axplorer**（Backes et al.） | 2016 · USENIX Sec | Android 4.1.1–5.1 / 7.1（API 16–25） | 基于过程间调用图与权限局部性（permission locality）的静态分析，划分 SDK / Framework / ContentProvider 三层映射 | 源码不可用，数据集可用 |
| **DPSpec**（Bogdanas et al.） | 2017 · arXiv | — | 基于 Android SDK 源码、XML 注解与 Javadoc 注释提取映射 | 源码与数据集均不可用 |
| **Dypermin**（Lyvas et al.） | 2018 · Computers & Security | Android 4.1.1、6.0（API 16、23） | 结合 Java 反射与未授权限调用抛出的运行时 `SecurityException` 动态挖掘，零误报 | 源码可用，数据集不可用 |
| **ARCADE**（Yousra et al.） | 2018 · ACM CCS | Android 7.1（API 25） | 基于路径敏感控制流图导出包含 UID 与用户检查的条件权限规范 | 源码不可用，数据集可用 |

* **2. 关键 Source/Sink 与特殊权限检查机制特征**
  - **Source / Sink 数据流定义**：典型 Source API 如 `getDeviceId()`（返回设备唯一 IMEI）；典型 Sink API 如 `sendTextMessage()`（接收短信正文与目标手机号参数并对外发送）。
  - **特殊权限显式跳转与校验接口**：
    - 悬浮窗权限 `SYSTEM_ALERT_WINDOW`：需发送 Action 为 `ACTION_MANAGE_OVERLAY_PERMISSION` 的显式 Intent，并调用 `android.provider.Settings.canDrawOverlays()` 校验授权状态。
    - 修改系统设置权限 `WRITE_SETTINGS`：需发送 Action 为 `ACTION_MANAGE_WRITE_SETTINGS` 的 Intent，并调用 `android.provider.Settings.System.canWrite()` 校验授权状态。
  - **研究缺口总结**：论文明确指出自 Android 8（API 26）起，受 AOSP 代码规模激增与 Kotlin 混编影响，开源 API–权限映射研究陷入停滞，且缺乏可复现的新版数据集与面向多应用合谋（collusion）的跨包联合检测基线。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Evolution of Android's Permission-based Security Model and Challenges - arXiv:2601.00252](https://arxiv.org/html/2601.00252v1)
