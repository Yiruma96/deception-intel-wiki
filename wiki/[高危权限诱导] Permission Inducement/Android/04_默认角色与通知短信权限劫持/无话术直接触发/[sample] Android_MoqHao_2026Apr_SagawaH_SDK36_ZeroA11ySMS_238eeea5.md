# [sample] Android 16 `MoqHao` 日本佐川快递伪装木马（`Sagawa-H` / `238eeea5`）免无障碍短信劫持与单字段异常证书样本剖析

* **攻击类型**：高危权限诱导 · Android 16（`SDK 36`）快递物流短信钓鱼引流、免无障碍电话与全套短信权限劫持及原生 SO 载荷执行（`MoqHao` / `Roaming Mantis`）
* **活跃时间与地区**：2026-04-15 首次在野捕获（MalwareBazaar 收录 `sagawa.apk`）· 面向日本等东亚移动用户群体（仿冒日本佐川急便快递），具体感染量与涉案金额未在单包档案中披露
* **涉事软件与样本**：
  * **伪装应用与包名**：`Sagawa-H`（原始交付文件名 `sagawa.apk`，随机三段高熵包名 `uo4ly9a4bo.lab58y_dks.h16n0i8vl1gg`，`targetSdk=36`，体积 `3,016,263` 字节）
  * **签名证书**：仅含孤立单字段的畸形证书主体 `Country: AR`（`C=AR`）
  * **恶意家族**：`MoqHao`（`Roaming Mantis`）
  * **原生载荷与高危权限**：仅含 `6,072` 字节极简 `classes.dex` 及核心原生库 `lib/arm64-v8a/libzln.so`；Manifest 实测声明 19 项权限（旧摘要记为 18 项），包含 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_PHONE_STATE`、`POST_NOTIFICATIONS`、`DUMP`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 与外部存储访问；**不依赖无障碍服务**（`a11y=0`、`admin=0`、`vpn=0`）
  * **SHA-256**：`238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3`（ZIP 归档 SHA-256：`36ceddada26f61b9de739a96a1de9d070b9c40252d1f075fd02f307ca40e5256`）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/MoqHao_238eeea51b2d_238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/MoqHao_238eeea51b2d53ff.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒日本佐川急便快递异常短信引流与侧载投递

* **行为序列与强迫交互**：
  1. 攻击者以日本知名物流企业佐川急便（Sagawa Express）为幌子，构造配送异常或查件钓鱼短信向目标用户群发，诱导点击链接侧载名为 `sagawa.apk`（桌面显示名 `Sagawa-H`）的安装包。
  2. 样本主动适配最新 Android 16（`targetSdk=36`）并采用高熵随机包名 `uo4ly9a4bo.lab58y_dks.h16n0i8vl1gg`，同时彻底剥离高告警风险的无障碍服务与设备管理器权限声明，以低噪声权限面降低终端查杀阻力。
* **真实诱骗原话 / 界面文案**：原文未披露本变体配套钓鱼短信落地页的逐字原文（家族典型话术为包裹配送异常提醒及安装查件应用）。

#### 阶段 2：冷启动直弹电话状态及短信全套运行时权限索取

* **行为序列与强迫交互**：
  1. 受害者安装并启动 `Sagawa-H` 后，应用直接在粉紫桌面背景上依次触发高敏运行时权限弹窗，率先请求拨打和管理电话权限（对应 `READ_PHONE_STATE` 等设备标识与通话权限）。
  2. 随后集中索取 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`POST_NOTIFICATIONS` 与外部存储权限（或关联 `MoqHao` 家族引导切换默认短信应用的交互），诱使受害者连续点击 `Allow` 交出设备通信与短信收发控制权。
* **真实诱骗原话 / 界面文案**：

> **【真机运行时电话管理权限弹窗（真机实拍提取）】**
> * `"Allow Sagawa-H to make and manage phone calls?"`（允许 Sagawa-H 拨打和管理电话吗？）
> * 交互按钮：`Allow`（允许）/ `Deny`（拒绝）

![阶段 2 实景（本机实拍）：粉紫渐变系统桌面上直接弹出系统权限授权框，询问是否允许 Sagawa-H 拨打和管理电话（Allow / Deny）](../../../../assets/samples/android/238eeea51b2d_emu_step1.png)

#### 阶段 3：原生 `libzln.so` 驱动银行短信 OTP 截获与群发钓鱼扩散

* **行为序列与强迫交互**：
  1. 权限放行后，仅 `6,072` 字节的极简 `classes.dex` 壳层移交控制权至原生动态库 `lib/arm64-v8a/libzln.so`。
  2. 样本在不启用无障碍服务的前提下，直接依靠已取得的 `READ_SMS`、`RECEIVE_SMS` 与 `SEND_SMS` 全套短信权限截获银行双因素认证一次性验证码（OTP）并回传攻击者，同时利用受害者本机通讯录与号码资源对外群发新的钓鱼短信实施裂变传播，配合 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 维持后台常驻。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简 DEX + 原生 SO 载荷下沉**：
  * 样本总大小 `3,016,263` 字节，但仅包含 1 个 `classes.dex`（`total_dex_bytes=6,072` 字节），Java 层几乎不包含业务代码，核心通信、加密与短信劫持逻辑下沉至 `lib/arm64-v8a/libzln.so`，可有效规避仅分析 DEX 字节码的静态扫描器。
* **畸形单字段证书与高熵随机包名**：
  * 包名采用随机三段式结构 `uo4ly9a4bo.lab58y_dks.h16n0i8vl1gg`，签名证书 Subject 仅保留孤立单字段 `Country: AR`（缺乏常规 `CN/O/OU` 等完整身份字段）。
* **Android 16 适配与零无障碍权限组合**：
  * 样本适配 `targetSdk=36`（旧档案核验字段显示面向 Android 16 运行），彻底放弃 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN` 与 VPN 服务权限（`a11y=0`、`admin=0`、`vpn=0`）。
  * `AndroidManifest.xml` 实测声明 19 项权限，精准命中 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_PHONE_STATE`、`POST_NOTIFICATIONS`、`DUMP` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 MalwareBazaar 2026 年在野实样静态与真机实测剖析；关联父级事件见同目录 `[事件] MoqHao物流短信木马弹出虚假防垃圾短信提示诱导设为默认短信应用拦截验证码案.md`）
* **真实下载样本**：
  * SHA-256：`238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3`（原始文件名 `sagawa.apk`；ZIP 归档 SHA-256：`36ceddada26f61b9de739a96a1de9d070b9c40252d1f075fd02f307ca40e5256`）
  * 样本总库归档：[MoqHao_238eeea51b2d...zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/MoqHao_238eeea51b2d_238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3.zip) / [MoqHao_238eeea51b2d53ff.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/MoqHao_238eeea51b2d53ff.apk)
  * Corpus 归档：[238eeea51b2d53ff...apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/238eeea51b2d53ff/238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3.apk)
