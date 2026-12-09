# [sample] GoldFactory 跨洲换皮南美航司 LATAM Airlines 残留简体中文密码校验提示案（ecc66932）

* **攻击类型**：Android 移动银行木马（`GoldDigger` / `GoldFactory` 家族）· 跨洲仿冒南美航空公司 `LATAM Airlines`，沿用东南亚同源 `CN=Th` 证书模板与 `libdpt` 加壳架构，以机票退改及航司账户登录为诱饵（资源中遗留未清理干净的简体中文口令复杂度提示），诱导用户开启无障碍服务、悬浮窗及短信权限以窃取登录凭据。
* **活跃时间与地区**：2025–2026 年（捕获自 `MalwareBazaar` 在野样本库；针对拉美航空消费群体投放，与泰国 `Digital Pension`、印尼 `M-Pajak` / `CORETAX` 及菲律宾 `eGOVph` 属同一跨洲黑产产线；原档案未披露该单包具体感染量与涉案金额）。
* **涉事软件与样本**：
  * **恶意家族**：`GoldDigger` / `GoldFactory`
  * **伪装应用名称**：`LATAM Airlines`（冒充拉美最大航空公司拉塔姆航空）
  * **包名与运行环境**：`com.keeio.foe.rdbmra.ibmmqq`（`SDK 32`，体积 `18,847,021` 字节，共 `1,097` 个条目，单 DEX 结构）
  * **签名证书指纹**：原归档记录为团伙同源模板 `Common Name: Th, Organizational Unit: ac97847d23ee4a12851e0529357a7863, Organization: ac97847d23ee4a12851e0529`（`C=50`，APK 内签名文件为 `META-INF/AC97847D.RSA`）
  * **加壳与原生库**：`libdpt` 加固保护，携带随机命名原生库 `libHmHfWCLb`、`libGbEGfrih`、`libTsFaczQI` 等
  * **高危权限**：Manifest 共声明 `49` 项权限，涵盖 `BIND_ACCESSIBILITY_SERVICE`（`AccessibilityService`）、`SYSTEM_ALERT_WINDOW` 及短信收发权限
  * **SHA-256**：`ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7`
  * **本地归档路径**：样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/GoldDigger-GoldFactory_ecc66932f774_ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GoldDigger-GoldFactory_ecc66932f774a432.apk`；本地实样实体 `c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ecc66932f774a432\ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7.apk`、`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨洲换皮仿冒拉美航司 `LATAM Airlines` 投放侧载包

* **行为序列与强迫交互**：
  1. 攻击团伙直接复用与东南亚政务波次相同的自动化打包体系与 `CN=Th` 签名模板，将随机包名设为 `com.keeio.foe.rdbmra.ibmmqq`、桌面应用名设为 `LATAM Airlines`，冒充拉美知名航司客户端诱导目标地区用户侧载安装。
  2. 安装包内置 `libdpt` 壳及随机命名的原生动态库（`libHmHfWCLb`、`libGbEGfrih`、`libTsFaczQI` 等）对抗静态分析。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装应用名】**
> * `"LATAM Airlines"`

#### 阶段 2：借机票退改/账户登录引导并残留简体中文密码提示

* **行为序列与强迫交互**：
  1. 启动后，木马以机票退改或航司账户登录验证为诱饵收集用户凭据（静态资源串命中 `login`）。
  2. 在密码设置或输入校验环节，原归档记录该拉美航司换皮包的资源表中仍遗留有未本地化清除的简体中文口令规则提示，暴露了同一套黑产工厂代码跨洲际批量复用的源头特征。
* **真实诱骗原话 / 界面文案**：

> **【原归档记录的资源表残留简体中文密码校验提示】**
> * 「请输入6–12位，最少1个字母+数字组合」

#### 阶段 3：诱导授予无障碍服务、悬浮窗与短信权限

* **行为序列与强迫交互**：
  1. Manifest 申报 `49` 项高危权限，核心包含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW` 与短信收发权限。
  2. 在航司登录或核验流程推动下引导用户开启无障碍与悬浮窗权限，以获取全局窗口感知与后台交互拦截能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体授权引导话术（具体弹窗逻辑受 `libdpt` 加固遮蔽）。

#### 阶段 4：后台窃取登录凭据与短信验证码

* **行为序列与强迫交互**：
  1. 获权后结合无障碍服务、悬浮窗与短信收发权限在后台窃取账户登录凭据并截获短信验证码。
  2. 注：因样本未包含独立本地 HTML 资产（`html_assets` 为空）且单 DEX 经 `libdpt` 壳保护，远端或解密后的实际前端页面渲染行为需待运行期观测验证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段动态下发或解密呈现的界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨洲同源产线指纹**：证书结构沿用 `CN=Th` + 32 位哈希 `OU`/`O` + `C=50`（签名文件 `META-INF/AC97847D.RSA`），与 `Digital Pension`（`174ef805`）、印尼 `M-Pajak`（`704b519e`）及同家族 `CORETAX`/`eGOVph` 保持同构，实证同一套构建工厂从东南亚政务扩展至南美民航领域。
* **`libdpt` 加壳与随机化原生库**：APK 共 `18,847,021` 字节、`1,097` 个条目，仅含 `1` 个 `classes.dex` 且受 `libdpt` 加壳保护；SO 库采用随机字符命名（`libHmHfWCLb`、`libGbEGfrih`、`libTsFaczQI` 等）；Manifest 命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`SYSTEM_ALERT_WINDOW` 及短信收发权限，资源串命中 `login`。
* **静态分析边界**：在未脱壳的二进制静态层中，因 `libdpt` 阻断了业务 DEX 指令与字符串转储的直接展开，仅能核验 Manifest 权限集合、`login` 关键词及 `META-INF/AC97847D.RSA` 文件存在性，无本地 `html_assets` 或明文 C2 URL；中文口令提示与 `CN=Th` 证书主体字段源自原档案及同源模板逆向记录，完整交互流程需运行期脱壳验证。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原归档未附外部网页报道 URL（本档案依据 `MalwareBazaar` 样本池实样静态分析及关联母事件 `GoldDigger` / `GoldFactory` 系列档案整理）。
* **真实下载样本**：
  * **样本实体（`GoldDigger-GoldFactory` · `LATAM Airlines`）**
    * 完整 SHA-256：`ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7`
    * 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/GoldDigger-GoldFactory_ecc66932f774_ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GoldDigger-GoldFactory_ecc66932f774a432.apk`
    * 本地落盘实体：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ecc66932f774a432\ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7.apk`、`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7.zip`
