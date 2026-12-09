# [sample] GoatRAT（com.tgt.mmt / 1b38f612）28.8 MB 重型 Android 13 极简权限巴西 PIX 自动化转账木马逆向剖析

* **攻击类型**：Android 高危权限诱导 · 极简权限面 + 重型体积膨化规避与纯无障碍悬浮黑幕 PIX 自动盗刷（GoatRAT 家族）
* **活跃时间与地区**：2023-07-31 在野捕获（MalwareBazaar 来源）· 针对巴西网银（如 Nubank、CAIXA 等）与 PIX 即时支付体系；单包档案未单独披露感染量与涉案金额
* **涉事软件与样本**：伪装应用名 `teste app`（葡萄牙语「测试应用」，系统无障碍列表中显示蓝色 `CAIXA` 图标）；包名 `com.tgt.mmt`；`minSdk=24 -> targetSdk=33`（Android 13）；体积 `28,838,678` 字节（未加壳单 DEX `3,434,272` 字节）；恶意家族 `GoatRAT`；无障碍服务类 `com.tgt.mmt.events.Accessibility`（`accessibility_service_description="teste app"`）；伪造签名证书 `CN=Mr. Paxton Doyle PhD, OU=Production, O=Group, L=Dinamouth, ST=New Jersey, C=Syrian Arab Republic`；清单仅声明 7–8 项极简权限（不含短信、通讯录、通话或设备管理员权限，核心包含 `BIND_ACCESSIBILITY_SERVICE`、`POST_NOTIFICATIONS`、`SYSTEM_ALERT_WINDOW`）；SHA-256 `1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GoatRAT_1b38f612a6e8_1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GoatRAT_1b38f612a6e83edb.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：极简权限伪装与重型膨化包落地

* **行为序列与强迫交互**：
  1. 攻击者将恶意 APK 体积膨化至 `28,838,678` 字节（约 `28.8 MB`），逼近部分端云静态扫描器与沙箱的 `30 MB` 体积上限，降低入库与安装期检出率。
  2. 样本彻底舍弃传统银行木马动辄 30–40 项的敏感权限表，清单仅保留极简权限集合（不含短信、通讯录、通话或设备管理员权限），仅依赖 `BIND_ACCESSIBILITY_SERVICE`、`POST_NOTIFICATIONS` 与 `SYSTEM_ALERT_WINDOW` 即可完成后续控屏与盗刷。
  3. 应用名取为葡萄牙语 `teste app`（测试应用），同时在系统无障碍条目中绑定巴西联邦储蓄银行（`CAIXA`）蓝色方标作为视觉伪装。
* **真实诱骗原话 / 界面文案**：原文未披露安装投递阶段具体社工引流话术。

#### 阶段 2：端内葡语优化弹窗诱导跳转无障碍设置

* **行为序列与强迫交互**：
  1. 样本在 Android 13 环境下冷启动后，于纯黑背景界面中央弹出深灰色圆角模态提示框，以“为所有用户提供优化且包容的体验”为由要求启用设备无障碍权限。
  2. 对话框未提供「拒绝」或「稍后再说」按钮，右下角仅设置单一确认按钮 `ATIVAR`（启用），点击后引导受害者跳转至系统无障碍设置页。
* **真实诱骗原话 / 界面文案**：

> **【本样本真机实采葡语诱导弹窗原话】**
> * `"ALERTA"`（提醒）
> * `"Gostaríamos de chamar sua atenção para a importância de ativar a permissão de acessibilidade em seu dispositivo. Essa funcionalidade é projetada para fornecer uma experiência otimizada e inclusiva para todos os usuários."`（我们希望引起您对在设备上激活无障碍权限重要性的关注。该功能旨在为所有用户提供优化且包容的体验。）
> * `"ATIVAR"`（启用）

![阶段 2 实景（本机实拍）：深色背景下弹出葡语 ALERTA 诱导对话框，声称激活无障碍权限可提供优化且包容的用户体验，右下角仅提供 ATIVAR 启用按钮](../../../../assets/samples/android/1b38f612a6e8_emu_step1.png)

#### 阶段 3：系统无障碍列表定位与服务开启交互

* **行为序列与强迫交互**：
  1. 跳转至 Android 系统 `Accessibility`（无障碍）设置列表页后，`DOWNLOADED APPS`（已下载应用）栏目下展示带有蓝色 `CAIXA` 图标的 `teste app` 条目（初始状态为 `Off`）。
  2. 该服务的无障碍说明字段（`accessibility_service_description`）仅敷衍重复填写为 `"teste app"`，未向用户披露任何真实辅助功能用途，诱导用户点入并开启 `com.tgt.mmt.events.Accessibility` 服务。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表与服务描述实采文案】**
> * `"teste app"`（测试应用）

![阶段 3 实景（本机实拍）：Android 系统 Accessibility 设置列表页 DOWNLOADED APPS 栏中显示带有蓝色 CAIXA 图标的 teste app（Off）](../../../../assets/samples/android/1b38f612a6e8_emu_step2.png)

#### 阶段 4：悬浮黑幕遮屏与巴西网银 PIX 自动化盗刷

* **行为序列与强迫交互**：
  1. 一旦获得无障碍权限，木马即借助窗口内容读取能力（DEX 明文命中 `a11y_window_content`）实时监控巴西银行应用（如 Nubank 等）的前台窗口控件与账户余额。
  2. 检测到受害者打开目标网银后，样本调用 `SYSTEM_ALERT_WINDOW` 权限在前台覆盖黑幕遮罩屏蔽用户视线。
  3. 在黑幕遮挡期间，利用 `com.tgt.mmt.events.Accessibility` 自动读取界面控件并填入攻击者控制的 PIX 即时支付密钥，静默完成实时转账盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露黑幕遮罩与自动转账阶段具体文本话术。

---

### 真实样本静态逆向与代码对抗特征

* **体积膨化与明文 DEX 结构**：APK 总大小 `28,838,678` 字节（逼近 30 MB 沙箱体积阈值），实测为未加壳标准 APK，仅含 1 个未加密 DEX（`3,434,272` 字节），无商用加壳特征。
* **极简权限面与目标 SDK**：`minSdk=24 -> targetSdk=33`（Android 13）；Manifest 实测声明 8 项权限（初始分析记录 7 项极简核心集合，零短信/通讯录/通话/设备管理权限），命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`POST_NOTIFICATIONS`、`SYSTEM_ALERT_WINDOW`。
* **无障碍组件与 DEX 行为锚点**：声明无障碍服务类 `com.tgt.mmt.events.Accessibility`（`accessibility_service_description="teste app"`）；DEX 明文命中 `a11y_window_content`。
* **伪造签名证书**：采用 Faker 批量伪造的人名机构证书：`CN=Mr. Paxton Doyle PhD, OU=Production, O=Group, L=Dinamouth, ST=New Jersey, C=Syrian Arab Republic`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为 MalwareBazaar 在野捕获单包实测逆向归档；关联父级事件：`[事件] GoatRAT巴西银行木马滥用无障碍自动操控即时支付盗刷.md`）
* **真实下载样本**：
  * **来源平台**：MalwareBazaar（捕获日期 `2023-07-31`）
  * **SHA-256**：`1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031`
  * **本地样本总库路径**：
    * [GoatRAT_1b38f612a6e8...zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GoatRAT_1b38f612a6e8_1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031.zip)（密码 `infected`）
    * [GoatRAT_1b38f612a6e83edb.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GoatRAT_1b38f612a6e83edb.apk)
  * **原始调研归档路径**：
    * [1b38f612...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1b38f612a6e83edb/1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031.apk)
    * [1b38f612...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/1b38f612a6e83edbdcaee91b8aa3ff439d3e9556bc27997909a6c8e30f8e0031.zip)（密码 `infected`）
