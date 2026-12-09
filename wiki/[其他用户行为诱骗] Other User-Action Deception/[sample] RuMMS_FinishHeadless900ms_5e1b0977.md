# [sample] RuMMS 银行短信木马启动即 finish 无界面外壳与 900ms 轮询诱导案（com.difficult.alarm / 5e1b0977）

* **攻击类型**：Android 无障碍权限诱导与短信窃取木马（启动即 `finish()` 无界面外壳 + `900ms` 后台轮询 + 约 `10` 秒周期假系统故障强跳 + 拉丁-西里尔同形字混淆）
* **活跃时间与地区**：2018 年 · 俄语区（具体发案数、感染量与涉案金额原档案未披露）
* **涉事软件与样本**：
  * **恶意家族 / 平台**：RuMMS / Android
  * **伪装桌面应用名**：`СМС - Соoбщeние`（伪装为系统短信应用，意为「SMS - 消息」）
  * **应用包名**：`com.difficult.alarm`
  * **系统无障碍服务显示名**：`Ocнoвнoй прoцecc`（冒充系统核心组件「Основной процесс（主进程）」）
  * **外联 C2 地址**：`hxxp://hellowopung[.]com/g4lihra9pa66wsotb3ne/index[.]php`
  * **高危权限与能力**：`BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`SEND_SMS`、`RECEIVE_SMS`
  * **SHA-256 哈希**：`5e1b0977286ed7904ed068c6ce210e88d2e6330c295d1fce6a239490590b5ff4`
  * **本地样本归档路径**：[RuMMS_5e1b0977286ed790.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/RuMMS_5e1b0977286ed790.apk)（原测试样本库：[RuMMS__5e1b097728.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/RuMMS__5e1b097728.apk)）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装短信应用启动即 `finish()` 营造无界面假象

* **行为序列与强迫交互**：
  1. 应用在桌面伪装为系统短信应用 `СМС - Соoбщeние`，全包体积仅 `19,591` 字节。
  2. 用户点击图标启动后，入口 Activity 立即调用 `finish()` 退出，且全程不提供任何业务说明或权限引导页，营造「无界面应用」假象，使受害者难以追溯弹窗来源。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装应用名称（保留真实同形字混排）】**
> * `"СМС - Соoбщeние"`（意为「SMS - 消息」；`Соoбщeние` 中混用拉丁字符 `o`、`e`）

#### 阶段 2：`Application` `900ms` 自循环轮询与 `10` 秒假系统故障强跳

* **行为序列与强迫交互**：
  1. 尽管入口 Activity 瞬间退出，但后台 `Application` 维持 `900ms` 周期的自循环轮询机制，持续检查自身无障碍权限状态。
  2. 一旦检测到无障碍服务未开启，约每隔 `10` 秒弹出一次伪造「系统故障」Toast 提示，并强制跳转至系统无障碍设置页面，在用户拒绝后持续形成拒权重跳死循环。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（伪造系统故障 Toast）】**
> * 弹出伪造的「系统故障」Toast 提示，诱导用户前往系统无障碍设置开启对应服务（原档案未提供该条 Toast 的逐字俄语原文）。

#### 阶段 3：系统无障碍列表同形字「主进程」伪装诱导开启

* **行为序列与强迫交互**：
  1. 在系统无障碍服务列表中，恶意服务名称伪装为系统核心组件名义 `Ocнoвнoй прoцecc`（主进程），并在标题 `Ocнoвнoй` 及应用名 `Соoбщeние` 中刻意混排拉丁 `O`/`o`/`c` 与西里尔 `о`/`с`。
  2. 无障碍服务 `meta-data` 刻意不声明 `android:description`，致使系统设置页中该服务不显示任何用途说明文字，诱导用户误以为是系统内置进程而开启。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务名称（保留真实同形字混排）】**
> * `"Ocнoвнoй прoцecc"`（意为「主进程」；其中混排拉丁字母 `O`、`o`、`c` 与西里尔字母 `о`、`с`）

#### 阶段 4：短信全链路权限窃密与外联 C2

* **行为序列与强迫交互**：
  1. 样本具备 `BIND_ACCESSIBILITY_SERVICE` 与 `READ_SMS`、`SEND_SMS`、`RECEIVE_SMS` 短信全链路权限。
  2. 通过外联地址 `hxxp://hellowopung[.]com/g4lihra9pa66wsotb3ne/index[.]php` 与家族基础设施通信，实施后台短信窃取。静态字节核验表明，该样本无任何 HTML 页面或 UI 密码框覆盖层资产，属无界面短信窃密木马。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与加壳状态**：APK 实测 `19,591` 字节，单个 `classes.dex`（`21,884` 字节），未加壳，无任何 UI 密码框或银行覆盖层 HTML 资产。
* **Manifest 权限与配置对抗**：
  * 声明 `BIND_ACCESSIBILITY_SERVICE` 及 `READ_SMS`、`SEND_SMS`、`RECEIVE_SMS` 权限。
  * 无障碍服务 `meta-data` 不设 `android:description`，隐藏功能描述。
* **外壳与混淆特征**：
  * 入口 Activity 启动立即执行 `finish()`，脱离主界面依赖。
  * 内部类名随机化（如 `Chimpanzee` 等），`classes.dex` 命中 `AccessibilityService`。
  * 在应用名 `Соoбщeние` 与服务名 `Ocнoвнoй прoцecc` 中混排拉丁 `o`/`O`/`c` 与西里尔 `о`/`с`，规避字符串比对与肉眼识别。
* **外联 C2 地址**：`hxxp://hellowopung[.]com/g4lihra9pa66wsotb3ne/index[.]php`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为本地实测单包样本剖析档案，原档案未附外部网页链接）。
* **真实下载样本**：
  * 样本 SHA-256：`5e1b0977286ed7904ed068c6ce210e88d2e6330c295d1fce6a239490590b5ff4`
  * 样本总库路径：[RuMMS_5e1b0977286ed790.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/RuMMS_5e1b0977286ed790.apk)
  * 实测样本与 UTG 目录：[RuMMS__5e1b097728.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/RuMMS__5e1b097728.apk) · [RuMMS__5e1b097728](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/RuMMS__5e1b097728)
