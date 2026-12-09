# [sample] RuMMS 银行短信木马同形字「Оcновной прoцесc」假主进程与「统计」曲解重跳案（org.day.cold / 1596644c）

* **攻击类型**：Android 无障碍权限诱导与短信窃取木马（冷启动假故障 Toast 静默跳转 + `10` 秒节流重跳死循环 + 拉丁-西里尔同形字混淆 + 权限概念委婉化曲解 + 图标自隐藏）
* **活跃时间与地区**：2018 年 · 俄语区（来源池 `MalRadar_2014_2021`；具体发案数、感染量与涉案金额原档案未披露）
* **涉事软件与样本**：
  * **恶意家族 / 平台**：RuMMS / Android
  * **伪装桌面应用名**：`СМC - Сooбщeниe`（冒充短信应用，意为「SMS - 消息」）
  * **应用包名**：`org.day.cold`
  * **系统无障碍服务显示名**：`Оcновной прoцесc`（冒充系统级「主进程」）
  * **外联 C2 地址**：`hxxp://hellowopung[.]com/e8tmlzl7zeb7jynh5ii8/index[.]php`
  * **高危权限与能力**：`BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`
  * **SHA-256 哈希**：`1596644cdc7494082d2afb371824f10afc880d00117a3451a4c3231ec230b56c`
  * **本地样本归档路径**：[RuMMS_1596644cdc749408.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/RuMMS_1596644cdc749408.apk)（原测试样本库：[RuMMS__1596644cdc.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/RuMMS__1596644cdc.apk)）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装短信应用冷启动与「统计」名义假故障 Toast 跳转

* **行为序列与强迫交互**：
  1. 样本桌面伪装为短信应用 `СМC - Сooбщeниe`（在文字中刻意混排拉丁字母 `c`/`o`/`e` 与西里尔字母），全包体积 `19,720` 字节。
  2. 冷启动后不呈现任何功能说明页或取消按钮，直接弹出伪造的系统故障 Toast 并静默跳转至系统无障碍设置页面 `android.settings.ACCESSIBILITY_SETTINGS`。
  3. 弹窗文案故意将高危的无障碍控屏权限委婉曲解为 `статистике`（统计），降低受害者警觉。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装应用名称（保留真实同形字混排）】**
> * `"СМC - Сooбщeниe"`（意为「SMS - 消息」；混入拉丁字母 `C`、`o`、`e`）
>
> **【原文转述话术（权限名义曲解与故障词混排）】**
> * 话术中出现混排拉丁字符的 `"Сиcтeма"`（系统）故障表述，并用俄语 `"статистике"`（统计）指代无障碍权限，弱化权限敏感度（原档案未提供该条 Toast 的完整整句）。

#### 阶段 2：约 `10` 秒节流轮询死循环反复重跳

* **行为序列与强迫交互**：
  1. 若用户未在设置页开启对应服务而返回或退出，木马通过约 `10` 秒节流的后台轮询机制不断重复弹出假故障 Toast 并再次强制拉起 `android.settings.ACCESSIBILITY_SETTINGS`。
  2. 全程无取消按钮或跳过路径，形成「不开启即持续重跳」的强迫死循环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增话术。

#### 阶段 3：系统无障碍列表同形字「主进程」伪装诱导开启

* **行为序列与强迫交互**：
  1. 在系统无障碍服务列表中，恶意服务名称伪装为系统级 `Оcновной прoцесc`（主进程），并在词中混排拉丁字母 `c`/`o` 与西里尔字母。
  2. 其无障碍配置 `ercouhzjsf.xml` 刻意不声明 `android:description`，使系统设置列表完全不显示任何用途说明文字。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务名称（保留真实同形字混排）】**
> * `"Оcновной прoцесc"`（意为「主进程」；`"прoцесc"` 等词中混入拉丁 `c`、`o`）

#### 阶段 4：隐藏桌面启动器图标与全量短信窃取

* **行为序列与强迫交互**：
  1. 首次运行后，样本调用 `setComponentEnabledSetting` 禁用自身启动器组件以隐藏桌面图标，增强隐蔽性。
  2. 借助无障碍服务能力（`BIND_ACCESSIBILITY_SERVICE`）与 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS` 权限实施全量短信读写与窃取，并外联同域独立下发路径 `hxxp://hellowopung[.]com/e8tmlzl7zeb7jynh5ii8/index[.]php`。静态字节核验确认该样本无任何 HTML 资产或 UI 密码框覆盖层。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与加壳状态**：APK 实测 `19,720` 字节，单个 `classes.dex`（`21,772` 字节），未加壳，无 HTML 页面或密码框覆盖层资产。
* **Manifest 权限与无障碍配置对抗**：
  * 声明 `BIND_ACCESSIBILITY_SERVICE` 及 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS` 短信全量读写权限。
  * 无障碍配置文件 `ercouhzjsf.xml` 刻意省略 `android:description`。
  * 首次运行后调用 `setComponentEnabledSetting` 禁用启动器入口实现隐身。
* **DEX 与同形字混淆特征**：
  * `classes.dex` 明文命中 `AccessibilityService`。
  * 应用名 `СМC - Сooбщeниe`、无障碍服务名 `Оcновной прoцесc` 及文案 `Сиcтeма`、`прoцесc` 均混入拉丁字符 `c`/`o` 对抗静态关键词检测与肉眼核查。
* **外联 C2 地址**：`hxxp://hellowopung[.]com/e8tmlzl7zeb7jynh5ii8/index[.]php`（与同域 `g4lihra9pa66wsotb3ne` 路径样本同源但属不同下发路径）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为本地实测单包样本剖析档案，原档案未附外部网页链接）。
* **真实下载样本**：
  * 样本 SHA-256：`1596644cdc7494082d2afb371824f10afc880d00117a3451a4c3231ec230b56c`
  * 样本总库路径：[RuMMS_1596644cdc749408.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/RuMMS_1596644cdc749408.apk)
  * 实测样本与 UTG 目录：[RuMMS__1596644cdc.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/RuMMS__1596644cdc.apk) · [RuMMS__1596644cdc](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/RuMMS__1596644cdc)
