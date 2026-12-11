# [sample] Android_SpyMax_RawStub7Template_cde47bed（29 KB 未配置 SpyMax Stub7 原始母体样本分析）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（地下构建器原始未替换母体 + 动态 DEX 加载）
* **活跃时间与地区**：2025–2026 年在野捕获（`MalwareBazaar_Live` 收录样本）· 具体投放地区与感染量未在单包样本档案中披露
* **涉事软件与样本**：未替换应用名占位符 `[SPY_MAX_NAME_PATCH]`（包名 `spymax.stub7.suffix`，`targetSdk=22`）；恶意家族 `SpyMax-BuilderStub`（`SpyMax` 地下构建器原始 Stub7 母体）；签名证书 `Common Name: xd`；动态类 `spymax.stub7.ClassGen1`、`spymax.stub7.ClassGen9`、`spymax.stub7.ClassGen14`；高危权限与组件 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`READ_CONTACTS`、`READ_SMS`（清单共声明 28–29 项权限）；APK SHA-256 `cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax-BuilderStub_cde47bed5ec8.apk`；原始加密归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax-BuilderStub_cde47bed5ec8_cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：母体模板部署与冷启动系统兼容权限审查

* **行为序列与强迫交互**：
  1. 本样本为地下远控构建器尚未注入具体目标品牌名与业务载荷的原始未配置母体（Stub7），APK 总体积仅 `29,217` 字节，桌面以红色靶心圆点为应用图标，应用显示名原样保留模板占位符 `[SPY_MAX_NAME_PATCH]`。
  2. 由于 `AndroidManifest.xml` 将 `targetSdkVersion` 设为 `22`（规避 Android 6.0+ 动态运行时权限逐项申请限制），在真机安装并启动时，系统会先行弹出 `ReviewPermissionsActivity` 审查页面，集中列出 `SMS`、`Call logs`、`Contacts`、`Files and media`、`Camera`、`Microphone`、`Location` 与 `Phone` 等高危权限开关并默认全部开启，底部提供 `Cancel` 与 `Continue`。
  3. 点击 `Continue` 后进入桌面启动器（`NexusLauncherActivity`），系统随即弹出旧版 Android 兼容性警告框（提示 `[SPY_MAX_NAME_PATCH]` 针对旧版 Android 构建并建议检查更新或联系开发者），点击 `OK` 关闭后可于应用抽屉见 `[SPY_MA...` 图标。
* **真实诱骗原话 / 界面文案**：

> **【构建器未替换应用显示名占位符（`AndroidManifest.xml` 与桌面实采）】**
> * `"[SPY_MAX_NAME_PATCH]"`（构建器模板预留占位字符串，正式投产构建时由操作者替换为微信、快递、政务或钱包等目标伪装品牌名）

![阶段 1 实景（本机实拍）：真机 UTG 8 帧记录，依次呈现 ReviewPermissionsActivity 对 [SPY_MAX_NAME_PATCH] 的权限审查页、旧版 Android 兼容性弹窗、应用抽屉红色靶心图标及尝试静态跳转 spymax.stub7.ClassGen9/14/1 组件](../../../../assets/samples/android/cde47bed5ec8_utg_storyboard.png)

#### 阶段 2：极薄骨架运行期动态 DEX 加载机制

* **行为序列与强迫交互**：
  1. 样本在桌面被点击或通过内部静态组件路由尝试拉起 `spymax.stub7.ClassGen9`、`spymax.stub7.ClassGen14`、`spymax.stub7.ClassGen1` 时，由于其本体仅包含极薄骨架与动态加载器（`dynamic_dex_loader`），真实诱导页面与远控模块依赖运行期解密或动态加载二阶段 DEX 载荷。
  2. 在该未配置母体状态的动态实测中，组件跳转未展示应用自身前端界面，也未呈现具体业务诱导图文或浮层弹窗。
* **真实诱骗原话 / 界面文案**：原文与实测未披露本阶段具体话术（本样本为尚未填充具体品牌话术的原始构建器母体）。

#### 阶段 3：无障碍服务清单预置与完全控制权限目标流程

* **行为序列与强迫交互**：
  1. 尽管体积精简，母体清单与 DEX 已明文预置 `AccessibilityService` 与 `BIND_ACCESSIBILITY_SERVICE` 权限声明，为派生马甲提供统一的无障碍申请底座。
  2. 当构建器注入品牌配置与引导布局后，衍生变体会将受害者引导至系统「Accessibility」（无障碍）服务列表并点开对应服务条目，随后在系统弹出的完全控制警告框（列明可查看并控制屏幕、查看并执行操作）中诱导用户点击 `Allow` 完成授权。
* **真实诱骗原话 / 界面文案**：原文未披露本母体具体无障碍服务说明原文（尚未完成品牌字段替换）。

![阶段 3 实景（系统机制参照：同序列样本 0960616a0aeb 实拍）：展示 Android 系统 Accessibility 服务列表、缺失用途描述的服务详情页及完全控制授权确认框流转机制](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：权限协同与远控窃密收割能力

* **行为序列与强迫交互**：
  1. 在衍生样本完成无障碍授权后，结合母体清单已声明的 `SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`READ_CONTACTS` 与 `READ_SMS` 等权限，恶意载荷即可实施屏幕内容读取、自动点击授权、联系人及短信窃取、系统设置修改与覆盖层遮罩等远控收割行为。
  2. 该 29 KB 母体直接解释了在野捕获的大量不同伪装品牌（社交、电商、政务、加密货币钱包）样本为何共享完全一致的底层权限结构与静态代码指纹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与未加壳特征**：标准未加壳 APK，文件总大小 `29,217` 字节，仅含 1 个未加密 DEX 文件（共 `41,896` 字节），无商用加壳特征。
* **清单一览与高危组件命中**：`AndroidManifest.xml` 声明 28–29 项权限，DEX 与清单明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`。
* **构建器母体与动态加载指纹**：包名固定为 `spymax.stub7.suffix`，`targetSdk=22`，应用名称保留未替换占位符 `[SPY_MAX_NAME_PATCH]`，签名证书为单字符常见自签 `Common Name: xd`，DEX 内含 `dynamic_dex_loader` 动态加载逻辑及 `spymax.stub7.ClassGen1`、`ClassGen9`、`ClassGen14` 类定义。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 `MalwareBazaar_Live` 收录单包实样静态逆向与动态实测归档）
* **真实下载样本**：
  * `SpyMax-BuilderStub` APK（SHA-256：`cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098`）：
    * 样本总库载荷归档：[SpyMax-BuilderStub_cde47bed5ec8.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax-BuilderStub_cde47bed5ec8.apk)
    * 样本总库原始加密归档（密码 `infected`）：[SpyMax-BuilderStub_cde47bed5ec8_cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax-BuilderStub_cde47bed5ec8_cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098.zip)
    * 语料库解包实体：[cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/cde47bed5ec83e29/cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098.apk)
    * 语料库原始归档：[cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/cde47bed5ec83e29f6455ec35228c3f56d488393668f5b720b79fcd6cb3bc098.zip)
