# [sample] RuMMS 极简「Фoтo」同形字伪装与 908ms 轮询直跳无障碍诱导案（com.tower.revolution / 22b04368）

* **攻击类型**：Android 无障碍权限诱导与短信/通话窃密木马（19.5KB 零界面外壳 + `908ms` 线程轮询 + `10` 秒周期俄语假故障直跳 + 跨词拉丁-西里尔同形字混淆）
* **活跃时间与地区**：2018 年 · 俄语区（真机 UTG 复现记录 `4` 节点 / `5` 边；具体在野感染量与涉案金额原档案未披露）
* **涉事软件与样本**：
  * **恶意家族 / 平台**：RuMMS / Android
  * **伪装桌面应用名**：`Фoтo`（伪装为照片应用，中间嵌入拉丁字符 `o`）
  * **应用包名**：`com.tower.revolution`
  * **无障碍服务类与显示名**：`com.tower.revolution.Bring` / `Систeмный прoцеcc`（意为「系统进程」）
  * **外联 C2 地址**：`hxxp://hellowopung[.]com/g4lihra9pa66wsotb3ne/index[.]php`
  * **高危权限与能力**：`BIND_ACCESSIBILITY_SERVICE`（`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，全局通配监听）、`CALL_PHONE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`
  * **SHA-256 哈希**：`22b04368651be005812dc771893c87546b2e39b7c896e9f394061aed3dd2cd87`
  * **本地样本归档路径**：[RuMMS_22b04368651be005.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/RuMMS_22b04368651be005.apk)（原测试样本库：[RuMMS__22b0436865.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/RuMMS__22b0436865.apk)）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：19.5KB 照片应用伪装与 `908ms` 后台常驻轮询

* **行为序列与强迫交互**：
  1. 样本全包仅 `19,543` 字节，在桌面伪装为常见照片应用 `Фoтo`（在西里尔字母 `Ф`、`т` 之间嵌入拉丁字母 `o`）。
  2. 启动后无任何可见正常业务主界面，`WagonFrog.onCreate` 直接拉起后台线程（`$1.run`），以 `908ms` 为间隔持续轮询检查无障碍服务 `com.tower.revolution.Bring` 是否已启用。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装应用名称（保留真实同形字混排）】**
> * `"Фoтo"`（意为「照片」；中间嵌入拉丁字母 `o`）

#### 阶段 2：`10` 秒周期零界面直跳与同形字俄语假故障 Toast / 常驻通知施压

* **行为序列与强迫交互**：
  1. 当后台轮询检测到无障碍服务未开启时，约每隔 `10` 秒零界面拉起跳板 `InvestigationIdeal`（`InvestigationIdeal.onCreate`）。
  2. `InvestigationIdeal` 不渲染功能界面，仅弹出一条全句穿插拉丁同形字的俄语恐吓 Toast（声称系统运行不正常、必须为「系统进程」开启统计访问权限），随即直接跳转至系统无障碍设置页 `ACTION_ACCESSIBILITY_SETTINGS`。
  3. 同时在通知栏常驻同文案通知横幅持续施压，迫使用户前往设置开启服务。
* **真实诱骗原话 / 界面文案**：

> **【恐吓 Toast 与常驻通知文案（保留真实同形字混排）】**
> * `"Cиcтемa нe коррeктнo рaботaет, вaм неoбходимo включить дoступ к cтaтиcтике для 'Систeмный прoцеcc'"`（中文直译：「系统运行不正常，您需要为『系统进程』开启统计访问权限」；全句跨词穿插拉丁字母对抗正则匹配）

#### 阶段 3：系统无障碍列表「系统进程」同形字伪装与拒权后循环施压

* **行为序列与强迫交互**：
  1. 在系统无障碍列表中，服务 `com.tower.revolution.Bring` 伪装为 `Систeмный прoцеcc`（含拉丁 `e`/`o`/`c`，意为「系统进程」），且刻意省略用途描述。
  2. 真机 UTG 实测共记录 `4` 个界面节点与 `5` 条跳转边；即使用户在无障碍设置页拒绝授权并停留或回退，后台 `908ms` 轮询与约 `10` 秒跳转机制仍会继续保留施压通道。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务名称（保留真实同形字混排）】**
> * `"Систeмный прoцеcc"`（意为「系统进程」；含拉丁字母 `e`、`o`、`c`）

#### 阶段 4：全窗口内容读取与短信/通话/通讯录窃取

* **行为序列与强迫交互**：
  1. 无障碍服务 `Bring.onAccessibilityEvent` 配置为 `canRetrieveWindowContent=True` 且未限定 `packageNames`（全局通配监听窗口内容）。
  2. 结合 `CALL_PHONE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 高危权限，并外联 `hxxp://hellowopung[.]com/g4lihra9pa66wsotb3ne/index[.]php` 进行短信及通联数据窃密。静态字节核验确认该样本无任何 HTML 资源或密码框覆盖层，属于无 UI 密码框的后台短信窃密投递器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与加壳状态**：APK 实测 `19,543` 字节，单个 `classes.dex`（`21,884` 字节），未加壳，无 HTML 资产或登录覆盖层。
* **代码逻辑锚点**：
  * 轮询启动与检测：`com.tower.revolution.WagonFrog.onCreate` / `$1.run`、`e.f` / `e.b` / `e.c`（`908ms` 轮询与约 `10` 秒跳转节流）。
  * 零界面跳转入口：`InvestigationIdeal.onCreate`（弹出 Toast 并跳转 `ACTION_ACCESSIBILITY_SETTINGS`）。
  * 无障碍监听入口：`Bring.onAccessibilityEvent`。
* **无障碍配置与权限清单**：
  * `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`、监听范围为全局通配（未限定 `packageNames`），且省略无障碍服务描述。
  * 声明权限：`BIND_ACCESSIBILITY_SERVICE`、`CALL_PHONE`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`。
  * `classes.dex` 明文命中 `AccessibilityService` 与 `AccessibilityNodeInfo`。
* **文本同形字对抗**：从桌面名 `Фoтo`、无障碍服务名 `Систeмный прoцеcc` 到恐吓正文 `Cиcтемa нe коррeктнo рaботaет...` 均全句穿插拉丁与西里尔同形字母，规避关键词与正则检测。
* **外联 C2 地址**：`hxxp://hellowopung[.]com/g4lihra9pa66wsotb3ne/index[.]php`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为本地实测单包样本剖析档案，原档案未附外部网页链接）。
* **真实下载样本**：
  * 样本 SHA-256：`22b04368651be005812dc771893c87546b2e39b7c896e9f394061aed3dd2cd87`
  * 样本总库路径：[RuMMS_22b04368651be005.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/RuMMS_22b04368651be005.apk)
  * 实测样本与 UTG 目录：[RuMMS__22b0436865.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/RuMMS__22b0436865.apk) · [RuMMS__22b0436865](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/RuMMS__22b0436865)
