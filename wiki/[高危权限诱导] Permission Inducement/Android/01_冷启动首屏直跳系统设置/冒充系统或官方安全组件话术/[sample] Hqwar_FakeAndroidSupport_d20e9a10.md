# [sample] Hqwar（`com.wdgrlnjoufx.qdlijknlopte` / `d20e9a10`）伪装土耳其系统服务更新与仿冒 `android.support` 命名空间反射装配案

* **攻击类型**：高危权限诱导 · Android 系统服务更新仿冒、仿冒官方命名空间反射装配与拒权后转跳后台常驻权限诱导
* **活跃时间与地区**：2019 年 · 面向土耳其语用户（伪装土耳其语系统服务更新 `Servis Güncellemesi`）· 单包在野实测样本（来源 `MalRadar_2014_2021`，未披露具体感染规模与涉案金额）
* **涉事软件与样本**：伪装桌面应用与无障碍服务名 `Servis Güncellemesi`（土耳其语，意为「系统服务更新」）；包名 `com.wdgrlnjoufx.qdlijknlopte`；恶意家族 `Hqwar`；`settingsActivity` 残留模板类 `com.example.root.myapplication.MainActivity`；Manifest 声明 22 项权限，高敏权限包括 `BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`；SHA-256 `d20e9a10e37a310904d70a1b68cafc1985767d9ec026142e7e5f33ade56dcc03`（APK 大小 `611,691` 字节，归档于 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hqwar_d20e9a10e37a3109.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：同名同图标系统更新伪装与仿冒支持库命名空间藏匿

* **行为序列与强迫交互**：
  1. 样本将桌面应用名称与系统无障碍服务 `android:label` 均设为土耳其语 `Servis Güncellemesi`（服务更新），并采用相同蓝色 Android 图标，令用户在系统无障碍列表中将其误认为系统服务更新组件。
  2. 开发者将真实反射引导逻辑隐藏于仿冒官方支持库的 `android.support.*` 命名空间混淆类中，并通过运行期反射装配规避按包前缀过滤的静态检查。
* **真实诱骗原话 / 界面文案**：

> **【桌面与系统无障碍服务伪装名称】**
> * `"Servis Güncellemesi"`（土耳其语：系统服务更新）

#### 阶段 2：冷启动直入无障碍列表并隐匿能力说明

* **行为序列与强迫交互**：
  1. 冷启动后跳过应用内合理前置解释，直接引导进入系统无障碍设置列表（`DOWNLOADED APPS` 中显示 `Servis Güncellemesi Off`）。
  2. 在 `AccessibilityService` XML 配置中刻意省略 `android:description` 与 `android:summary`，导致用户点入服务详情页后仅看到系统默认空描述 `"No description provided."`，无法事先了解该服务声明的窗口内容读取与交互代操作能力。
* **真实诱骗原话 / 界面文案**：

> **【服务详情页系统呈现文案】**
> * `"Use Servis Güncellemesi"`（使用 Servis Güncellemesi）
> * `"No description provided."`（未提供任何说明）

![阶段 2 实景（本机实拍）：系统无障碍设置列表「DOWNLOADED APPS」中以蓝色 Android 图标与土耳其语「Servis Güncellemesi」伪装的服务条目](../../../../assets/samples/android/d20e9a10e37a_raw_frame.png)

#### 阶段 3：诱开「完全控制设备」权限及拒权后链式转跳后台常驻弹窗

* **行为序列与强迫交互**：
  1. 在服务详情页诱导拨动开关，弹出 Android 系统高危授权对话框询问是否允许 `Servis Güncellemesi` 完全控制设备（含「View and control screen」与「View and perform actions」两项高危能力）。
  2. 真机 UTG 实测在系统警告框点击 `Deny` 拒绝后，+2.0s 与 +10.5s 探针捕捉到应用随即拉起后台运行/电池优化豁免系统弹窗，询问是否允许 `Servis Güncellemesi` 始终在后台运行，并在屏幕下方伴随弹出 `"Enable access for 'Servis Güncellemesi'"` Toast 提示继续引导授权，随后表现为停留降级而不崩溃。
* **真实诱骗原话 / 界面文案**：

> **【系统高危权限弹窗与拒权后转跳弹窗文案】**
> * `"Allow Servis Güncellemesi to have full control of your device?"`（允许 Servis Güncellemesi 完全控制您的设备吗？）
> * `"Let app always run in background? Allowing Servis Güncellemesi to always run in the background may reduce battery life."`（是否允许应用始终在后台运行？允许 Servis Güncellemesi 始终在后台运行可能会缩短电池续航。）
> * `"Enable access for 'Servis Güncellemesi'"`（请为“Servis Güncellemesi”启用权限）

![阶段 3 实景（本机实拍）：7 步真机动态运行序列，完整记录无障碍列表、空白描述详情页、完全控制权弹窗及点选 Deny 后 2 秒内转跳后台常驻弹窗与 Toast 催促提示](../../../../assets/samples/android/d20e9a10e37a_utg_storyboard.png)

#### 阶段 4：用量统计、悬浮窗覆盖与短信拦截收割

* **行为序列与强迫交互**：
  1. 结合 `PACKAGE_USAGE_STATS` 应用使用情况统计权限与 `SYSTEM_ALERT_WINDOW` 悬浮窗权限，持续监测前台金融/目标应用切换时机并投递覆盖层。
  2. 叠加 `READ_SMS`、`RECEIVE_SMS` 与 `SEND_SMS` 权限完成短信验证码拦截与后台窃密通信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳单 DEX 与权限面**：本地确定性取证确认该 APK（`611,691` 字节）含 1 个未加壳 DEX（`353,076` 字节），无商用加壳特征，`AndroidManifest.xml` 明文声明 22 项权限，命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`。
* **关键对抗与混淆特征**：
  * **命名空间寄生**：将反射装配与核心引导代码藏匿于仿冒 `android.support.*` 白名单命名空间中，规避基于包前缀过滤的静态规则。
  * **无障碍配置遮蔽与模板残留**：无障碍 XML 配置显式开启 `accessibilityFlags` 与窗口内容读取，省略 `android:description` / `android:summary`，且 `settingsActivity` 残留开发模板类 `com.example.root.myapplication.MainActivity`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增外部网页报告（本篇为基于本地实测样本静态逆向与真机运行取证的单包独立档案；关联母事件：[Hqwar 加壳投放器伪装 Google Play Protect 与运营商服务更新诱开无障碍投放银行木马案](../../08_%E5%A4%9A%E9%98%B6%E6%AE%B5%E5%AD%90%E5%8C%85%E9%87%8A%E6%94%BE%E6%88%96%E5%90%8E%E5%8F%B0%E6%94%B9%E5%90%8D%E8%BF%9B%E7%A8%8B%E7%B4%A2%E6%9D%83/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20Hqwar%E5%8A%A0%E5%A3%B3%E6%8A%95%E6%94%BE%E5%99%A8%E4%BC%AA%E8%A3%85Google%20Play%20Protect%E4%B8%8E%E8%BF%90%E8%90%A5%E5%95%86%E6%9C%8D%E5%8A%A1%E6%9B%B4%E6%96%B0%E8%AF%B1%E5%BC%80%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%8A%95%E6%94%BE%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E6%A1%88.md)）。
* **真实下载样本**：
  * SHA-256：`d20e9a10e37a310904d70a1b68cafc1985767d9ec026142e7e5f33ade56dcc03`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hqwar_d20e9a10e37a3109.apk`（另归档于 [Hqwar__d20e9a10e3.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hqwar__d20e9a10e3.apk) 及真机 UTG 目录 [Hqwar__d20e9a10e3](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hqwar__d20e9a10e3)）
