# [sample] FluBot (com.sina.weibo / a778818c) 盗用新浪微博包名伪装语音信箱与二阶段内存脱壳拒权循环剖析

* **攻击类型**：高危权限诱导 · 伪装语音信箱（Voicemail）安装前提捆绑、包名与品牌错配、AOSP 测试密钥签名、二阶段加密载荷内存加载及拒权循环弹窗
* **活跃时间与地区**：2023 年 6 月 12 日首次捕获（MalwareBazaar 实测样本 `MB_021`，断网真机 `emulator-5556` UTG 实测复现） · 面向英文语音信箱用户（桌面名与英文弹窗面向欧美/英语系受众，同时盗用中国应用包名） · 样本文件大小 `3,412,925` 字节（`base.apk`）；完整流转采样 `8` 帧（0 截断），拒权后 `+2.0s / +5.5s / +10.5s` 均重弹 `Action Required` 弹窗（`RELAUNCHED_LURE_DIALOG`）
* **涉事软件与样本**：伪装桌面应用名 `Voicemail` ｜ 恶意家族 `FluBot` ｜ 盗用包名 `com.sina.weibo`（`1.5`，`versionCode=1`，`minSdk=24` / `targetSdk=28`） ｜ 签名证书：AOSP 公开测试密钥（`Email: android@android.com, CN=Android, O=Android, L=Mountain View, ST=California, C=US`，`SHA-256: A4:0D:A8:0A:59:D1:70:CA...`，有效期 `2008-02-29` 至 `2035-07-17`） ｜ 壳层加载入口 `com.pokemon.rider.a#attachBaseContext` 与解密类 `com.pokemon.rider.v`（内存解密 `assets/Monoco/Zw6IGlco.ppt`） ｜ 动态释放组件：入口 Activity `com.sina.weibo.p9c215b6d`、无障碍服务 `com.sina.weibo.p1d2dbd8f`（`res/xml/accessibility_service_config.xml`，`@7F0F001B`）、通知监听 `com.sina.weibo.pe3c0df12` ｜ 16+ 敏感权限：`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`KILL_BACKGROUND_PROCESSES`、`WRITE_SETTINGS` 等 ｜ SHA-256 `a778818cc08d213d1f66db5fa8b34aabc862569ecb99fd1aea37ff6ccab48400` ｜ 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FluBot_a778818cc08d213d.apk`（加密归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/FluBot_a778818cc08d_a778818cc08d213d1f66db5fa8b34aabc862569ecb99fd1aea37ff6ccab48400.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动内存脱壳与「伪安装前提」单按钮胁迫弹窗

* **行为序列与强迫交互**：
  1. 样本在桌面伪装为系统级语音信箱应用 `Voicemail`，用户点击启动后，壳层 `com.pokemon.rider.a#attachBaseContext` 调用 `com.pokemon.rider.v` 异或解密伪装成 PPT 文档的 `878,993` 字节高熵密文 `assets/Monoco/Zw6IGlco.ppt`，经 `InMemoryDexClassLoader` / `DexClassLoader` 在内存动态加载真实业务逻辑并启动 `com.sina.weibo.p9c215b6d`。
  2. 冷启动无任何语音信箱功能演示，直接阻断弹出不可取消的原生对话框（`3` 个节点，`310` 字符文本密度），同时在顶部状态栏挂起空白/催权通知。
  3. 弹窗将开启无障碍服务谎称为「完成安装的必需条件（`To install you must turn on...`）」，并手把手给出不同 Android 机型设置的二级菜单寻路路径（`Downloaded / Installed services`），底部仅设单一正向按钮 `OK`（`id=button1`），不提供取消或跳过选项。
* **真实诱骗原话 / 界面文案**：

> **【运行期解密主诱导弹窗（`com.sina.weibo.p9c215b6d`）】**
> * `"Action Required"`（需要操作）
> * `"To install you must turn on the accessibility service for \"Voicemail\". Click \"OK\" to go to the settings and then scroll until you find \"Voicemail\" and click to turn on the accessibility service. If you do not find it click on \"Downloaded / Installed services\" and then click on \"Voicemail\"."`（要完成安装，您必须为 "Voicemail" 开启无障碍服务。点击 "OK" 前往设置，然后向下滚动直至找到 "Voicemail" 并点击开启无障碍服务。若未找到，请点击 "Downloaded / Installed services"，再点击 "Voicemail"。）
> * 按钮：`"OK"`（确定）

![阶段 1 实景（本机实拍）：冷启动内存脱壳后直接弹出的单按钮 Action Required 弹窗，谎称开启 Voicemail 无障碍服务是安装必需步骤并附带二级菜单寻路教学](../../../../assets/samples/android/a778818cc08d_raw_frame.png)

#### 阶段 2：直跳系统无障碍列表与极简占位描述隐瞒

* **行为序列与强迫交互**：
  1. 用户点击 `OK` 后直接跳转至系统无障碍列表页（`com.android.settings/Settings$AccessibilitySettingsActivity`），`DOWNLOADED APPS` 栏目下显示带有橙色信封图标的 `Voicemail (Off)`。
  2. 跳转后 `+0.8s` 与 `+2.0s` 探针观测确认无异源悬浮遮罩窗覆盖（`overlays=0`），但状态栏仍保持来自 `com.sina.weibo` 包名的空白通知图标驻留。
  3. 用户点入 `Voicemail` 服务详情页后，系统显示 `Use Voicemail` 与 `Voicemail shortcut` 开关，而无障碍服务描述区仅显示以斜杠和空格修饰的 `"/ Voicemail /"` 占位文本，刻意不披露任何读屏、截屏或短信窃取用途。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务描述（`res/xml/accessibility_service_config.xml` / `@7F0F001B`）】**
> * `"/ Voicemail /"`（/ 语音信箱 /）

#### 阶段 3：系统高危控制警告拒权后的循环重弹与通知横幅压迫

* **行为序列与强迫交互**：
  1. 用户点击开启开关触发系统安全警告弹窗（`Allow Voicemail to have full control of your device?`，列举 `View and control screen` 与 `View and perform actions`），在真机模拟点击 `Deny` 并按 Back 键尝试退出后，应用未允许正常退出。
  2. 拒权返回后 `+2.0s`、`+5.5s`、`+10.5s` 三次时序探针均捕获应用立即重新拉回同一个 `Action Required` 单按钮强制弹窗（`RELAUNCHED_LURE_DIALOG`）。
  3. 与此同时，状态栏同步刷新出 `Action Required` 通知横幅，持续向用户施加未完成必要操作的紧迫压力，直至用户折返授权或强制终止进程。
* **真实诱骗原话 / 界面文案**：

> **【拒权后状态栏通知横幅（真机遥测）】**
> * `"Action Required"`（需要操作）
>
> **【拒权循环重弹弹窗（`+2.0s / +5.5s / +10.5s`）】**
> * `"Action Required"`（需要操作）
> * `"To install you must turn on the accessibility service for \"Voicemail\"..."`（要完成安装，您必须为 "Voicemail" 开启无障碍服务……）

![阶段 3 实景（本机实拍）：完整 8 帧真机交互流转图，呈现 Action Required 弹窗、系统无障碍列表中 Voicemail 条目、/ Voicemail / 占位描述、系统完全控制警告及拒权后 +2.0s/+10.5s 死循环重弹](../../../../assets/samples/android/a778818cc08d_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **身份三方错配**：`AndroidManifest.xml` 盗用国内社交应用新浪微博包名 `com.sina.weibo`，但 `classes.dex` 中 `com.sina.*` 下不存在任何类；应用向用户伪装为英文 `Voicemail` 服务，签名证书却采用公开泄漏的 AOSP 测试密钥（`android@android.com`）。
* **良性资产填充噪声（Decoy Asset Stuffing）**：包内混入 `34` 个来自阿里 Weex 与微博商业框架的诱饵文件（如 `assets/weex_config_interactive.json`、`assets/render_h5_bridge.js`、`assets/shop_snapshot_template.html`、`assets/triver.mock.appinfo.json` 等，另含内嵌 HTML/JS 资产 `6` 份），用于干扰基于文件结构或资源词袋的静态分类。
* **伪扩展名内存脱壳与幽灵组件**：Manifest 声明的启动入口 `com.sina.weibo.p9c215b6d`、无障碍服务 `com.sina.weibo.p1d2dbd8f` 与通知监听服务 `com.sina.weibo.pe3c0df12` 在明文 `classes.dex` 中均不存在；运行期由 `com.pokemon.rider.a#attachBaseContext` 调用 `com.pokemon.rider.v` 异或解密 `assets/Monoco/Zw6IGlco.ppt`（`878,993` 字节），通过 `InMemoryDexClassLoader` / `DexClassLoader` 动态替换 `ApplicationInfo.className` 与 `Instrumentation`。
* **高危无障碍配置与权限**：`res/xml/accessibility_service_config.xml` 配置 `accessibilityEventTypes="0xFFFFFFFF"`（全局事件通配）、`canRetrieveWindowContent="true"`、`accessibilityFlags="0x00000053"`（含跨窗口内容检索），共现 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`KILL_BACKGROUND_PROCESSES` 等权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地离线收集并真机逆向核验的单包实样，无独立外部网页报告；关联父事件档案见同目录 `[事件] FluBot 全球假快递与语音信箱短信蠕虫木马及11国联合捣毁案.md`。
* **真实下载样本**：
  * SHA-256：`a778818cc08d213d1f66db5fa8b34aabc862569ecb99fd1aea37ff6ccab48400`（MalwareBazaar 首次捕获 `2023-06-12`）
  * 本地样本总库路径（APK）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FluBot_a778818cc08d213d.apk`
  * 本地样本总库路径（原始加密归档）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/FluBot_a778818cc08d_a778818cc08d213d1f66db5fa8b34aabc862569ecb99fd1aea37ff6ccab48400.zip`（解压密码：`infected`）
  * 原始实测归档路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a778818cc08d213d\a778818cc08d213d1f66db5fa8b34aabc862569ecb99fd1aea37ff6ccab48400.apk`（真机 UTG 审计目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\FluBot__a778818cc0`）
