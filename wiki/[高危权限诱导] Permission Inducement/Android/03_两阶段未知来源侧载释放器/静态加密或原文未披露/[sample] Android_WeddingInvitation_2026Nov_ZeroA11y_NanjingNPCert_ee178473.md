# [sample] Android 婚礼请柬侧载木马「WEDDING INVITATION」（`ee178473`）免无障碍高危权限越界与爱加密加固样本剖析

* **攻击类型**：高危权限诱导 · Android 社交软件（WhatsApp）婚礼请柬主题侧载投递、零无障碍服务声明（`a11y=0`）绕过 Android 13+ 受限设置、全盘存储/录音/通话前台服务越权及爱加密（ijiami）原生壳隐匿
* **活跃时间与地区**：2026-11-17 首次在野捕获（收录于 `MalwareBazaar_Live_2026` 样本池） · 主要面向印度地区 WhatsApp 社交用户分发 · 原始交付文件 `737e2bd3c35a5b3af618b27c50505590.apk`，体积 `7,250,425` 字节，具体受害人规模与涉案金额未在单包样本档案中披露
* **涉事软件与样本**：
  * **伪装应用与包名**：桌面显示名 `WEDDING INVITATION` / 包名 `Gelo.fyu.helli`（`targetSdk=31`）
  * **签名证书**：`Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国`（南京 NP 管理器重打包签名证书，与同日另一起 `com.google.installer`（`e01da32b`）共享同类 39 项权限轮廓与零无障碍架构）
  * **恶意家族**：`WeddingInvitation-SpyNote`（`SpyNote / SpyMax` 同源家族）
  * **加固保护特征**：内置 `assets/ijiami/apk.ijiami-v1.pro.so` 爱加密原生加固壳，解包视图中 `classes.dex` 缺失（`dex_count=0`）
  * **声明权限与高危面**：免无障碍、免设备管理器与免 VPN 架构（`a11y=0`、`admin=0`、`vpn=0`）；原档记录总计声明 39 项权限，本地清单元核验明确命中 `SYSTEM_ALERT_WINDOW`（悬浮窗）、`READ_CONTACTS`（读取联系人）、`RECORD_AUDIO`（录音）、`MANAGE_EXTERNAL_STORAGE`（全盘文件访问），原档另列 `CAMERA`、`FOREGROUND_SERVICE_PHONE_CALL`、`MANAGE_OWN_CALLS` 与 `REQUEST_INSTALL_PACKAGES`（允许安装未知应用）
  * **SHA-256**：`ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682`（ZIP 归档 SHA-256：`5a2a577f991e286da6426fe755ae24a72ede4053b8833bd0c058acb18e4eebfa`；本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/WeddingInvitation-SpyNote_ee1784739318_ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/WeddingInvitation-SpyNote_ee17847393183306.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：WhatsApp 电子婚礼请柬社交诱饵分发与侧载投递

* **行为序列与强迫交互**：
  1. 攻击者借助印度地区高频流传的社交场景，通过 WhatsApp 等即时通讯渠道向受害者发送伪装为「电子婚礼请柬」的可执行安装包 `737e2bd3c35a5b3af618b27c50505590.apk`（安装后桌面显示名为 `WEDDING INVITATION`），诱使收件人误以为是婚礼请柬文档而点击安装。
  2. 与常规静态 PDF 或图片请柬不同，该安装包完全放弃声明 `BIND_ACCESSIBILITY_SERVICE`（`a11y=0`），从而规避 Android 13+ 系统「受限设置（Restricted Settings）」对侧载应用开启无障碍服务时的硬性拦截与高危警示。
* **真实诱骗原话 / 界面文案**：

> **【应用伪装名称（APK 清单显示名）】**
> * `"WEDDING INVITATION"`（“婚礼请柬”）

#### 阶段 2：免无障碍越权索取悬浮窗、录音与全盘存储并引导放行「安装未知应用」

* **行为序列与强迫交互**：
  1. 在安装或运行阶段，该「婚礼请柬」应用通过 `AndroidManifest.xml` 集中申请与电子请柬业务完全无关的高敏权限面，包括 `SYSTEM_ALERT_WINDOW`（悬浮窗遮罩）、`MANAGE_EXTERNAL_STORAGE`（全盘文件访问）、`RECORD_AUDIO`（环境与通话录音）、`READ_CONTACTS`（联系人窃取）以及 `REQUEST_INSTALL_PACKAGES`（安装未知应用）。
  2. 当触发 `REQUEST_INSTALL_PACKAGES` 释放机制时，系统拦截并弹出「不允许安装来自此来源的未知应用」警示框，随后引导用户在系统「安装未知应用（Install unknown apps）」页面手动放行 `Allow from this source` 开关，完成二阶段恶意组件的侧载拆盾准备（注：由于样本启用了 `ijiami` 原生加壳且包内缺少明文 `classes.dex`，运行期具体的端内弹窗与二阶段安装交互流在静态层不可直接展开）。
* **真实诱骗原话 / 界面文案**：原文未披露本包在运行期弹出的端内诱导文本（受限于 `assets/ijiami/apk.ijiami-v1.pro.so` 加固壳，内部字符串与 UI 逻辑仅在运行期解密呈现；两阶段释放器在系统侧引导放行「允许来自此来源」的通用流转参见下方参照序列）。

![阶段 2 实景（同机制系统界面参照）：Android 两阶段释放器诱导用户在系统「Install unknown apps」页面手动开启「Allow from this source」并确认安装二阶段应用包的系统交互流转参照（图示前四帧以 Chrome/Crocodilus 系统安装授权流程为参照）](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：后台持久驻留与隐蔽间谍窃密能力边界

* **行为序列与强迫交互**：
  1. 结合原档披露的家族行为与 Manifest 权限轮廓（含 `FOREGROUND_SERVICE_PHONE_CALL`、`MANAGE_OWN_CALLS`、`RECORD_AUDIO`、`READ_CONTACTS` 与 `MANAGE_EXTERNAL_STORAGE`），攻击者可在不依赖无障碍服务的前提下实施后台录音、文件窃密、联系人采集或拉起二阶段 `SpyNote` 远控载荷。
  2. 需要明确说明静态取证边界：由于本实样解包后 `classes.dex` 缺失且存在 `assets/ijiami/apk.ijiami-v1.pro.so` 加固保护，其运行期动态解密出的具体通话录音逻辑、C2 回传协议与界面覆盖层代码均无法在离线静态分析阶段直接验证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **爱加密（ijiami）原生加壳与 DEX 隐匿**：
  * 解包后的 APK 内不存在明文 `classes.dex`（`dex_count=0`），仅存在原生加固组件 `assets/ijiami/apk.ijiami-v1.pro.so`，将全部核心业务与诱骗界面代码隐藏至运行期内存解密阶段，构成典型的静态分析盲区。
* **零无障碍（`a11y=0`）跨国黑产重打包模板**：
  * 样本明确规避 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN` 与 `BIND_VPN_SERVICE` 声明（`a11y=0`、`admin=0`、`vpn=0`），转为依赖社交诱饵名 `WEDDING INVITATION` 叠加高危权限（已核验清单命中 `SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`RECORD_AUDIO`、`MANAGE_EXTERNAL_STORAGE`，原档记录含 `FOREGROUND_SERVICE_PHONE_CALL`、`MANAGE_OWN_CALLS`、`CAMERA`、`REQUEST_INSTALL_PACKAGES` 等共计 39 项权限）直接完成权限越界与二阶段投递。
  * 签名证书主体为南京 NP 管理器重打包签名特征（`CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`），与同日捕获的另一假冒安装器样本 `com.google.installer`（`e01da32b`）呈现完全一致的权限列表与零无障碍架构。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本篇基于 `MalwareBazaar_Live_2026` 样本池在野实样离线逆向取证编写；关联主事件档案见同目录 `[事件] 印度MR_ROBOT与GhostBat交通罚单及婚礼请柬侧载木马.md`）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar`（`MalwareBazaar_Live_2026` 样本池，2026-11-17 收录）
  * 样本 SHA-256：`ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682`（ZIP 归档 SHA-256：`5a2a577f991e286da6426fe755ae24a72ede4053b8833bd0c058acb18e4eebfa`）
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/WeddingInvitation-SpyNote_ee1784739318_ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/WeddingInvitation-SpyNote_ee17847393183306.apk`
  * Corpus 归档路径：[ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ee17847393183306/ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682.apk) · [ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682.zip)
