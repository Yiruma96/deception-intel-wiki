# [sample] Android_SharkBot_Norton360_DualBrand_PlayProtect_A11y_8f45831b（SharkBot 仿冒 Norton 360 双品牌欺骗木马：桌面诺顿与无障碍弹窗切标 Google Play Protect）

* **攻击类型**：高危权限诱导 · 假冒商业杀毒软件 `Norton 360` + 授权弹窗动态切标 `Google Play Protect` 双品牌叠加欺骗 + 高仿系统设置图文导权 + 自动化转账（ATS）
* **活跃时间与地区**：首次捕获日期 `2021-11-16` · 在野银行木马投放样本（`live_malwarebazaar` 归档实样，早于 `4f182281` 样本两日捕获）
* **涉事软件与样本**：
  * **恶意家族**：`SharkBot`
  * **伪装桌面名称 / 包名**：`Norton 360: Online Security` / `com.pjszefgcemwsqpcf.sugwoyqipjtlvqx1gceh2ozt`（随机双段超长包名，区别于诺顿官方包名 `com.symantec.mobilesecurity`；`targetSdk=30`，APK 体积 `4,419,860` 字节）
  * **无障碍引导切标品牌**：`Google Play Protect`（ARSC 字段 `a11_title_text`、`a11_description`、`a11_button_text` 切标为 `Google Play Protect` / `Open Google Play`）
  * **签名证书**：泄露的 AOSP 测试证书签名
  * **C2 通信域名**：`hxxp://y2znlm93bmvysuq0m3b[.]xyz/`（Base64 构造伪随机域名特征）
  * **声明高危权限（核心启用 15 项，Manifest 含 20 项声明）**：`BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES` 等
  * **SHA-256**：`8f45831b1df8fe44111e35b05271f6ec1796b03c104a67cd6481bf93f2affe86`
  * **本地样本总库路径**：
    * 原始压缩包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_8f45831b1df8_8f45831b1df8fe44111e35b05271f6ec1796b03c104a67cd6481bf93f2affe86.zip`
    * 拆包实体 APK：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_8f45831b1df8fe44.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒商业杀毒软件 `Norton 360` 诱导安装

* **行为序列与强迫交互**：
  1. 攻击者将木马桌面应用名（`app_name`）与图标伪装为知名商业安全软件 `Norton 360: Online Security`，以“免费安全防护”名义诱骗用户下载安装。
  2. 样本实际包名为随机生成的双段字符串 `com.pjszefgcemwsqpcf.sugwoyqipjtlvqx1gceh2ozt`（与诺顿官方包名 `com.symantec.mobilesecurity` 完全无关），并使用泄露的 AOSP 测试密钥签名，核心仅声明 15 项精简权限足迹（Manifest 含 20 项权限声明）以降低安装戒心。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装品牌名称】**
> * `"Norton 360: Online Security"`（诺顿 360：在线安全）

#### 阶段 2：弹窗切标 `Google Play Protect` 实施双品牌叠加欺骗

* **行为序列与强迫交互**：
  1. 受害者启动这款挂着 `Norton 360` 外壳的应用后，木马通过表里品牌解耦设计发起社工欺骗：端内弹出的无障碍授权引导框并不延续诺顿品牌，而是将其标题、描述与按钮文案全部切换为系统官方安全引擎 `Google Play Protect` 及 `Open Google Play`。
  2. 借助“知名第三方杀毒品牌 + 谷歌官方防护引擎”的双重权威背书叠加，击穿受害者心理防线，诱导其点击 `Open Google Play` 按钮。
* **真实诱骗原话 / 界面文案**：

> **【ARSC 无障碍诱导弹窗切标字段】**
> * `a11_title_text`：`"Google Play Protect"`
> * `a11_description`：`"Google Play Protect"`
> * `a11_button_text`：`"Open Google Play"`（打开 Google Play）

#### 阶段 3：高仿系统设置画面与服务详情页指引开启无障碍

* **行为序列与强迫交互**：
  1. 受害者点击 `Open Google Play` 后，实际并非打开应用商店，而是被直接跳转至系统无障碍设置界面。
  2. 样本内嵌的 HTML/JS 图文引导页刻意高仿 Android 浅色系统设置列表样式（甚至在“Accessibility”与“DOWNLOADED SERVICES”处出现 `Accessebility` 和 `DOWLOADED SERVICES` 拼写破绽），列示 `Volume key shortcut Off`，并在 `DOWLOADED SERVICES` 栏中标出 `Norton 360: Online Security Off` 配合点击手势图标，底部叠加带 `Use service` 开关的诺顿工具条引导图示。
  3. 对应服务详情引导页顶部显示 `Norton 360: Online Security` 与带手势指示的 `Use service` 开关栏，而下方正文描述区域刻意保持大片空白（仅左上角留有一个 `(i)` 提示图标），避免暴露服务真实用途，诱导用户直接打开无障碍开关。
* **真实诱骗原话 / 界面文案**：

> **【高仿系统设置教学图与服务详情引导文案】**
> * `"Accessebility"` / `"Volume key shortcut Off"` / `"DOWLOADED SERVICES"`（高仿系统设置分类标题，含拼写错误）
> * `"Norton 360: Online Security"` / `"Off"`（已下载服务列表伪装条目）
> * `"Use service"`（服务详情页开启开关指引）

![阶段 3 实景（本样本实采）：高仿浅色系统 Accessibility 设置列表页及底部 Norton 360 Use service 开启指引画面](../../../../assets/samples/android/8f45831b1df8_apk_webview_overlay.png)

![阶段 3 实景（本样本实采）：Norton 360: Online Security 无障碍服务详情指引页（顶部 Use service 手势指示与空白正文区）](../../../../assets/samples/android/8f45831b1df8_emu_step1.png)

#### 阶段 4：银行覆盖层窃密、2FA 拦截与 ATS 自动转账收割

* **行为序列与强迫交互**：
  1. 一旦受害者开启无障碍服务，木马立即激活全部 9 项 DEX 高危原语：利用 `TYPE_ACCESSIBILITY_OVERLAY` 在受害者手机银行应用之上覆盖虚假输入界面窃取凭据，并通过无障碍手势派发、控件查找、窗口内容读取及全局动作能力执行自动填单转账（ATS）。
  2. 同时依托锁屏检测（`keyguard_pin_check`）、`webview_js_interface`、`dynamic_dex_loader` 与短信权限拦截银行 2FA 验证码，并向伪随机 C2 域名 `hxxp://y2znlm93bmvysuq0m3b[.]xyz/` 回传数据与拉取指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（获权后由无障碍覆盖层与自动化脚本在后台静默执行窃密与转账）。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 与内嵌资产**：样本含 1 个未加壳 `classes.dex`（`7,199,696` 字节），无商用加壳特征；Manifest 声明 20 项权限（核心启用 15 项），内嵌 HTML/JS 资产 2 份。
* **ARSC 表里双品牌解耦实证**：
  * 应用名称 `app_name` = `"Norton 360: Online Security"`。
  * 无障碍引导字段故意切换为系统防护品牌：`a11_title_text` = `"Google Play Protect"`、`a11_description` = `"Google Play Protect"`、`a11_button_text` = `"Open Google Play"`。
* **DEX 命中的 9 项全栈 ATS 原语**：
  * `a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`type_accessibility_overlay`、`keyguard_pin_check`、`webview_js_interface`、`dynamic_dex_loader`。
* **基础设施与签名异常**：使用随机双段长包名 `com.pjszefgcemwsqpcf.sugwoyqipjtlvqx1gceh2ozt` 与泄露 AOSP 测试证书（偏离诺顿官方 `com.symantec.mobilesecurity` 及官方签名），C2 指向 Base64 构造特征域名 `hxxp://y2znlm93bmvysuq0m3b[.]xyz/`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增外部网页报告（本篇为本地样本深度静态/动态实证档案）
* **真实下载样本**：
  * 家族归档样本 `SharkBot`（`live_malwarebazaar` 在野实样）｜SHA-256：`8f45831b1df8fe44111e35b05271f6ec1796b03c104a67cd6481bf93f2affe86`
  * 本地样本总库原始压缩包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_8f45831b1df8_8f45831b1df8fe44111e35b05271f6ec1796b03c104a67cd6481bf93f2affe86.zip`
  * 本地样本总库拆包 APK：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_8f45831b1df8fe44.apk`
