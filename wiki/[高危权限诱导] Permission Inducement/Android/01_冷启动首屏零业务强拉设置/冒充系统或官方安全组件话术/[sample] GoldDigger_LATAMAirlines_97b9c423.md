# [sample] GoldDigger换皮南美LATAM Airlines跨洲投放并残留中文口令提示样本（97b9c423）

* **攻击类型**：Android 移动银行木马（Mobile Banking Trojan，`GoldDigger` / `GoldFactory` 家族）· 跨洲仿冒南美航空公司官方应用，采用 DPT 加壳保护、多桌面别名隐身、无障碍服务与设备管理器权限叠加及网银凭据覆盖层窃密。
* **活跃时间与地区**：2025–2026 年（捕获自 `live_malwarebazaar` 样本池）· 将原本活跃于东南亚政务与金融领域的木马构建模板横向扩展至拉美航空及金融消费群体（原档案未披露该单包具体感染规模与涉案金额）。
* **涉事软件与样本**：
  * **恶意家族**：`GoldDigger` / `GoldFactory`
  * **伪装应用与桌面名**：`LATAM Airlines`（冒充南美最大航空公司之一拉塔姆航空）
  * **包名**：`com.vswttx.wjg.jvxbk.lefk`
  * **SDK 与权限规模**：`minSdk=26`、`targetSdk=32`，共声明 `49` 项权限
  * **签名证书**：`Common Name: Th, Organizational Unit: bbd580a8a7ed44e4a7495ee869cf1a7f, Organization: bbd580a8a7ed44e4a7495ee869cf1a7f, Local`（与东南亚波次 `CORETAX`/`M-Pajak` 样本采用同源证书生成模板）
  * **关键组件与原生库**：`libdpt` 壳保护、`libASDFGHJ.so`、3 个桌面启动器别名；高危权限含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN` 及短信读写权限
  * **SHA-256**：`97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b`（`18,847,021` 字节，单 DEX 结构）
  * **本地归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GoldDigger_97b9c4233a68_97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger_97b9c4233a6889df.apk`；本地实样实体 `c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\97b9c4233a6889df\97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨洲换皮仿冒南美航司投放侧载包

* **行为序列与强迫交互**：
  1. 华语背景的 `GoldFactory` / `GoldDigger` 团伙沿用与东南亚政务波次（如印尼 `CORETAX` / `M-Pajak`）完全一致的构建模板、签名证书结构及原生保护库，仅替换外壳品牌，将恶意 APK 换皮伪装为南美航司 `LATAM Airlines` 诱导用户下载侧载。
  2. 安装后使用随机化包名 `com.vswttx.wjg.jvxbk.lefk`，并内置 3 个桌面启动器别名用于后续入口切换与隐藏。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装名称】**
> * 应用展示名称：`"LATAM Airlines"`

#### 阶段 2：冷启动密码规则本地化残留泄露与初筛诱导

* **行为序列与强迫交互**：
  1. 应用启动后结合 `libdpt` 壳装载二阶段业务模块，以航司账户注册、登录或密码设置表单作为前端交互伪装。
  2. 在 `account_no_number` 校验提示字段中，团伙未能完全清理东南亚/华语模板字符串，直接向用户侧或资源层暴露了简体中文口令复杂度要求（与同批印尼 `CORETAX` 样本同源）。
* **真实诱骗原话 / 界面文案**：

> **【跨洲模板残留简体中文密码校验原文（`account_no_number`）】**
> * 「请输入6–12位，最少1个字母+数字组合」

#### 阶段 3：诱导授予无障碍服务、悬浮窗与设备管理器权限

* **行为序列与强迫交互**：
  1. Manifest 声明 49 项权限，核心包含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW` 与 `BIND_DEVICE_ADMIN`，构建“跳转系统无障碍列表诱导开启全局控制 + 悬浮窗叠层引导 + 设备管理器防卸载”的权限底座。
  2. 受害者一旦在系统设置中开启无障碍控制权限，恶意组件即获得跨应用窗口感知与屏幕交互操控能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面引导话术（因受 `libdpt` 壳保护，动态引导文本无法在明文 DEX 中直接展开）。

![阶段 3 实景（同行为序列机制参照）：Android 无障碍权限诱导典型系统交互流转参照（图示为另一样本从系统 Accessibility 列表点击 "Protezione Cliente" 并弹出 "Allow Protezione Cliente to have full control of your device?" 系统确认框的 7 帧真机画面）](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：监测前台应用并注入网银凭据/卡密覆盖层与短信拦截

* **行为序列与强迫交互**：
  1. 获权后，样本结合无障碍服务、悬浮窗权限与短信读写权限，监测目标银行及金融应用切入前台，准备渲染伪造凭据输入页面套取账号密码与银行卡号/CVV 信息，并同步拦截短信一次性验证码（静态字符串检索已命中 `login` 与 `cvv` 凭据采集相关字段）。
  2. 注：因该单包经 `libdpt` 加壳且安装包内本地 `html_assets` 为空，远端或动态解密后的实际覆盖层 HTML 页面渲染流程需运行期联网捕获确认。
* **真实诱骗原话 / 界面文案**：原文未披露运行期动态下发的覆盖层表单全文（静态字符串层命中 `login` 与 `cvv` 关键词）。

![阶段 4 实景（同行为序列机制参照）：移动木马监测目标应用切前台后压栈的全屏 WebView 登录表单机制参照（图示为另一样本的 "Hey, Login Now" / "Employee ID" 输入框与 "Next"、"Forgot password?" 界面流转）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同行为序列机制参照）：网银覆盖层在窃取登录口令后串联二阶段银行卡信息核验 WebView 覆盖层参照（白底网页展示 "Enter card details" 标题、卡组织标识、"Card number" 输入框与蓝色 "Continue" 按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

1. **跨洲同源构建器与签名指纹**：
   * 包名 `com.vswttx.wjg.jvxbk.lefk`，`minSdk=26 -> targetSdk=32`，签名证书采用 `CN=Th` 搭配 32 位十六进制哈希 `OU/O`（`bbd580a8a7ed44e4a7495ee869cf1a7f`），与 2025 年印尼 `CORETAX`/`M-Pajak` 等 Wave 14 样本证书模板完全一致。
2. **DPT 加壳与原生库对抗**：
   * 样本为 `18,847,021` 字节单 DEX APK，受 `libdpt` 加壳保护，且携带随机命名原生库 `libASDFGHJ.so` 及 3 个桌面启动器别名；静态清单元未包含本地 HTML 资产（`html_assets` 为空），说明覆盖层页面依赖壳解密载荷或远端动态下发。
   * **分析边界说明**：在未脱壳的静态字节取证中，Manifest 声明的 49 项权限（含无障碍、悬浮窗、设备管理及短信读写）及 `login`/`cvv` 字符串线索可直接确认；“简体中文密码提示”与“3 个桌面别名”源于原归档及同源模板逆向记录，受 `libdpt` 壳遮蔽未在未脱壳单 DEX 摘要中直接展开，覆盖层渲染需运行期验证。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原档案未附外部网页报道 URL（本档案依据 `live_malwarebazaar` 样本池实样静态分析及既有事件档案整理）。
* **真实下载样本**：
  * **样本实体（`GoldDigger` · `LATAM Airlines`）**：
    * 完整 SHA-256：`97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GoldDigger_97b9c4233a68_97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger_97b9c4233a6889df.apk`
    * 本地落盘实体：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\97b9c4233a6889df\97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b.apk`、`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b.zip`
