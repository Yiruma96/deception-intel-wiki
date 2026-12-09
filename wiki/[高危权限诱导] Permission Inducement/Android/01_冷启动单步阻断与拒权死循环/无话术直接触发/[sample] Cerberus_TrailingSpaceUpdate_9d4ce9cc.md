# [sample] Cerberus 2020（tail.curious.matrix / 9d4ce9cc）尾随空格双语错配伪装系统更新、字典词混淆资源与拒权循环重拉无障碍案

* **攻击类型**：高危权限诱导 · Android 银行木马伪装系统更新、动态加密加载、字典词资源键混淆与拒权循环重拉无障碍设置
* **活跃时间与地区**：2020 年（源自 `MalRadar_2014_2021` 样本池） · 面向英语与意大利语受众（英文桌面名 + 意大利语无障碍服务名双语错配伪装） · 真机 UTG 实测复现 6 帧，拒权后确认持续重拉无障碍设置
* **涉事软件与样本**：伪装桌面显示名 `"Android System Update "`（末尾含尾随空格）｜包名 `tail.curious.matrix`｜恶意家族 `Cerberus`｜伪装无障碍服务名 `"Aggiornamento del sistema"`｜混淆组件包名 `venue.join.prepare.*`｜混淆资源键名 `label_meat`、`label_dress`、`label_guide`、`label_success`｜高危权限（共 21 项 Manifest 权限，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）｜SHA-256 `9d4ce9cce72ec64761014aecbf1076041a8d790771fa8f8899bd3e2b2758281d`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_9d4ce9cce72ec647.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：尾随空格身份伪装与加密二阶段动态加载

* **行为序列与强迫交互**：
  1. 样本以 `"Android System Update "`（末尾故意带有隐藏尾随空格）作为桌面显示名安装到设备中，利用尾随空白字符在桌面或应用列表中产生显示错位并规避精确名称匹配。
  2. 应用经 `dexlib 2.x` 重打包，将组件类名全部替换为随机英文词组合 `venue.join.prepare.*`，同时将实际权限引导页面与核心文案隐藏在运行期动态加载的加密载荷中，静态无法直接还原其内嵌弹窗界面。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用入口身份伪装文案】**
> * `"Android System Update "`（Android 系统更新，末尾带有隐藏尾随空格）

#### 阶段 2：冷启动强拉系统无障碍设置与双语错配伪装

* **行为序列与强迫交互**：
  1. 真机 UTG 实测显示，应用冷启动后直接拉起系统“Accessibility（无障碍）”设置列表页，无任何可选跳过或降级退出的界面入口。
  2. 系统无障碍列表 `DOWNLOADED APPS` 下出现绿色 Android 图标与意大利语服务名 `"Aggiornamento del sistema"`（系统更新，状态 `Off`），与英文桌面名形成双语错配，诱导用户将其视为系统内置更新组件。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表伪装名称】**
> * `"Aggiornamento del sistema"`（意大利语：系统更新）

![阶段 2 实景（本机实拍）：系统深色 Accessibility 设置列表页，DOWNLOADED APPS 下显示绿色 Android 图标及意大利语服务名 Aggiornamento del sistema (Off)](../../../../assets/samples/android/9d4ce9cce72e_raw_frame.png)

#### 阶段 3：空白服务描述诱导与系统全控权限确认

* **行为序列与强迫交互**：
  1. 用户点击列表中的 `"Aggiornamento del sistema"` 进入服务详情页，可见 `"Use Aggiornamento del sistema"` 开关与 `"Aggiornamento del sistema shortcut"`（`Hold volume keys`）。
  2. 由于样本未设置 `android:description`，详情页说明栏直接显示 `"No description provided."`（未提供说明），掩盖真实权限用途。
  3. 开启开关后，系统弹出高危全控权限警告框，提示允许 `"Aggiornamento del sistema"` 完全控制设备（读取屏幕全部内容、在应用上层显示及追踪交互并代为操作），提供 `Allow` 与 `Deny` 两个选项。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍详情页与高危授权确认弹窗】**
> * 服务开关与说明：`"Use Aggiornamento del sistema"`（使用系统更新） / `"No description provided."`（未提供说明）
> * 系统全控确认框：`"Allow Aggiornamento del sistema to have full control of your device?"`（是否允许 Aggiornamento del sistema 完全控制您的设备？）

#### 阶段 4：拒权后循环重拉无障碍设置（强制追权回路）

* **行为序列与强迫交互**：
  1. 真机测试中在全控警告弹窗点击 `Deny` 拒绝授权后，页面回到无障碍列表页，`"Aggiornamento del sistema"` 保持 `Off`。
  2. 但在拒权返回 +2.0 秒的观察周期内，样本再次主动拉起系统无障碍设置页（`RELAUNCHED_A11Y_SETTINGS`），形成反复诱权/重试的强制循环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增文字弹窗话术（以拒权后自动重拉系统无障碍设置页的强迫交互表现为主）。

![阶段 4 实景（本机实拍）：MR_072__9d4ce9cce7 真机 6 帧 UTG 流转图，完整记录系统无障碍列表页、+0.8s/+2.0s 探测、详情页（No description provided.）、全控警告弹窗点击 Deny 后于 +2.0s 重新拉起无障碍设置页的完整流转](../../../../assets/samples/android/9d4ce9cce72e_utg_storyboard.png)

#### 阶段 5：获权后全屏窗口读取、设备管理反卸载与短信窃取

* **行为序列与强迫交互**：
  1. 一旦用户最终开启 `"Aggiornamento del sistema"` 无障碍服务，该服务即刻获得读取全屏窗口内容的权限，可用于监听银行应用切换并触发跨应用覆盖层盗密及自动点击确认。
  2. 借助 `AndroidManifest.xml` 中声明的 `BIND_DEVICE_ADMIN` 及 `READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 高危权限，样本具备防卸载锁定以及拦截和转发短信验证码的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与包体结构**：APK 文件大小 `1,028,507` 字节，含 1 个未加壳 DEX（`4,583,892` 字节），无商用加壳特征；结合 `dexlib 2.x` 重打包工具及加密二阶段动态加载机制，将核心引导界面与业务代码剥离至运行期加载。
* **字典词资源键与命名混淆**：
  * 组件类名统一混淆为无关英文词组合 `venue.join.prepare.*`。
  * 资源键名全部替换为毫无语义关联的日常英文词汇（如 `label_meat`、`label_dress`、`label_guide`、`label_success`），彻底破坏基于资源 ID 命名关键词的静态启发式排查。
  * 桌面名采用末尾带空格的 `"Android System Update "`（英文）与无障碍服务名 `"Aggiornamento del sistema"`（意大利语）双语错配，且 `android:description` 留空。
* **Manifest 权限命中**：`AndroidManifest.xml` 共声明 21 项权限，明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部网页报告（本案为本地在野 APK 静态逆向与真机 UTG 实测档案）。
* **真实下载样本**：
  * 完整 SHA-256：`9d4ce9cce72ec64761014aecbf1076041a8d790771fa8f8899bd3e2b2758281d`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_9d4ce9cce72ec647.apk`
  * 本地磁盘原样路径：[Cerberus__9d4ce9cce7.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Cerberus__9d4ce9cce7.apk)
  * 真机 UTG 实测目录：[Cerberus__9d4ce9cce7](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Cerberus__9d4ce9cce7)
