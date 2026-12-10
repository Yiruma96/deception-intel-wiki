# [sample] Hqwar（`com.fqaqkdwn.uhkshvhv` / `7c2edd82`）高熵加密载荷冒充 Google Play Protect 诱开无障碍案

* **攻击类型**：高危权限诱导 · Android 官方安全组件双重冒名、高熵加密载荷脱壳与冷启动直跳系统无障碍诱导
* **活跃时间与地区**：2019 年 · 地区未限定（冒充 Google 官方组件 `Google Play Service` 与 `Google Play Protect`）· 单包在野实测样本（未披露具体感染规模与涉案金额）
* **涉事软件与样本**：伪装桌面应用 `Google Play Service`；包名 `com.fqaqkdwn.uhkshvhv`；恶意家族 `Hqwar`；无障碍服务名 `Google Play Protect`（类名 `com.fqaqkdwn.uhkshvhv.IFBInWN`）；残留模板 `settingsActivity` 类 `com.example.root.myapplication.MainActivity`；Manifest 声明 21 项权限，关键高敏权限包括 `BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`CALL_PHONE`、`RECORD_AUDIO`、`READ_CONTACTS`、`RECEIVE_SMS`、`SEND_SMS`；SHA-256 `7c2edd827709df4a5fef45c0b6556f0ade1ebfb120869e20ada7e707509a2df6`（APK 大小 `416,091` 字节，含 `unknown/include/monthly.b32` 高熵密文 `188,346` 字节，归档于 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hqwar_7c2edd827709df4a.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Google 官方安全组件双冒名与高熵密文脱壳

* **行为序列与强迫交互**：
  1. 样本将应用桌面名称伪装为 `Google Play Service`，同时将无障碍服务 `IFBInWN` 的 `android:label` 设为 `Google Play Protect` 并搭配彩色拼图图标，形成针对系统官方服务的双重冒名。
  2. 启动阶段由 `Application` 类 `com.ianigyp.nranmg.RUptMi.onCreate` 读取指针文件 `unknown/include/last.b16`，并通过 32 个同名重载混淆方法 `kBSUFVbtSvlb` 解密运行高熵密文载荷 `unknown/include/monthly.b32`（`188,346` 字节，带 4 字节小端长度头 `188342`）；多个 `ghahsb.*` Activity 设为 `android:label=""`、配 69 字节空白 PNG 图标 `zgcqisxuzp` 且开启 `excludeFromRecents=true`。
* **真实诱骗原话 / 界面文案**：

> **【桌面与系统无障碍服务伪装名称】**
> * `"Google Play Service"` / `"Google Play Protect"`

#### 阶段 2：零说明直跳系统无障碍列表与空白服务详情

* **行为序列与强迫交互**：
  1. 解密载荷运行后跳过任何应用内引导或功能说明，直接命中最顶层系统 `AccessibilitySettingsActivity`。
  2. 在 `DOWNLOADED APPS` 列表中以 `Google Play Protect`（`Off`）展示；由于 `res/xml/hpgdxqwezny.xml` 刻意省略 `android:description`，进入详情页后系统仅显示 `"No description provided."`。
* **真实诱骗原话 / 界面文案**：

> **【服务详情页系统呈现文案】**
> * `"Use Google Play Protect"`（使用 Google Play Protect）
> * `"No description provided."`（未提供任何说明）

![阶段 2 实景（本机实拍）：系统无障碍设置列表「DOWNLOADED APPS」中以拼图图标和 Google Play Protect 名称伪装的服务条目](../../../../assets/samples/android/7c2edd827709_raw_frame.png)

#### 阶段 3：触发「完全控制设备」高危授权警告框

* **行为序列与强迫交互**：
  1. 拨动服务开关后触发 Android 系统高危授权确认弹窗，请求允许 `Google Play Protect` 获得完全控制设备权限（含屏幕内容读取、覆盖他应用及代操作能力）。
  2. 在真机 UTG 测试中点击 `Deny` 拒绝授权后，应用回落至系统桌面并保持静默停留，未发生崩溃或阻断返跳。
* **真实诱骗原话 / 界面文案**：

> **【系统高危授权弹窗文案】**
> * `"Allow Google Play Protect to have full control of your device?"`（允许 Google Play Protect 完全控制您的设备吗？）

![阶段 3 实景（本机实拍）：7 步真机动态运行序列，记录无障碍列表、Google Play Protect 详情页、完全控制权系统弹窗及点选 Deny 后回落桌面保持静默的状态](../../../../assets/samples/android/7c2edd827709_utg_storyboard.png)

#### 阶段 4：全局窗口通配监听与隐私权限收割

* **行为序列与强迫交互**：
  1. 无障碍服务配置了 `canRetrieveWindowContent=True`、`isAccessibilityTool=False`，并开启全局通配事件监听与 `flagIncludeNotImportantViews`、`flagReportViewIds`，用于在获权后精确抓取目标窗口控件 ID 与文本。
  2. 配合 `PACKAGE_USAGE_STATS`、悬浮窗、通话、录音、通讯录及短信收发权限协同实施凭据窃取与通信拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **壳体结构与静态隐藏特征**：
  * APK 大小 `416,091` 字节，明文 `classes.dex`（`356,104` 字节）中 `AccessibilityService`、`DexClassLoader` 及 `ACTION_ACCESSIBILITY_SETTINGS` 代码逻辑均不可见；全包 16 个 `res/layout` 为空壳容器，无 `strings.xml`、无 `assets/` HTML。
  * 真正引导与恶意实现体封装于 `unknown/include/monthly.b32`（`188,346` 字节高熵密文），由 `com.ianigyp.nranmg.RUptMi.onCreate` → `tDrycEXjvZ.kBSUFVbtSvlb`（32 个同名重载方法）在运行期结合 `unknown/include/last.b16` 指针解密加载。
* **Manifest 明文暴露锚点**：
  * `AndroidManifest.xml` 明文声明 21 项权限（命中 `BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`RECEIVE_SMS`、`SEND_SMS` 等）及服务 `com.fqaqkdwn.uhkshvhv.IFBInWN`。
  * `res/xml/hpgdxqwezny.xml` 未配置 `android:description`，且 `settingsActivity` 残留模板字符串 `"com.example.root.myapplication.MainActivity"`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增外部网页报告（本篇为基于本地实测样本静态逆向与真机运行取证的单包独立档案；关联母事件：[Hqwar 加壳投放器伪装 Google Play Protect 与运营商服务更新诱开无障碍投放银行木马案](../../08_%E5%A4%9A%E9%98%B6%E6%AE%B5%E5%AD%90%E5%8C%85%E9%87%8A%E6%94%BE%E6%88%96%E5%90%8E%E5%8F%B0%E6%94%B9%E5%90%8D%E8%BF%9B%E7%A8%8B%E7%B4%A2%E6%9D%83/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20Hqwar%E5%8A%A0%E5%A3%B3%E6%8A%95%E6%94%BE%E5%99%A8%E4%BC%AA%E8%A3%85Google%20Play%20Protect%E4%B8%8E%E8%BF%90%E8%90%A5%E5%95%86%E6%9C%8D%E5%8A%A1%E6%9B%B4%E6%96%B0%E8%AF%B1%E5%BC%80%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%8A%95%E6%94%BE%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E6%A1%88.md)）。
* **真实下载样本**：
  * SHA-256：`7c2edd827709df4a5fef45c0b6556f0ade1ebfb120869e20ada7e707509a2df6`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hqwar_7c2edd827709df4a.apk`（另归档于 [Hqwar__7c2edd8277.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hqwar__7c2edd8277.apk) 及真机 UTG 目录 [Hqwar__7c2edd8277](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hqwar__7c2edd8277)）
