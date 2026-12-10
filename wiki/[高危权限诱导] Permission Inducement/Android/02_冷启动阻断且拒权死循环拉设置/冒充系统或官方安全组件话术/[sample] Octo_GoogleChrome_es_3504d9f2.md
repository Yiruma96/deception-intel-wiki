# [sample] Octo（com.travelabout8 / 3504d9f2）仿冒 Google Chrome 西语设备保护恐吓与拒权重弹逆向剖析

* **攻击类型**：高危权限诱导 · 仿冒浏览器应用诱骗开启 Android 无障碍服务（Accessibility Service）与设备管理器（Device Admin）
* **活跃时间与地区**：2023 年在野捕获 · 面向西班牙语受众（界面与通知均含西班牙语诱导文本）· 单包真机 UTG 实测复现共 4 节点 / 7 边，共 9 帧完整轨迹（0 截断），拒权探测结论为 `RELAUNCHED_LURE_DIALOG`
* **涉事软件与样本**：伪装应用名 `Google Chrome` ｜ 恶意家族 `Octo`（关联事件：`[事件] Octo2借仿冒Chrome与NordVPN叠加Zombinder诱装plugin插件黑屏远控.md`） ｜ 包名 `com.travelabout8` ｜ 无障碍服务 `com.travelabout8.p040l`（配置 `res/xml/phpnse.xml`） ｜ 原生加载库 `libgiyW.so` ｜ 加密载荷 `raw/sloaaugs`（459,352 字节） ｜ 高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS`（AndroidManifest 共声明 35 项权限） ｜ SHA-256 `3504d9f2a2fdf021a382be4e2603acbdb5550ac2ddf26f62da1c2227b1f7f400` ｜ 样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_3504d9f2a2fdf021.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装安装与原生壳内存解密启动

* **行为序列与强迫交互**：
  1. 样本以 `Google Chrome` 作为桌面显示名称与无障碍服务名称诱导受害者安装侧载 APK（包名为 `com.travelabout8`，APK 总大小 `1,847,115` 字节）。
  2. 应用启动后，外层通过原生库 `libgiyW.so`（JNI 锚点 `Java_com_travelabout8_ULKkhHuxzPtRfGp_pRGFNbuT`）解密存于 `raw/sloaaugs`（`459,352` 字节）中的加密业务载荷。
  3. 载荷解密后立即拉起 `p021c` WebView 引导页面，并在系统通知栏驻留西语“启用服务”通知横幅，形成跨窗施压。
* **真实诱骗原话 / 界面文案**：

> **【仿冒应用身份与系统通知横幅文案】**
> * `"Google Chrome"`（中文直译：谷歌浏览器——伪装系统与桌面应用显示名）
> * `"Habilite el servicio"` / `"Google Chrome"`（中文直译：“启用服务 / Google Chrome”——顶部常驻通知横幅施压）

#### 阶段 2：应用内 WebView 分步寻路诱导与西语 Toast 催促

* **行为序列与强迫交互**：
  1. `p021c` WebView 引导页首次加载后展示浅色全屏引导卡片，将“开启无障碍服务”拆解为两步极简操作，并放置蓝色 `Open Settings` 跳转按钮。
  2. 页面底部同步弹出西班牙语提示条 `"Activar Servicio Google Chrome"`，与顶部通知横幅 `"Habilite el servicio / Google Chrome"` 形成上下夹击，催促用户点击 `Open Settings` 进入系统无障碍设置。
* **真实诱骗原话 / 界面文案**：

> **【WebView 引导页与 Toast 催权文案】**
> * `"Enable Accessibility Service"`（中文直译：“启用无障碍服务”）
> * `"• Find 'Google Chrome'"`（中文直译：“• 找到 'Google Chrome'”）
> * `"• Set switch ON"`（中文直译：“• 将开关设为开启”）
> * `"Open Settings"`（中文直译：“打开设置”——引导跳转按钮）
> * `"Activar Servicio Google Chrome"`（中文直译：“激活 Google Chrome 服务”——底部提示条文案）

![阶段 2 实景（本机实拍）：`p021c` WebView 单帧高清画面，顶部悬停西语通知 `"Habilite el servicio / Google Chrome"`，主界面呈现 `"Enable Accessibility Service"`、`"Find 'Google Chrome'"`、`"Set switch ON"`、`"Open Settings"` 按钮及底部西语提示 `"Activar Servicio Google Chrome"`](../../../../assets/samples/android/3504d9f2a2fd_raw_frame.png)

#### 阶段 3：系统无障碍列表与服务详情页“完全保护设备”恐吓诱权

* **行为序列与强迫交互**：
  1. 用户点击 `Open Settings` 后，应用直接跳转至系统无障碍设置列表页（触发无障碍设置跳转 Hook），顶部通知栏仍持续悬停 `"Habilite el servicio / Google Chrome"`。
  2. 在系统 `DOWNLOADED APPS` 列表中，恶意无障碍服务 `com.travelabout8.p040l` 伪装为 `Google Chrome`（初始状态为 `Off`）。
  3. 用户点入 `Google Chrome` 无障碍服务详情页后，系统界面呈现 `Use Google Chrome` 开关与 `Google Chrome shortcut (Hold volume keys)` 快捷方式，下方服务说明区域显示西班牙语恐吓诱导文案，宣称开启该选项才能“完全保护您的移动设备”。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务详情页描述文案】**
> * `"Habilite esta opción para proteger totalmente su dispositivo móvil"`（中文直译：“启用此选项以完全保护您的移动设备”）

#### 阶段 4：拒权回退重弹死循环（`RELAUNCHED_LURE_DIALOG`）与短信/系统高危控权

* **行为序列与强迫交互**：
  1. 在真机 UTG 拒权测试中，当用户拒绝授权并按返回键退出系统设置后，应用先在 `p021c` 引导页重新施压；在拒权返回后的 `+2.0s` 与 `+10.5s` 探测窗口中，恶意应用持续强行重拉同一 `p021c` 诱导界面（探针结论：`RELAUNCHED_LURE_DIALOG`），且顶部西语通知横幅 `"Habilite el servicio / Google Chrome"` 始终未消失，封堵用户退出路径。
  2. 一旦受害者被迫启用无障碍服务 `com.travelabout8.p040l`，恶意载荷结合包内声明的设备管理器权限（`BIND_DEVICE_ADMIN`）、短信收发（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）、通话（`CALL_PHONE`）、修改系统设置（`WRITE_SETTINGS`）与忽略电池优化（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）实现持久化驻留、短信拦截与设备控制。
* **真实诱骗原话 / 界面文案**：

> **【拒权重弹回环界面文案】**
> * `"Habilite el servicio"` / `"Google Chrome"`（中文直译：“启用服务 / Google Chrome”）
> * `"Enable Accessibility Service"` / `"• Find 'Google Chrome'"` / `"• Set switch ON"` / `"Open Settings"`（中文直译：“启用无障碍服务 / 找到 'Google Chrome' / 将开关设为开启 / 打开设置”）

![阶段 3-4 实景（本机实拍）：真机 9 帧 UTG 完整轨迹，依次记录 `p021c` 引导页、点击 `Open Settings` 跳转系统无障碍列表（`Google Chrome Off`）、进入含西语 `"Habilite esta opción para proteger totalmente su dispositivo móvil"` 恐吓文案的服务详情页，以及拒权返回后 `+2.0s`、`+10.5s` 反复重拉引导页的死循环](../../../../assets/samples/android/3504d9f2a2fd_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **基础二进制与组件结构**：
  * APK 文件大小 `1,847,115` 字节，内含 `1` 个 DEX（`1,724,916` 字节），内嵌 `15` 份 HTML/JS 资产，无已知商用加壳签名特征，但核心载荷加密存放于原生加载链路中。
  * 原生解密入口：`libgiyW.so` 导出函数 `Java_com_travelabout8_ULKkhHuxzPtRfGp_pRGFNbuT`，负责解密 `raw/sloaaugs`（`459,352` 字节）中的加密业务代码。
* **无障碍与高敏权限配置**：
  * `AndroidManifest.xml` 共声明 `35` 项权限，关键高敏权限及组件命中：`AccessibilityService`（`com.travelabout8.p040l`）、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS`。
  * 无障碍配置文件路径：`res/xml/phpnse.xml`，静态能力位为 `canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，事件监听范围为全局通配（未限定 `packageNames`），无障碍描述文本硬编码西语诱导语 `"Habilite esta opción para proteger totalmente su dispositivo móvil"`。
* **UI 对抗与跨窗文本分离**：
  * 核心业务跳转与诱导逻辑放在解密后运行的 `p021c` WebView 中，同时将西语催权指示置于系统无障碍列表页顶部的系统通知横幅（`"Habilite el servicio"`），并在拒权返回后主动抢占前台重拉诱导页（`RELAUNCHED_LURE_DIALOG`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为单包本地实样独立逆向档案，原始档案未附外部网页报告 URL（归属事件参考：[Octo2借仿冒Chrome与NordVPN叠加Zombinder诱装plugin插件黑屏远控](../../03_%E8%AE%BE%E7%BD%AE%E9%A1%B5%E5%90%8C%E5%B1%8F%E8%B7%A8%E7%AA%97%E6%82%AC%E6%B5%AE%E6%9D%A1%E6%88%96%E9%80%9A%E7%9F%A5%E5%BC%95%E5%AF%BC/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20Octo2%E5%80%9F%E4%BB%BF%E5%86%92Chrome%E4%B8%8ENordVPN%E5%8F%A0%E5%8A%A0Zombinder%E8%AF%B1%E8%A3%85plugin%E6%8F%92%E4%BB%B6%E9%BB%91%E5%B1%8F%E8%BF%9C%E6%8E%A7.md)）
* **真实下载样本**：
  * 完整 SHA-256：`3504d9f2a2fdf021a382be4e2603acbdb5550ac2ddf26f62da1c2227b1f7f400`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_3504d9f2a2fdf021.apk`
  * 本地原落盘样本：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Octo__3504d9f2a2.apk`
