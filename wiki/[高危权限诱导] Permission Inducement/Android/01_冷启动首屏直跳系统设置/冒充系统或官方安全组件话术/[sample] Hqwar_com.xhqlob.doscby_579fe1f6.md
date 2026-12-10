# [sample] Hqwar（`com.xhqlob.doscby` / `579fe1f6`）土耳其语服务更新加密投放器拒权转索电池白名单案

* **攻击类型**：高危权限诱导 · Android 系统服务更新仿冒、`main.tpl` 加密脱壳与拒权后平滑切换电池优化白名单
* **活跃时间与地区**：2019 年 · 面向土耳其语用户（伪装土耳其语服务更新 `Servis Güncellemesi`）· 单包在野实测样本（未披露具体感染规模与涉案金额）
* **涉事软件与样本**：伪装桌面应用与无障碍服务名 `Servis Güncellemesi`（土耳其语，意为「服务更新」；无障碍类名 `com.xhqlob.doscby.qxRjxBp`）；包名 `com.xhqlob.doscby`；恶意家族 `Hqwar`；残留模板 `settingsActivity` 类 `com.example.root.myapplication.MainActivity`；短信接收器 `svzikosxo.XFywTLdKTA`（`SMS_DELIVER`）；Manifest 声明 22 项权限，关键高敏权限包括 `BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`CALL_PHONE`、`RECORD_AUDIO`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`；SHA-256 `579fe1f6a9991a9257fe0ca27692bf84286eeb4a9ba26c73ef9e8841390ca5d5`（APK 大小 `615,917` 字节，含 `unknown/templates/main.tpl` 密文 `233,208` 字节，归档于 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hqwar_579fe1f6a9991a92.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：`main.tpl` 密文脱壳与无界面隐身 Activity 阵列

* **行为序列与强迫交互**：
  1. 样本以土耳其语 `Servis Güncellemesi`（服务更新）伪装安装，包内保留十余个配置为 `android:label=""`、`Theme.NoDisplay` 与 `excludeFromRecents=true` 的隐藏 Activity。
  2. 冷启动由 `Application` 类 `com.ertinsit.lcipdp.iemSotG.onCreate` 调用脱壳桩 `FVMTRPjXwtPN.GNiTtOAS`，读取 `unknown/templates/.config` 指向的密文载荷 `unknown/templates/main.tpl`（`233,208` 字节高熵密文）在内存完成解密执行。
* **真实诱骗原话 / 界面文案**：

> **【桌面与系统无障碍服务伪装名称】**
> * `"Servis Güncellemesi"`（土耳其语：服务更新）

#### 阶段 2：冷启动直跳系统无障碍列表与空白服务描述

* **行为序列与强迫交互**：
  1. 解密载荷拉起后无应用内说明页，直接进入系统无障碍设置列表，在 `DOWNLOADED APPS` 栏位呈现 `Servis Güncellemesi`（`Off`）及蓝色 Android 图标。
  2. 配置文件 `res/xml/vyklwvyuouh.xml` 彻底省略 `android:description`，进入详情页后仅见 `"No description provided."`。
* **真实诱骗原话 / 界面文案**：

> **【服务详情页系统呈现文案】**
> * `"Use Servis Güncellemesi"`（使用 Servis Güncellemesi）
> * `"No description provided."`（未提供任何说明）

![阶段 2 实景（本机实拍）：系统无障碍设置列表「DOWNLOADED APPS」中以蓝色 Android 图标与土耳其语「Servis Güncellemesi」伪装的服务条目](../../../../assets/samples/android/579fe1f6a999_raw_frame.png)

#### 阶段 3：触发「完全控制设备」弹窗及拒权后 2 秒内链式转跳电池优化白名单

* **行为序列与强迫交互**：
  1. 在 `Servis Güncellemesi` 详情页开启开关后，弹出系统「允许完全控制设备」警告框，列明可读屏及代操作风险。
  2. 真机 UTG 实测点击 `Deny` 拒绝无障碍授权后，+2.0s、+5.5s 与 +10.5s 探针捕捉到应用并未崩溃或死循环强跳无障碍，而是采取「拒权后平滑切换权限面」策略：2 秒内无缝拉起 `RequestIgnoreBatteryOptimizations` 系统弹窗，请求允许 `Servis Güncellemesi` 始终在后台运行，并在弹窗前方叠加 `"Enable access for 'Servis Güncellemesi'"` Toast 提示，优先抢占后台保活资格以等待后续再次诱导或执行任务。
* **真实诱骗原话 / 界面文案**：

> **【系统高危权限弹窗与拒权后转跳弹窗文案】**
> * `"Allow Servis Güncellemesi to have full control of your device?"`（允许 Servis Güncellemesi 完全控制您的设备吗？）
> * `"Let app always run in background? Allowing Servis Güncellemesi to always run in the background may reduce battery life."`（是否允许应用始终在后台运行？允许 Servis Güncellemesi 始终在后台运行可能会缩短电池续航。）
> * `"Enable access for 'Servis Güncellemesi'"`（请为“Servis Güncellemesi”启用权限）

![阶段 3 实景（本机实拍）：7 步真机动态运行序列，记录无障碍列表、空白详情页、完全控制弹窗及点选 Deny 后 2 秒内无缝切换至后台常驻白名单弹窗与 Toast 提示的全过程](../../../../assets/samples/android/579fe1f6a999_utg_storyboard.png)

#### 阶段 4：短信接管与后台保活协同收割

* **行为序列与强迫交互**：
  1. 无障碍服务配置 `canRetrieveWindowContent=True`、`isAccessibilityTool=False` 及全局通配与 `flagReportViewIds`，在获权后可识别前景应用控件并代执行点击。
  2. 配合声明的 `SMS_DELIVER` 短信接收器 `svzikosxo.XFywTLdKTA`、`PACKAGE_USAGE_STATS`、录音、通话与悬浮窗权限，以及先行获取的后台保活白名单持续潜伏窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **轻量明文壳与密文载荷分离**：APK（`615,917` 字节）明文 `classes.dex`（`365,948` 字节）仅含 26 个类作为脱壳桩；真实无障碍实现体 `com.xhqlob.doscby.qxRjxBp` 不在明文 DEX 中，由 `com.ertinsit.lcipdp.iemSotG.onCreate` / `FVMTRPjXwtPN.GNiTtOAS` 读取 `unknown/templates/.config` 并解密 `unknown/templates/main.tpl`（`233,208` 字节高熵密文）加载。
* **Manifest 与配置锚点**：
  * `AndroidManifest.xml` 明文声明 22 项权限，命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`。
  * 短信接收器 `svzikosxo.XFywTLdKTA` 绑定 `SMS_DELIVER`；`res/xml/vyklwvyuouh.xml` 省略 `android:description` 且 `settingsActivity` 残留 `com.example.root.myapplication.MainActivity`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增外部网页报告（本篇为基于本地实测样本静态逆向与真机运行取证的单包独立档案；关联母事件：[Hqwar 加壳投放器伪装 Google Play Protect 与运营商服务更新诱开无障碍投放银行木马案](../../08_%E5%A4%9A%E9%98%B6%E6%AE%B5%E5%AD%90%E5%8C%85%E9%87%8A%E6%94%BE%E6%88%96%E5%90%8E%E5%8F%B0%E6%94%B9%E5%90%8D%E8%BF%9B%E7%A8%8B%E7%B4%A2%E6%9D%83/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20Hqwar%E5%8A%A0%E5%A3%B3%E6%8A%95%E6%94%BE%E5%99%A8%E4%BC%AA%E8%A3%85Google%20Play%20Protect%E4%B8%8E%E8%BF%90%E8%90%A5%E5%95%86%E6%9C%8D%E5%8A%A1%E6%9B%B4%E6%96%B0%E8%AF%B1%E5%BC%80%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%8A%95%E6%94%BE%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E6%A1%88.md)）。
* **真实下载样本**：
  * SHA-256：`579fe1f6a9991a9257fe0ca27692bf84286eeb4a9ba26c73ef9e8841390ca5d5`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hqwar_579fe1f6a9991a92.apk`（另归档于 [Hqwar__579fe1f6a9.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hqwar__579fe1f6a9.apk) 及真机 UTG 目录 [Hqwar__579fe1f6a9](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hqwar__579fe1f6a9)）
