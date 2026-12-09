# [sample] 南亚 DoNot（APT-C-35）三源同名系统组件伪装与无障碍窃密事件（Android Sys / fde7ca90）

* **攻击类型**：APT 定向鱼叉间谍攻击 / 安卓无障碍服务诱导与自隐藏木马（系统组件三源同名伪装 + 不可取消冷启动强跳 + 离屏禁用桌面入口）
* **活跃时间与地区**：首次发现于 2019 年 · 南亚地区（DoNot Team / APT-C-35 针对南亚政军目标的定向间谍行动）；未披露具体感染量与涉案金额。
* **涉事软件与样本**：
  * 恶意家族：`donot`（DoNot Team / APT-C-35）
  * 伪装应用名称与包名：`Android Sys`（包名 `com.androidsys.app`，伪造系统级 Android 组件身份）
  * 系统无障碍列表服务名：`Android Sys`
  * 文件形态与体积：未加壳标准 APK（`616,911` 字节，内含 1 个明文 DEX 共 `361,608` 字节）
  * 高危声明权限（`AndroidManifest.xml` 共声明 24 项权限）：`BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`
  * 样本哈希：SHA-256 `fde7ca904d9ae72ea7e242ee31f7fbaee963937341ca2863d483300828a4c6e0`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/donot_fde7ca904d9ae72e.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向投放与系统组件身份伪装

* **行为序列与强迫交互**：
  1. 攻击者作为 DoNot Team（APT-C-35）定向行动的一部分，向南亚政军目标投放安卓木马 APK。
  2. 应用包名设定为 `com.androidsys.app`，桌面应用名设置为 `Android Sys`，在安装后以系统级 Android 组件身份混淆用户视听。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：冷启动不可取消弹窗与强跳无障碍设置

* **行为序列与强迫交互**：
  1. 应用冷启动后立即弹出不可取消的原生系统风格对话框（无跳过选项），要求用户为 `Android Sys` 授予无障碍服务权限。
  2. 对话框仅提供单一确认按钮，点击后直接强制跳转至系统“无障碍”设置页面，省去常规应用的说明页或暂缓分支。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 冷启动即以不可取消的原生弹窗，要求用户为与桌面同名的 `'Android Sys'` 无障碍服务授权，并提供单一按钮直达系统无障碍设置页。

#### 阶段 3：三源同名绑定完成无障碍诱导授权

* **行为序列与强迫交互**：
  1. 应用的桌面显示名称、无障碍服务 `android:label` 以及无障碍服务说明 `android:description` 三者全部硬绑定至同一字符串资源 `@string/app_name`（解析为 `Android Sys`）。
  2. 当受害者跳转至系统无障碍服务列表时，服务条目名称与说明完全呈现为 `Android Sys`，致使用户难以区分其与内置系统组件，从而诱导完成无障碍服务开启。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务名称与说明标签】**
> * `"Android Sys"`（应用桌面名、无障碍服务 `android:label` 与 `android:description` 三源同用 `@string/app_name`）

#### 阶段 4：离屏自禁用桌面图标与敏感数据窃取

* **行为序列与强迫交互**：
  1. 一旦用户离开主界面触发 `onPause` 回调或按下返回键触发 `onBackPressed` 回调，木马立即调用 `setComponentEnabledSetting` 禁用自身的桌面启动组件，瞬间抹除桌面图标入口以躲避排查。
  2. 驻留后依托 `AccessibilityService`、`AccessibilityNodeInfo` 及声明的短信、通讯录与系统设置修改权限实施敏感信息窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 明文结构**：实测 `donot__fde7ca904d.apk` 为未加壳标准 APK（体积 `616,911` 字节），包含 `1` 个明文 DEX 文件（`361,608` 字节），未检出商用加壳保护特征。
* **Manifest 权限与关键组件**：`AndroidManifest.xml` 共声明 `24` 项权限，关键权限与无障碍核心组件在 Manifest 及 DEX 中明文可读：
  * 高敏权限：`BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`
  * 无障碍接口：`AccessibilityService`、`AccessibilityNodeInfo`
* **三源同名混淆与反查隐藏代码机制**：
  * **三源同指**：桌面应用名、无障碍配置 `android:label` 与 `android:description` 均引用 `@string/app_name`（`Android Sys`），配合不可取消单按钮冷启动弹窗构建短链低噪诱导。
  * **类名混淆**：DEX 代码采用短标识符混淆（如 `a.b`、`b.b.a.a` 等）。
  * **瞬时自隐藏**：在主 Activity 的 `onPause` 与 `onBackPressed` 生命周期方法中调用 `setComponentEnabledSetting` 禁用自身 Launcher 组件，实现离开界面即隐形。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立新增网页全文（本档案基于本地安卓样本池静态逆向与真机测试归档整理；关联母事件档案为 `[APT] DoNot Team APT-C-35 地理围栏RTF远程模板注入定向窃密.md`）。
* **真实下载样本**：
  * SHA-256：`fde7ca904d9ae72ea7e242ee31f7fbaee963937341ca2863d483300828a4c6e0`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/donot_fde7ca904d9ae72e.apk`（另存本地真机测试目录：`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/donot__fde7ca904d`）
