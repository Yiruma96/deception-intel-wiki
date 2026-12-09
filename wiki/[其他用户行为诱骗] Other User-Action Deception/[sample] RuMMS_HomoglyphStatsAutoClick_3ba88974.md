# [sample] RuMMS 银行短信木马「统计访问」话术与 1 秒轮询获权自点确认案（ru.shift.element / 3ba88974）

* **攻击类型**：Android 无障碍权限诱导与短信/联系人窃取木马（冷启动即 `finish()` 隐身 + `1` 秒后台轮询 + `10` 秒周期俄文故障重跳 + 统计访问话术伪装 + 获权自点确认回退）
* **活跃时间与地区**：2018 年 · 俄语区（来源池 `MalRadar_2014_2021`；具体发案数、感染量与涉案金额原档案未披露）
* **涉事软件与样本**：
  * **恶意家族 / 平台**：RuMMS / Android
  * **伪装桌面应用名**：`СМC - Сообщениe`（冒充系统短信应用 `СМС - Сообщение`）
  * **应用包名**：`ru.shift.element`
  * **入口 Activity / 无障碍服务显示名**：`OfferHang` / `Оcновнoй прoцeсс`（冒充「主进程」）
  * **外联 PHP 网关**：`hxxp://hellowopung[.]com/e8tmlzl7zeb7jynh5ii8/index[.]php`
  * **高危权限与能力**：`BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`
  * **SHA-256 哈希**：`3ba889748c9a431f241eb64784e78c08194e488724a9746d6a582a6275dfa4a6`
  * **本地样本归档路径**：[RuMMS_3ba889748c9a431f.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/RuMMS_3ba889748c9a431f.apk)（原测试样本库：[RuMMS__3ba889748c.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/RuMMS__3ba889748c.apk)）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装短信应用冷启动即 `finish()` 静默退场

* **行为序列与强迫交互**：
  1. 应用在桌面伪装为系统短信应用 `СМC - Сообщениe`（其中混排拉丁字符），全包体积约 `19,553` 字节。
  2. 用户点击启动后，入口 Activity `OfferHang` 在冷启动阶段立即调用 `finish()` 退出，使桌面不保留任何可见应用界面。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装应用名称（保留真实同形字混排）】**
> * `"СМC - Сообщениe"`（意为「SMS - 消息」）

#### 阶段 2：`1` 秒后台 `Runnable` 轮询与 `10` 秒周期俄文故障重跳

* **行为序列与强迫交互**：
  1. `Application` 在后台启动一个以 `1` 秒为周期的轮询 `Runnable`，持续监测无障碍服务开启状态。
  2. 若检测到无障碍服务尚未授权，约每隔 `10` 秒强制拉起一个仅显示俄文故障 Toast 的 Activity，并直接跳转至系统无障碍设置页面。
  3. 整个诱导流程不提供任何取消入口，一旦用户拒绝授权或退回，后台即无限期触发重跳循环。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（俄文故障 Toast 与统计访问概念偷换）】**
> * 弹出仅显示俄文故障的 Toast，以「系统统计访问权限」名义诱导开启权限；文案中含混排拉丁字母的 `"Сиcтемa"`（系统）与 `"стaтистикe"`（统计访问），全程刻意避提「无障碍」字样（原档案未提供该条 Toast 的完整整句）。

#### 阶段 3：同形字「主进程」伪装诱导开启与获权自点确认回退

* **行为序列与强迫交互**：
  1. 在系统无障碍服务列表中，服务名以「主进程」`Оcновнoй прoцeсс` 冒充系统组件，并在服务名及文案中混用拉丁 `c`、`o`、`a` 与西里尔字母绕过字符串比对与人工肉眼识别；同时 `accessibility_desc` 中不含「无障碍」字样而以「统计访问」替代。
  2. 一旦用户开启该无障碍服务，恶意服务立即自动点击系统确认键并执行回退操作隐藏界面。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务名称（保留真实同形字混排）】**
> * `"Оcновнoй прoцeсс"`（意为「主进程」；混排拉丁字母 `c`、`o` 等同形字）

#### 阶段 4：短信与联系人窃密及外联 PHP 网关

* **行为序列与强迫交互**：
  1. 借助已获权的无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）叠加 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS` 权限，木马在后台开展短信与联系人窃取。
  2. 样本唯一外联 PHP 网关为 `hxxp://hellowopung[.]com/e8tmlzl7zeb7jynh5ii8/index[.]php`。静态字节核验显示，该样本不存在任何假密码框或覆盖层页面，属无界面静默短信窃取木马。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与加壳状态**：APK 实测 `19,553` 字节，未加固，仅含单个明文 `classes.dex`（`21,748` 字节），无 HTML 或密码框覆盖层界面。
* **核心组件与行为逻辑**：
  * 入口 Activity：`OfferHang`（冷启动即 `finish()`）。
  * 后台保活与轮询：`Application` 启动 `1` 秒轮询 `Runnable`，约每 `10` 秒拉起故障 Toast Activity 跳转系统无障碍设置页。
  * 获权自动化：无障碍服务在获权后自动点击系统确认按钮并回退界面。
* **Manifest 权限与文本混淆特征**：
  * 声明 `BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`，`classes.dex` 命中 `AccessibilityService`。
  * `accessibility_desc` 避提「无障碍」，改以「统计访问」替代。
  * 在服务名 `Оcновнoй прoцeсс` 与提示词 `Сиcтемa`、`стaтистикe` 中混入拉丁 `c`/`o`/`a` 同形字。
* **唯一外联地址**：`hxxp://hellowopung[.]com/e8tmlzl7zeb7jynh5ii8/index[.]php`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为本地实测单包样本剖析档案，原档案未附外部网页链接）。
* **真实下载样本**：
  * 样本 SHA-256：`3ba889748c9a431f241eb64784e78c08194e488724a9746d6a582a6275dfa4a6`
  * 样本总库路径：[RuMMS_3ba889748c9a431f.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/RuMMS_3ba889748c9a431f.apk)
  * 实测样本与 UTG 目录：[RuMMS__3ba889748c.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/RuMMS__3ba889748c.apk) · [RuMMS__3ba889748c](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/RuMMS__3ba889748c)
