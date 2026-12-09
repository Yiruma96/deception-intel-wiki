# [sample] Android Antivirus Super Cleaner 伪装垃圾通知清理诱骗开启通知监听与无障碍全局控制实样

* **攻击类型**：高危权限诱导（以清理垃圾通知栏消息为合情借口，搭配 `O=Google Inc.` 伪造签名证书，诱导同时开启通知监听服务与全权无障碍服务以截获银行动态验证码并实施跨窗压栈防撤权）
* **活跃时间与地区**：捕获/归档于 `2025-2026` · 地区与具体感染/涉案金额指标在原始档案中未披露（源自 `MalwareBazaar_Live` 在野恶意样本归档，关联事件：`[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马`）
* **涉事软件与样本**：
  * **恶意家族**：`SharkBot`（`SharkBot-Cleaner` 清理伪装分支）
  * **仿冒应用名称与包名**：显示名 `Antivirus, Super Cleaner`，包名 `com.abbondioendrizzi.antivirus.supercleaner`（与同团伙 `com.abbondioendrizzi.*` 包名前缀序列一致），`SDK 30`，文件大小 `14,808,743` 字节
  * **签名证书**：伪造谷歌组织信息证书（`Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View`）
  * **高危权限与组件**：AndroidManifest 声明 35 项权限（含 32 项核心交互/功能权限及扩展声明），实测命中无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）、使用情况统计（`PACKAGE_USAGE_STATS`）、应用列表查询（`QUERY_ALL_PACKAGES`）、安装未知应用（`REQUEST_INSTALL_PACKAGES`）、悬浮窗（`SYSTEM_ALERT_WINDOW`）及修改系统设置（`WRITE_SETTINGS`）；DEX 命中 `AccessibilityService`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`notif_listener_jump`
  * **样本哈希与本地总库路径**：SHA-256 `a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c` · 本地归档位于 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot-Cleaner_a56dacc09382_a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot-Cleaner_a56dacc093823dc1.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（包装系统清理与杀毒工具形象）

* **行为序列与强迫交互**：
  1. 攻击团伙利用 `com.abbondioendrizzi.*` 包名序列制作名为 `Antivirus, Super Cleaner` 的假冒清理与杀毒工具，借助内存清理、手机加速、降温及通知栏垃圾过滤等日常实用功能吸引用户安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段推广引流话术。

#### 阶段 2：诱导安装（依托伪造谷歌证书与标准清洁界面落地）

* **行为序列与强迫交互**：
  1. 受害者安装 `14.8 MB` 大小的 `Antivirus, Super Cleaner` 安装包（`com.abbondioendrizzi.antivirus.supercleaner`，目标 `SDK 30`）。
  2. 样本使用组织字段伪造为 `Google Inc.`（`Mountain View`）的自签名证书，降低部分核验机制或用户对证书来源的警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与权限授权（借清理垃圾通知诱导开启通知监听与无障碍服务）

* **行为序列与强迫交互**：
  1. 进入应用主界面后，界面呈现高度拟真的系统优化仪表盘（展示 `49% Memory used`、`6% Storage used` 与 `Junk files`、`CPU Cooler`、`Phone boost`、`Antivirus`、`Power Saving`、`Game Booster` 六大功能图标及 `Home`、`Toolbox`、`Personal` 底部导航），以及宣称已提供安全保护天数（`Antivirus, Super Cleaner has protected your phone 1 day(s)`）的个人中心页。
  2. 当用户触发清理或防护功能时，应用以「整理清理垃圾通知栏消息（`Sort out spam notifications`）」为合情功能借口，通过 `notif_listener_jump` 引导至系统通知监听设置页，同时采取跨窗顶部通知或半透明遮罩并发压栈诱导用户授予全权无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）。

![图 1：本样本实采界面 1（SHA-256 前缀 `a56dacc09382` 真机/模拟器动态运行或包内实提画面）：真实记录 `SharkBot-Cleaner` 运行期的诱导展示与权限请求状态（画面实景：「Antivirus, Super Cleaner」清理应用主界面，显示 49% Memory used、6% Storage used，提供 Junk files、CPU Cooler、Antivirus 等功能图标，底部为 Home、Toolbox、Personal 导航）](../../../../assets/samples/android/a56dacc09382_emu_step1.png)

![图 2：本样本实采界面 2（SHA-256 前缀 `a56dacc09382` 真机/模拟器动态运行或包内实提画面）：真实记录 `SharkBot-Cleaner` 运行期的诱导展示与权限请求状态（画面实景：蓝色防病毒应用界面，盾牌图标旁写Super Cleaner已保护手机1天，仅Settings一项，底部有Home/Toolbox/Personal导航）](../../../../assets/samples/android/a56dacc09382_emu_step2.png)

* **真实诱骗原话 / 界面文案**：

> **【样本内提取诱骗功能借口】**
> * `"Sort out spam notifications"`（整理清理垃圾通知栏消息）
>
> **【本样本真机实采端内界面文案（图 1、图 2）】**
> * `"Antivirus, Super Cleaner"` / `"49% Memory used"` / `"6% Storage used"`
> * `"Junk files"` / `"CPU Cooler"` / `"Phone boost"` / `"Antivirus"` / `"Power Saving"` / `"Game Booster"`
> * `"Antivirus, Super Cleaner has protected your phone 1 day(s)"`（Antivirus, Super Cleaner 已保护您的手机 1 天）

#### 阶段 4：窃密、反制与收割（通知 OTP 截获与黑屏/防撤权）

* **行为序列与强迫交互**：
  1. 一旦获得通知监听与无障碍全局控制权限（`a11y_global_action`、`a11y_window_content`），木马即可在后台截获银行短信与推送通知中的一次性动态验证码（OTP）。
  2. 借助 `QUERY_ALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW` 与 `REQUEST_INSTALL_PACKAGES` 等高危权限组合，木马具备监测前台目标应用、叠加黑屏或诱导遮罩、自动点击对抗撤权及扩展加载后续载荷的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳单 DEX 全权无障碍与通知跳转实证**：本地静态取证确认该 APK（`14,808,743` 字节）未加壳，含 1 个明文 `classes.dex`（`3,154,812` 字节）。`AndroidManifest.xml` 共声明 35 项权限，精准命中 `BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW` 及 `WRITE_SETTINGS`；DEX 代码命中 `AccessibilityService`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content` 与 `notif_listener_jump`。
* **伪造谷歌证书与同团伙包名前缀复用**：包名 `com.abbondioendrizzi.antivirus.supercleaner` 沿用同团伙 `com.abbondioendrizzi.*` 开发者命名规律，并将签名证书主体伪造为 `CN=Android, OU=Android, O=Google Inc., L=Mountain View` 以混充系统/谷歌关联组件。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原样本档案未附独立公开网页分析链接（关联主事件档案：`[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马`）
* **真实下载样本**：
  * [MalwareBazaar 样本归档 (`a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c`)](https://bazaar.abuse.ch/sample/a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c/)
  * 完整 SHA-256：`a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot-Cleaner_a56dacc09382_a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot-Cleaner_a56dacc093823dc1.apk`
