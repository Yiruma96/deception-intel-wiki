# [sample] Android Google Service 仿冒安装器：缺失 V1 签名与 Bangcle 加固的免无障碍侧载木马案

* **攻击类型**：高危权限诱导 · 仿冒 Google 系统组件侧载投递（Zero-A11y Dropper）、Bangcle 商业加固隐藏 DEX 与多维敏感权限申请
* **活跃时间与地区**：2026-11-17 首次捕获（MalwareBazaar 2026 实时样本池，与同日姐妹换皮样本 `WEDDING INVITATION`（`ee178473`）同源构建）；具体地理受害地区原文未披露；APK 体积 6,674,170 字节（232 条目，外层 `dex_count=0`）
* **涉事软件与样本**：伪装应用显示名 `Google Service`（资源写入仿官方保护键名 `GOOGLE_PLAY_SERVICES_VERSION_PROTECTION`），原始交付文件名 `6005e15691180153620c40994aebe73e.apk`；包名 `com.google.installer`（`targetSdk=31`，Android 12）；签名证书未提取到常规 V1 签名文件（`cert_files` 为空）；恶意家族 `FakeGoogleService-Dropper`；商业加固壳特征为 `assets/libSecShell*.so`（6 个 `.so`）与 `assets/bangcle/apk.bangbang-v1.pro.so`（Bangcle 加固）；原始档案记录声明 39 项零无障碍权限（涵盖存储、通话接管、录音与安装包权限，未声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN` 或 VPN），本地二进制抽检已直接核验 `SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES` 与 `READ_CONTACTS`；APK 实体 SHA-256 `e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3`，原始加密归档 ZIP SHA-256 `c6f7f136babbc543f23f0218d254914f363d586df93b68992a5765b712bfa87f`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FakeGoogleService-Dropper_e01da32b9a20430e.apk` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/FakeGoogleService-Dropper_e01da32b9a20_e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3.zip`（另归档于 `诱骗类调研wiki/corpus/samples/unpacked/e01da32b9a20430e/e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3.apk` 与 `诱骗类调研wiki/corpus/samples/raw/e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Google 系统组件投递与双主题换皮

* **行为序列与强迫交互**：
  1. 攻击者在 2026-11-17 同日使用同一套免无障碍 39 权限构建器产出两份双主题换皮样本：一份面向个人社交群发场景包装为 `WEDDING INVITATION`（`ee178473`），而本样本则面向系统报错与更新诱导场景，将应用包名设为 `com.google.installer`、显示名设为 `Google Service`。
  2. 样本缺失常规 V1 签名证书文件，同时在资源中刻意写入仿冒 Google 官方的保护键名 `GOOGLE_PLAY_SERVICES_VERSION_PROTECTION`，借由系统级安装器身份建立可信度并规避基础包名核验。
* **真实诱骗原话 / 界面文案**：

> **【应用伪装标识与资源键名（静态元数据）】**
> * `"Google Service"`（直译：「谷歌服务」——应用桌面显示名）
> * `"GOOGLE_PLAY_SERVICES_VERSION_PROTECTION"`（资源内仿冒谷歌官方服务保护标识键名）

#### 阶段 2：免无障碍高危授权与侧载释放边界

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中完全不声明 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、设备管理器或 VPN 权限，属于典型免无障碍侧载投递器（Dropper）。
  2. 本地二进制清单抽检直接命中 `SYSTEM_ALERT_WINDOW`（悬浮窗）、`REQUEST_INSTALL_PACKAGES`（请求安装未知应用）与 `READ_CONTACTS`（读取联系人），历史解析记录亦标注其包含全盘存储、通话接管与录音等权限，具备在诱导用户放行“允许安装未知应用”后静默安装二阶段载荷以及实施通信窃密的权限基础。
  3. 由于样本外层采用 Bangcle 商业加固壳隐藏了真实 DEX 字节码（外层 `dex_count=0`，壳组件位于 `assets/libSecShell*.so` 与 `assets/bangcle/apk.bangbang-v1.pro.so`），壳内运行期的具体弹窗交互话术、放行引导步骤与二阶段载荷释放行为在未脱壳前静态不可验证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术（因 Bangcle 加固导致 DEX 静态不可达，未提取到明文弹窗文本）。

---

### 真实样本静态逆向与代码对抗特征

* **Bangcle 商业加固与无 DEX 壳结构**：APK 实测 6,674,170 字节、包含 232 个 ZIP 条目，外层 `dex_count=0`，未见明文 `classes.dex`；`so` 文件枚举直接检出 6 个 `assets/libSecShell*.so` 以及 `assets/bangcle/apk.bangbang-v1.pro.so`，属于典型的 Bangcle 加固形态。
* **证书异常与权限核验边界**：包内未提取到常规 V1 签名证书文件（`cert_files` 为空）；`AndroidManifest.xml` 静态明确检出 `SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`READ_CONTACTS` 且无任何无障碍声明（注：原始记录提到的 39 项通话录音等明细因底层 `manifest_permissions` 数组末尾被截断，暂无法在静态侧逐条全量复核）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部网页报告（本案源自 MalwareBazaar 2026-11-17 样本捕获与本地静态取证分析）。
* **真实下载样本**：
  * 样本总库路径（APK）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FakeGoogleService-Dropper_e01da32b9a20430e.apk`
  * 样本总库路径（加密归档，密码 `infected`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/FakeGoogleService-Dropper_e01da32b9a20_e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3.zip`
  * 本地解包与归档直达：[e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e01da32b9a20430e/e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3.apk) · [e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3.zip)
  * APK 实体 SHA-256：`e01da32b9a20430e5f95512775b1feb7a3e056db1692e281719d0213d5c483a3`（原始 ZIP 归档 SHA-256：`c6f7f136babbc543f23f0218d254914f363d586df93b68992a5765b712bfa87f`）
