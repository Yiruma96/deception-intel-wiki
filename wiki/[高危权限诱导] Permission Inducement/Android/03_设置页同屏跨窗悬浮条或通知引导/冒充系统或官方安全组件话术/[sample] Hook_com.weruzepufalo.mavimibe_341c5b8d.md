# [sample] Hook（`com.weruzepufalo.mavimibe` / `341c5b8d`）BBVA 银行伪装与 10 品牌别名矩阵及悬浮 WebView 拒权循环案

* **攻击类型**：高危权限诱导 · Android 银行品牌仿冒、多品牌图标别名矩阵与系统悬浮窗压栈拒权循环诱开无障碍服务
* **活跃时间与地区**：2024 年 · 针对西班牙地区银行用户（伪装西班牙对外银行 `BBVA`）· 单包在野实测样本（未披露具体感染规模与涉案金额）
* **涉事软件与样本**：伪装桌面应用 `BBVA`（默认），Manifest 内嵌 10 个 `enabled="false"` 大厂 `activity-alias`（`Facebook`、`Google Play`、`Gmail`、`Contacts`、`WhatsApp`、`Youtube`、`Chrome`、`Instagram`、`TikTok`、`Telegram`）；包名 `com.weruzepufalo.mavimibe`；恶意家族 `Hook`；无障碍服务名 `BBVA4`（类名 `com.xenusihapalo.sari.vewabeyufixo.binipohi`）；设备管理器 `wozekice`（`label=" "` 单空格隐藏）；通知监听组件 `DrawerSniffer`；高危权限声明（Manifest 共 35 项权限，关键共现含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`QUERY_ALL_PACKAGES`、`CALL_PHONE`、`CAMERA`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）；SHA-256 `341c5b8d7fda09706c39fdb959897e9a983f25bb06cfa9b1a96fbfe54854086a`（APK 大小 `2,935,719` 字节，归档于 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_341c5b8d7fda0970.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：安装伪装与多品牌隐身部署

* **行为序列与强迫交互**：
  1. 样本以 `BBVA`（西班牙对外银行）作为默认桌面名称与图标完成安装，同时在 `AndroidManifest.xml` 中预置 10 个默认禁用（`enabled="false"`）的知名应用 `activity-alias`（覆盖 `Facebook`、`Google Play`、`Gmail`、`Contacts`、`WhatsApp`、`Youtube`、`Chrome`、`Instagram`、`TikTok`、`Telegram`），用于在后续阶段按需切换桌面身份。
  2. 为降低用户与视觉审查察觉，主界面 `TextView` 与设备管理器组件 `wozekice` 的标签均刻意设置为单空格 `" "`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内文字，仅见组件标签采用单空格 `" "` 进行视觉隐匿。

#### 阶段 2：延迟拉起 `type=2006` 系统悬浮窗 WebView 与持续通知催促

* **行为序列与强迫交互**：
  1. 用户启动入口 Activity `zigibe` 后，经 `sunaduloji` 延迟 `1000ms` 空白等待，随后拉起 `vipero`。
  2. `vipero` 通过 `Window.setType(2006)` 与 `WindowManager.addView` 创建全屏系统悬浮窗 WebView，并加载内置 Base64 HTML 常量 `s227` 覆盖屏幕。
  3. 同步在系统通知栏持续推送 `"BBVA / Enable BBVA4"` 横幅通知及备份通知，催促用户开启无障碍服务 `BBVA4`。
* **真实诱骗原话 / 界面文案**：

> **【通知栏持续催促横幅文案】**
> * `"BBVA"` / `"Enable BBVA4"`（请启用 BBVA4）

#### 阶段 3：强跳系统无障碍设置、小米清栈压底与「先关再开」拒权循环

* **行为序列与强迫交互**：
  1. 随后代码调用 `kaditoguha.gotoAccessibilityService()` 强行跳转至系统 `ACTION_ACCESSIBILITY_SETTINGS` 无障碍列表页；在小米机型（`SDK >= 29`）上还会附加 `FLAG_ACTIVITY_CLEAR_TASK` 清空任务栈，并同步压栈 `peruzi` 底部悬浮 WebView（`gravity=80`，加载 Base64 常量 `s228`）对设置界面进行引导遮挡。
  2. 在系统无障碍「Downloaded apps」列表中，恶意服务以 `BBVA4` 名称与鱼钩图标呈现；进入 `BBVA4` 服务详情页后，底部 `android:description` 区域直接提示用户若无障碍权限已开启则需「先关闭再重新开启」，制造开关状态错觉以诱使用户反复操作确认。
  3. 在拒权对抗设计上，`vipero.onResume` 与 `onBackPressed` 均无条件回跳 `work()` → `openAccessabilitySettings()`，形成按键返回即重拉设置页的拒权循环逻辑；在真机自动化测试环境下进入 `BBVA4` 详情页并点选拒绝后，界面回落桌面，顶部 `"BBVA / Enable BBVA4"` 通知横幅仍持续驻留。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务名称与详情页说明文案】**
> * `"BBVA4"`
> * `"If accessibility permission has been on, please turn off then turn on."`（如果无障碍权限已开启，请先关闭再开启。）

![阶段 3 实景（本机实拍）：系统无障碍设置页已下载应用列表中的 BBVA4 条目原帧（鱼钩图标，状态为 Off）](../../../../assets/samples/android/341c5b8d7fda_raw_frame.png)

![阶段 3 实景（本机实拍）：7 步真机运行序列还原，记录无障碍列表、BBVA Enable BBVA4 通知横幅、BBVA4 详情页「先关再开」英文提示及拒权返回桌面后通知持续驻留状态](../../../../assets/samples/android/341c5b8d7fda_utg_storyboard.png)

![阶段 3 实景（本机实拍 · 同序列系统授权界面参照）：进入无障碍服务开关后触发的 Android 系统「Allow ... to have full control of your device?」完全控制权高危警告弹窗流程参照](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：获权后连环收割特权与通信隐私面

* **行为序列与强迫交互**：
  1. 一旦用户开启 `BBVA4` 无障碍服务（具备 `canRetrieveWindowContent=True`、`canPerformGestures=True` 及全局通配事件监听），木马即可读取屏幕窗口内容并自动执行手势点击。
  2. 随后依托无障碍自动授权或连续引导，依次收割通知使用权（`DrawerSniffer` 通知监听）、运行时高敏权限（短信收发、通话、通讯录、相机）、小米专属悬浮窗权限（`xiaomiOverlayPermission`）与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 电池优化白名单，并借助单空格设备管理器 `wozekice` 实施防卸载与后续金融凭据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳单 DEX 与权限面**：本地二进制取证确认 APK 含 1 个未加壳 `classes.dex`（`6,781,184` 字节），无商用加壳特征，`AndroidManifest.xml` 明文声明 35 项权限。
* **关键代码锚点**：
  * 入口与延迟拉起：`com.weruzepufalo.mavimibe.zigibe#onCreate` → `Payload#start2` / `#start` → `sunaduloji`（`1000ms` 延迟）。
  * 悬浮窗与拒权循环：`vipero#work` / `#onResume` / `#onBackPressed`（调用 `Window.setType(2006)` 与 `WindowManager.addView` 全屏加载懒加载 HTML 常量 `s227`）；`peruzi#onCreate`（`gravity=80` 底部悬浮加载 `s228`）。
  * 设置跳转与服务配置：`kaditoguha#gotoAccessibilityService`；`res/xml/xonapuwuseki.xml` 配置无障碍服务 `com.xenusihapalo.sari.vewabeyufixo.binipohi`（`canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`）。
* **逐字字符串锚点**：`res/values/strings.xml#text_accessibility_service_description` = `"If accessibility permission has been on, please turn off then turn on."`；服务名 `"BBVA4"`；设备管理器 `wozekice` 与主界面 `TextView` 标签为 `" "`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增外部网页报告（本篇为基于本地实测样本静态逆向与真机运行取证的单包独立档案；关联母事件：[Hook v3 安卓木马假冒 Google Pay 与 NFC 及勒索覆盖层诱导输 PIN 卡密案](%5B事件%5D%20Hook%20v3安卓木马假冒Google%20Pay与NFC及勒索覆盖层诱导输PIN卡密.md)）。
* **真实下载样本**：
  * SHA-256：`341c5b8d7fda09706c39fdb959897e9a983f25bb06cfa9b1a96fbfe54854086a`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_341c5b8d7fda0970.apk`（另归档于 [Hook__341c5b8d7f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__341c5b8d7f.apk) 及真机 UTG 目录 [Hook__341c5b8d7f](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hook__341c5b8d7f)）
