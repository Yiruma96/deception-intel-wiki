# [sample] Cerberus_com.hmxuxgdngpi.bkqrlzkuwzuj_a52d2105（Cerberus 银行木马 `Google Update` 伪装实样：无说明全屏读屏无障碍声明与清单-DEX 类体脱钩对抗）

* **攻击类型**：移动银行木马 / 假系统更新身份冒充（`Google Update`） × 无说明全屏读屏无障碍服务声明 × 清单与 DEX 类体脱钩对抗 × 短信/通话/通知窃密
* **活跃时间与地区**：2025-02-11 02:21:10 首次捕获（MalwareBazaar 样本池） · 面向英语及全球 Android 用户（应用与服务名均为英文 `Google Update`） · 同源池关联样本 15 个；单包大小 `2,408,259` 字节、44 个 ZIP 条目、`classes.dex` 大小 `1,063,424` 字节
* **涉事软件与样本**：伪装应用与无障碍服务名 `Google Update` · 包名 `com.hmxuxgdngpi.bkqrlzkuwzuj` · 恶意家族 `Cerberus`（标签 `Alien, apk, Cerberus, signed`） · 声明无障碍服务 `com.hmxuxgdngpi.bkqrlzkuwzuj.zWPzgfI` · 声明桌面入口 `OzGUhRlf`（附带 `android.app.role.SMS`） · 声明通知监听 `lMRsnYoHNo` · 实际 DEX 代码包 `com.tsrdeaem.stcbmi`（417 类）与 `com.ridjujclcyrc.ridjujclcyrc`（7 类） · 高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`READ_CONTACTS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_DELETE_PACKAGES`、`USE_FULL_SCREEN_INTENT` 等 · SHA-256 `a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a` · 本地样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Cerberus_a52d2105d680_a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a.zip` · `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Cerberus_a52d2105d680d029.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假 `Google Update` 系统更新身份伪装与多入口部署

* **行为序列与强迫交互**：
  1. 攻击者将木马桌面显示名称与无障碍服务名称均伪装为 `"Google Update"`，同时使用完全随机化的包名 `com.hmxuxgdngpi.bkqrlzkuwzuj` 及随机类名（如 `OzGUhRlf`、`krizifujrzi`、`ecovmewcxvmd`、`oPiZdfH` 等）构建 `targetSdk=27`（`minSdk=20`）的 APK 载荷。
  2. 主入口 `OzGUhRlf` 注册为 `MAIN/LAUNCHER` 并附带 `android.app.role.SMS` 角色声明，此外还在清单中布设无界面主题 Activity `oPiZdfH`（`NoDisplay`）及十余个随机命名 Activity 与 Service 组件。
* **真实诱骗原话 / 界面文案**：

> **【桌面与系统组件伪装名称（`AndroidManifest.xml`）】**
> * 应用图标与服务显示名称：`"Google Update"`（冒充 Google 系统更新服务）

#### 阶段 2：无说明全屏读屏无障碍服务声明与设置列表诱导

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中正式声明无障碍服务 `com.hmxuxgdngpi.bkqrlzkuwzuj.zWPzgfI`（绑定 `BIND_ACCESSIBILITY_SERVICE`），服务标签设为 `"Google Update"`，并关联配置文件 `res/xml/lhwubrqbaic.xml`。
  2. 能力配置开启 `canRetrieveWindowContent="true"`，监听全系统窗口内容与状态变更（`typeWindowContentChanged | typeWindowStateChanged`）及 `flagIncludeNotImportantViews | flagReportViewIds`，但刻意省略 `android:description` 与 `android:settingsActivity` 属性——受害者在系统无障碍服务列表中仅能看到「Google Update」标题，看不到任何真实用途说明或二级解释页。
  3. 静态代码检索中未发现本地 HTML/WebView 引导页、明文引导 Dialog 字符串或 `ACTION_ACCESSIBILITY_SETTINGS` 跳转指令，其启动后如何弹窗或跳转到设置页的交互逻辑不在静态可见类中。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项展示文案（`service zWPzgfI`）】**
> * 服务标题：`"Google Update"`（无 `android:description` 用途说明文本）

#### 阶段 3：设备管理、通知监听与短信/通话权限收割

* **行为序列与强迫交互**：
  1. 除无障碍服务外，样本清单同时集齐设备管理器（`BIND_DEVICE_ADMIN`，配置 `res/xml/iupzcrh.xml`）、通知监听服务（`BIND_NOTIFICATION_LISTENER_SERVICE`，组件 `lMRsnYoHNo`）、后台常驻与电池优化白名单（`FOREGROUND_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`RECEIVE_BOOT_COMPLETED`）以及全屏意图弹出（`USE_FULL_SCREEN_INTENT`）。
  2. 通信与媒体权限方面完整声明 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`BROADCAST_SMS`、`BROADCAST_WAP_PUSH`、`CALL_PHONE`、`READ_CONTACTS`、`RECORD_AUDIO` 与 `REQUEST_DELETE_PACKAGES`，构成典型的 Cerberus 银行木马多维控制与拦截面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静态清单-DEX 类体脱钩对抗与运行时窃密边界

* **行为序列与强迫交互**：
  1. 静态逆向发现一个关键对抗特征：唯一 `classes.dex`（`1,063,424` 字节）虽然未被常规加壳工具识别出商业加固壳（APKiD 识别为 `dexlib 2.x`），但清单中声明的全部 `com.hmxuxgdngpi.bkqrlzkuwzuj.*` 组件（含 `zWPzgfI`、`OzGUhRlf`、`lMRsnYoHNo` 及设备管理器接收器）在 `classes.dex` 中均无对应类体。
  2. `classes.dex` 内部实际仅包含 `com.tsrdeaem.stcbmi`（417 个类）与 `com.ridjujclcyrc.ridjujclcyrc`（7 个类）两个随机命名空间，全包亦无明文 `ACCESSIBILITY_SETTINGS`、C2 URL 或 HTML 覆盖层资源（静态关键词命中 `accessibility, update, pin, otp, mnemonic, loan, login`），说明其真实入口衔接与远端/覆盖层载荷依赖运行期动态加载或远端下发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包结构与随机化组件清单**：
  * APK 总大小 `2,408,259` 字节（44 个 ZIP 条目，`AndroidManifest.xml` 17,616 字节，`classes.dex` 1,063,424 字节），无 Flutter（`libapp.so=False`）、无 UniApp、无内置 WebView HTML 资产。
  * 清单声明主要 Activities：`JNGEnk`、`trohtcf`、`fwsgwryfuyi`、`OzGUhRlf`（`MAIN/LAUNCHER`）、`oPiZdfH`（`NoDisplay`）、`ludsohsh`、`aftamzufdzbu`、`lqyouft`、`krizifujrzi`、`YLolIBFD`、`ojcomwiecr`、`ecovmewcxvmd`（均位于 `com.hmxuxgdngpi.bkqrlzkuwzuj.*`）及 `com.google.android.gms.common.api.GoogleApiActivity`。
  * 清单声明主要 Services：`AZGBWMwlKYfy`、`iTGMvHCfT`、`sbClLFgFwc`、`VIKwBDUOW`、`DgrfqKcu`、`lMRsnYoHNo`（`BIND_NOTIFICATION_LISTENER_SERVICE`）、`LNyPtv`、`pAfhNm`、`ygbdaouxf`、`zWPzgfI`（`BIND_ACCESSIBILITY_SERVICE`）。
* **无障碍与设备管理配置文件**：
  * `res/xml/lhwubrqbaic.xml`：声明 `typeWindowContentChanged | typeWindowStateChanged`、`flagIncludeNotImportantViews | flagReportViewIds`、`canRetrieveWindowContent="true"`，未设置 `android:description` 与 `android:settingsActivity`。
  * `res/xml/iupzcrh.xml`：设备管理器策略配置文件。
* **声明与实现分离（Manifest-DEX 脱钩）**：
  * `AndroidManifest.xml` 中的 `com.hmxuxgdngpi.bkqrlzkuwzuj.*` 声明类在 `classes.dex` 中全部缺失；`classes.dex` 实际类分布于 `com.tsrdeaem.stcbmi`（417 类）与 `com.ridjujclcyrc.ridjujclcyrc`（7 类），且全包静态检索无 `AccessibilityService`、`performGlobalAction`、`getRootInActiveWindow` 与明文外联 URL 命中。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar Sample Entry: a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a](https://bazaar.abuse.ch/sample/a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a)
* **真实下载样本**：
  * MalwareBazaar 链接：[https://bazaar.abuse.ch/sample/a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a/](https://bazaar.abuse.ch/sample/a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a)
  * SHA-256：`a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a`
  * 本地样本总库（加密归档包，密码 `infected`）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Cerberus_a52d2105d680_a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a.zip`
  * 本地样本总库（解包 APK）：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Cerberus_a52d2105d680d029.apk`
  * 关联本地分析目录：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Cerberus__a52d2105d6/静态审计报告.md)
