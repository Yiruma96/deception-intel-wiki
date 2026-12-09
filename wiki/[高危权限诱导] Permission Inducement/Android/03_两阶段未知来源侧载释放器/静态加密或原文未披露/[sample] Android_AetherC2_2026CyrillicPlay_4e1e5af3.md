# [sample] Android AetherC2 西里尔与拉丁同形字仿冒 Google Play Service 远控实样（BadPack 篡改 + 隐藏桌面入口 + 44 权限）

* **攻击类型**：高危权限诱导 · 跨字符集同形字伪装与 BadPack 对抗远控木马（使用西里尔/拉丁混排同形字 `'Gооgle Рlау Sеrviсе'` 伪装系统服务名称与无障碍标签，配合禁用桌面入口与 ZIP 头篡改逃避检测，伺机窃取锁屏密码与交互凭据）
* **活跃时间与地区**：`2026-12-05`（首次捕获） · 地区未限定 · 与同日捕获的 `f1110340`（`Ricardo` 7 权限投放器）构成 `AetherC2` 两阶段载荷协同链路（无具体感染人数或涉案金额披露）
* **涉事软件与样本**：
  * **伪装应用 / 桌面名**：`Gооgle Рlау Sеrviсе`（西里尔字母 `о`/`Р`/`а`/`у`/`е`/`с` 与拉丁字母混排，视觉等同 `Google Play Service`；原始文件名 `base.apk`，体积 `4,535,489` 字节；情报记录包名 `x3qq3.owkr7ptj.osn0ng3.gyy40jsb.x770566ef2142`，`SDK 33`，主入口 `A1` 默认 `enabled="false"`）
  * **恶意家族**：`AetherC2`
  * **签名证书主体**：情报记录伪造 `Organization: j4velin development`
  * **高危权限与关键组件**：情报记录声明 `44` 项权限，并命中 `keyguard_pin_check` 与 `webview_js_interface`（注：因样本存在 `BadPack` ZIP 扩展字段篡改，标准自动化静态解析器在未修复头部前会报错中止）
  * **样本 SHA-256**：`4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5`
  * **本地样本归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AetherC2_4e1e5af3170e_4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AetherC2_4e1e5af3170e1d47.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：承接一阶段投放器与 BadPack 结构混淆落地

* **行为序列与强迫交互**：
  1. 在完整攻击链中，该包可作为一阶段投放器（如 `f1110340` 等低权限释放器）在用户放行「允许安装未知应用」后于端内安装的核心远控载荷（`base.apk`）。
  2. 样本在打包阶段对 ZIP 扩展字段实施 `BadPack` 篡改（`Corrupt extra field 472e (size=11822)`），干扰传统安全解包引擎提取包内权限与 DEX 代码。
  3. 安装完成后，应用主入口组件 `A1` 默认配置 `enabled="false"`，隐藏桌面启动图标，避免在受害者桌面留下可疑入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段前置投递话术。

![阶段 1 机制参照（本机实拍同类样本 282a4dcdc285 UTG 序列）：展示恶意应用以系统安全告警/设备风险提示作为前置诱导驱动用户前往开启高危权限的流转参照](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 2：借「未知来源安装」放行与西里尔同形字标签诱导授权

* **行为序列与强迫交互**：
  1. 在前置释放器引导受害者打开系统「Install unknown apps（允许安装未知应用）」开关后，本载荷完成安装并向受害者展示系统组件或服务提示。
  2. 样本的应用显示名称及无障碍服务标签均采用西里尔与拉丁混排同形字 `'Gооgle Рlау Sеrviсе'`（肉眼与正版 Google Play Service 几乎无法分辨），诱导受害者在系统权限/无障碍授权列表将其误认为系统原生核心组件并授予权限。
* **真实诱骗原话 / 界面文案**：

> **【跨字符集同形字伪装名称与无障碍标签（情报档案实提）】**
> * `"Gооgle Рlау Sеrviсе"`（其中字母 `о`、`Р`、`а`、`у`、`е`、`с` 混用西里尔同形字符，视觉伪装为 Google Play 服务）

![阶段 2 机制参照（本机实拍同类样本 545fb5d571ca UTG 序列）：展示系统 Install unknown apps（Allow from this source）放行、安装确认与无障碍权限引导页的典型两阶段流转序列](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：高权限远控驻留与锁屏密码/WebView 凭据窃密

* **行为序列与强迫交互**：
  1. 依托情报记录中声明的 `44` 项权限及隐藏的启动入口，载荷在后台维持远控会话。
  2. 依据核心行为原语，木马可调用 `keyguard_pin_check` 校验或窃取设备锁屏 PIN 码，并借助 `webview_js_interface` 实施交互注入与凭据收集。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段端内额外提示文案。

---

### 真实样本静态逆向与代码对抗特征

* **`BadPack` ZIP 扩展字段篡改（静态解析边界）**：
  * 本地磁盘落盘文件为 `4,535,489` 字节的 `PK` 头 APK（SHA-256 精确匹配 `4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5`），但 ZIP 结构存在扩展字段损坏，导致标准 APK 解析器报 `'Corrupt extra field 472e (size=11822)'` 失败，无法在未修复头部前直接读出 DEX 数量、权限清单与组件列表。
* **情报记录的混淆与对抗指纹**：
  * **Unicode 跨字符集同形字混淆**：应用显示名与无障碍标签设为混排字符串 `'Gооgle Рlау Sеrviсе'`（`mixed_confusable_scripts=True`），专用于欺骗肉眼识别与纯 ASCII 关键字黑名单校验。
  * **组件隐匿与随机包名**：包名为无规律随机多段字符 `x3qq3.owkr7ptj.osn0ng3.gyy40jsb.x770566ef2142`（`SDK 33`，`44` 项权限），主入口 Activity `A1` 默认设为 `enabled="false"` 隐藏桌面图标。
  * **签名与高危行为特征**：证书伪造为 `Organization: j4velin development`；情报提取 DEX 命中 `keyguard_pin_check` 与 `webview_js_interface`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部独立网页报道（本案为 MalwareBazaar 在野捕获单包实样解析）。
* **真实下载样本**：
  * MalwareBazaar 样本档案：[4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5](https://bazaar.abuse.ch/sample/4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5/)
  * 完整 SHA-256：`4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5`
  * 本地加密归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AetherC2_4e1e5af3170e_4e1e5af3170e1d47435d6f6352169e885e7401e9fb42f601fda5ffec36c05be5.zip`
  * 本地解包实样：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AetherC2_4e1e5af3170e1d47.apk`
