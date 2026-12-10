# [sample] Copybara 假冒意大利 Widiba 银行令牌动态换标与八语模板木马样本（57c6896e）

* **攻击类型**：高危权限诱导 · 假冒银行令牌动态替换 HTML 品牌名诱授无障碍及 VNC 接管
* **活跃时间与地区**：2025 年捕获 · 针对意大利及欧洲多国银行用户（内置 8 国欧洲语言本地 HTML 模板）
* **涉事软件与样本**：伪装桌面应用名及系统无障碍服务名 `Widiba Token`（HTML 模板内硬编码伪装 `Chrome Update` / `Google Chrome`，运行期动态替换为自身应用标签）；包名 `com.frmsena.mwhsgxz`；恶意家族 **Copybara**；APK 体积 `12,126,088` 字节（未加壳标准 APK，含 2 个 DEX 共 `15,270,168` 字节、12 份内嵌 HTML/JS 资产）；Manifest 共声明 35 项权限，命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`；SHA-256 `57c6896ef32e6e1989b69abc7c8cf179173b8b3a061f363b3b7a6421e87778eb`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Copybara_57c6896ef32e6e19.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触伪装与运行期动态品牌替换

* **行为序列与强迫交互**：
  1. 攻击者将木马桌面图标与名称伪装为意大利 **Widiba** 银行令牌应用（`Widiba Token`，包名 `com.frmsena.mwhsgxz`）。
  2. 应用内置 `pg-en`、`it`、`de`、`es`、`fl`、`gr`、`pt`、`se` 共 8 套欧洲语言本地 HTML/JS 引导模板，并在运行前先执行模拟器环境检测，若检测到处于沙箱/模拟器环境则直接退出以逃避动态分析。
  3. 在正常真机冷启动后，应用进入 `_create_ui2` 方法加载对应语言的本地 HTML 模板，并在运行期调用 `Application.getLabelName()` 将模板内的字面量 `"Chrome Update"` / `"Google Chrome"` 动态替换为自身应用名及图标，使诱导界面随包名配置漂移伪装为任意目标银行品牌。
* **真实诱骗原话 / 界面文案**：

> **【本地 HTML 模板初始伪装标题（运行期动态替换前）】**
> * `"Chrome Update"`（Chrome 更新）
> * `"Google Chrome"`

#### 阶段 2：单按钮本地 HTML 引导与后台通知回拉

* **行为序列与强迫交互**：
  1. 页面以“安全更新”和“防病毒保护”为借口，通过单按钮交互（无取消/跳过出口）分三步指导受害者前往系统无障碍服务列表开启对应服务。
  2. 若受害者未完成无障碍授权或中途退出，后台服务会触发延迟重跳逻辑，并弹出重要权限激活通知持续将用户拉回引导界面。
* **真实诱骗原话 / 界面文案**：

> **【后台延迟回拉通知文案（原文转述/关键词）】**
> * `"Important"` / `"Activate Permission"`（重要 / 激活权限）

![阶段 2 实景（同序列系统机制参照）：银行安全防护模块以权限要求弹窗跳转无障碍列表并循环重拉诱导流转参照](../../../../assets/samples/android/21a682236b42_utg_storyboard.png)

#### 阶段 3：系统无障碍列表品牌错配与全权控制授权

* **行为序列与强迫交互**：
  1. 当用户跳转至 Android 系统无障碍服务列表时，由于 Manifest 中 `<service>` 的 `android:label` 与 `<application>` 标签一致，系统列表中实际显示的服务名为 `Widiba Token`（而非静态 HTML 原文所写的 `Google Chrome`）。
  2. 服务描述栏以防病毒与安全保护为幌子诱导用户点选开启开关，随后触发系统级“允许完全控制您的设备？”高危确认弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体完整对话（无障碍服务描述字段以防病毒安全名义引导授权）。

![阶段 3 实景（同序列系统机制参照）：系统无障碍列表、服务详情开关及「Allow ... to have full control of your device?」终态授权弹窗参照](../../../../assets/samples/android/69f1433daddd_utg_storyboard.png)

#### 阶段 4：获权后设备防卸载、短信截码与 VNC 盗刷

* **行为序列与强迫交互**：
  1. 成功获取无障碍权限后，样本结合清单声明的设备管理器（`BIND_DEVICE_ADMIN`）、应用列表枚举（`QUERY_ALL_PACKAGES`）、短信读取与接收（`READ_SMS`、`RECEIVE_SMS`）、通讯录读取（`READ_CONTACTS`）及未知来源应用安装（`REQUEST_INSTALL_PACKAGES`）等 35 项权限，可对银行及金融应用实施覆盖窃密、验证码截获、远程 VNC 操控盗刷及防卸载锁定。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳双 DEX 与本地多语 HTML/JS 资产**：样本 APK 体积 `12,126,088` 字节，含 2 个未加壳 `classes.dex`（总计 `15,270,168` 字节），无商用加壳特征；包内嵌入 12 份 HTML/JS 资产，覆盖 `pg-en/it/de/es/fl/gr/pt/se` 八国语言模板。
* **运行期动态品牌注入机制**：在 `_create_ui2` 中读取 `Application.getLabelName()` 与应用图标，动态重写 WebView 本地 HTML 内的 `"Chrome Update"` / `"Google Chrome"` 字面量，实现前端品牌名与后端包名配置的解耦漂移。
* **反沙箱与清单权限面**：内置模拟器检测逻辑并在命中时主动退出（导致部分自动化跑测未触发无障碍流程）；`AndroidManifest.xml` 明文声明 35 项权限，直接命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS` 与 `REQUEST_INSTALL_PACKAGES`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页分析全文（本档案依据本地实测恶意样本静态取证与真机 UTG 测试结果整理）。
* **真实下载样本**：
  * SHA-256：`57c6896ef32e6e1989b69abc7c8cf179173b8b3a061f363b3b7a6421e87778eb`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Copybara_57c6896ef32e6e19.apk`
