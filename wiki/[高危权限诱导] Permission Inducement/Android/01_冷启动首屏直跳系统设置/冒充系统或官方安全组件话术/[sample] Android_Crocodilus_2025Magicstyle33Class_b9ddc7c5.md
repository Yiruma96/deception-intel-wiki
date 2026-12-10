# [sample] Android 15 Crocodilus 极简 33 类加密投放壳「Magicstyle」（AES 解密 `encroc*.enc` 与十余随机别名）案

* **攻击类型**：高危权限诱导 · Android 15（`targetSdk=35`）极简加密投放壳、AES 动态解密二阶段载荷、多随机别名混淆与无障碍服务滥用
* **活跃时间与地区**：2025 年归档（`MalwareBazaar_2022_2026` 样本池） · 土耳其语运营特征（明文外壳 DEX 内置土耳其语 Telegram 调试回传日志） · 安装包体积 `1,883,155` 字节（外层 3 个未加壳 DEX 共 `132,520` 字节，仅含 `33` 个随机命名外壳类；二阶段载荷加密藏于 `assets/encroc1-3.enc`）
* **涉事软件与样本**：
  * **伪装应用名 / 包名**：`Magicstyle` / `baggage.stream.gonad`（`targetSdkVersion=35`）
  * **伪装无障碍服务名 / 服务类**：`Magicstyle Service` / `baggage.stream.gonad.tdbuiNelea.xappKOWtA`
  * **签名证书**：团伙模板证书（`Common Name: App1748349182, Organizational Unit: CR1, Organization: CR2, Country: GB`）
  * **恶意家族**：`Crocodilus`
  * **内部调试外传通道**：`com.nirvana.dropper.util.TG.send`（输出土耳其语状态日志）
  * **声明高危权限（Manifest 实测 31 项权限，初筛核心权限口径 26 项）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_DELETE_PACKAGES`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`CAMERA`
  * **样本 SHA-256**：`b9ddc7c5f9adbf012494ab258acd80ab35311b52e3b28f2a78a1d8dad75ab259`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Crocodilus_b9ddc7c5f9adbf01.apk`；原始压缩包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Crocodilus_b9ddc7c5f9ad_b9ddc7c5f9adbf012494ab258acd80ab35311b52e3b28f2a78a1d8dad75ab259.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以「Magicstyle」美化风格类身份与多随机别名混淆诱导安装

* **行为序列与强迫交互**：
  1. 样本以 `Magicstyle` 作为桌面显示名（包名 `baggage.stream.gonad` 与名称毫无语义关联），伪装为风格/美化类工具应用诱导用户下载安装。
  2. 为规避静态检测与桌面定位，样本在 `AndroidManifest.xml` 中注册了十余个随机英文词组拼接的 `activity` 与 `activity-alias`（如 `baggage.stream.gonad.bLKJUcuMiLMbuN.EgRjNorhkhvLN`、`baggage.stream.gonad.HoyoVHrILE.HyGChkfdoIVnT`、`baggage.stream.gonad.TrumpTayyip` 等），同时在 `assets/` 目录填充大量 1024 字节空噪 `.png`、`.mp3`、随机 `.json` 以及文件头非 `dex\n` 魔数的伪造诱饵文件 `encroc1.dex`、`encroc2.dex`。
* **真实诱骗原话 / 界面文案**：

> **【应用桌面与系统列表显示名称（`AndroidManifest.xml`）】**
> * 应用名称：`"Magicstyle"`
> * 无障碍服务名称：`"Magicstyle Service"`（`res/xml` 配置中未设置 `android:description` 描述字段）

#### 阶段 2：冷启动 Application 级联解密 `assets/encroc*.enc` 载入二阶段载荷

* **行为序列与强迫交互**：
  1. 样本外层 DEX 仅包含 33 个随机英文词组命名的外壳类（如 `kitematter.casingmuck.*`、`mlbpdnmi.synthesisvelvet.*`、`partyflaring.womanlessatypical.*`），完全不含 `baggage.stream.gonad.*` 业务实现以及任何 `ACTION_ACCESSIBILITY_SETTINGS` 或引导提示字符串。
  2. 冷启动瞬间，Manifest 指定的 `Application` 类 `mlbpdnmi.synthesisvelvet.tampercertainly.Scrubberearplugs` 在 `attachBaseContext()`（调用 `ensnaredandy`）与 `onCreate()`（调用 `footereject`）中自动启动解密链路：经 `Edgingraging.cheesyimmovable()` → `Hunterrefurnish.backstabretool()` 读取 `assets/encroc1.enc`、`encroc2.enc`、`encroc3.enc` 进行 AES 解密，并移交 `Refiningrepacking.bobblecommerce` 动态加载二阶段 DEX。
  3. 在真机/模拟器动态实采中，应用未在系统应用抽屉暴露可见启动图标，探针直接切入混淆 Activity（`KFCTREgivzR`、`LaZGKudaf.vbOEuaVEYn`、`YZGzqExRMM.xEeCsbrbBnIyI`）时界面亦保持桌面抽屉未渲染，印证其真实引导页面与交互文案均藏于需前置变换解锁的二阶段加密载荷中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段用户界面具体话术（明文外壳层仅在内部调试日志中输出土耳其语初始化与解密状态，二阶段加密载荷内的界面引导文案静态不可见）。

![阶段 2 实景（本机实拍）：Crocodilus（Magicstyle）真机运行实采画面，桌面应用抽屉未显示目标图标，直接跳转混淆 Activity（KFCTREgivzR 等）仍无界面渲染](../../../../assets/samples/android/b9ddc7c5f9ad_utg_storyboard.png)

#### 阶段 3：诱导跳转系统无障碍列表、跨窗催权与请求后台常驻豁免

* **行为序列与强迫交互**：
  1. 二阶段载荷完成加载后，将用户引导至系统 `ACCESSIBILITY_SETTINGS` 列表页开启 `Magicstyle Service`。该服务在 `AndroidManifest.xml` 中静态声明了 `canRetrieveWindowContent="true"` 与 `canPerformGestures="true"` 的全屏读取和手势注入能力，且全局通配监听所有应用窗口（未限定 `packageNames`），同时刻意省略 `android:description` 以隐藏权限风险说明。
  2. 结合 Manifest 声明的 `SYSTEM_ALERT_WINDOW` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 权限，该家族在跳转系统无障碍列表前后会并发叠加跨窗通知横幅或悬浮指引遮罩，并诱导用户放行「始终在后台运行」（电池优化豁免）权限，以防止后续木马驻留被系统清理。
* **真实诱骗原话 / 界面文案**：原文未披露本样本二阶段解密后的具体界面文字（因载荷加密未还原，仅静态确认系统无障碍列表项名称为 `"Magicstyle Service"`）。

![阶段 3 实景（同机制系统界面参照）：系统无障碍列表页顶部叠加「Update / Attention required」跨窗通知横幅，前景弹出「Let app always run in background?」后台常驻授权确认框](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：获权后防撤权驻留与窃密收割

* **行为序列与强迫交互**：
  1. 一旦用户开启 `Magicstyle Service`，二阶段加载的无障碍服务实现类 `baggage.stream.gonad.tdbuiNelea.xappKOWtA` 即获得屏幕内容读取与全局手势代点权限。
  2. 配合 Manifest 中声明的 `BIND_DEVICE_ADMIN`（含 `DEVICE_ADMIN_ENABLED`/`DISABLED` 广播接收器）、`REQUEST_DELETE_PACKAGES`、`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`CAMERA` 与 `QUERY_ALL_PACKAGES`，样本可实施防卸载/防撤权持久化对抗，并执行短信窃取、通讯录收集及金融/助记词界面遮罩劫持（具体远端交互细节受二阶段加密载荷静态边界限制未能直接还原）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **一阶段极简 33 类壳与二阶段加密载荷结构**：
  * **明文/实现脱节**：`AndroidManifest.xml` 完整声明 `application=mlbpdnmi.synthesisvelvet.tampercertainly.Scrubberearplugs`、`service=baggage.stream.gonad.tdbuiNelea.xappKOWtA`（`BIND_ACCESSIBILITY_SERVICE`）及十余个 `baggage.stream.gonad.*` 混淆别名；但外层 3 个 DEX 合计仅 `132,520` 字节、33 个随机命名类，不含任何 `baggage.stream.gonad.*` 真实业务类。
  * **AES 密文布局还原**：`Hunterrefurnish.humoroushuntsman()` 通过 XOR 常量数组还原 Cipher 变换名，读取 `assets/encroc1-3.enc`（头部 `[0,32)`、`key=[32,48)`、`iv=[48,64)`、`expected_len=long@[64,72)`、密文 `[72,EOF)`），并在 `bubblingmoonwalk()` 校验解密长度，实际密文数据前还存在一层前置变换（非 16 字节对齐）。
  * **内部土耳其语调试日志锚点**：`com.nirvana.dropper.util.TG.send` 在 `Scrubberearplugs.attachBaseContext`、`onCreate` 与 `Hunterrefurnish.backstabretool` 处硬编码输出 `"🔧 Uygulama bağlamı başlatılıyor"`（应用上下文初始化中）、`"🚀 Uygulama başlatıldı"`（应用已启动）、`"✅ Şifre çözme başarılı"`（解密成功）。
* **多维度静态诱饵与证书指纹**：
  * `assets/encroc1.dex`（1,024 字节）与 `encroc2.dex`（14,336 字节）均无 `dex\n` 魔数，连同大量 1,024 字节填充 `.png`、`.mp3`、`.json` 构成诱饵噪声。
  * 签名证书携带典型团伙构造指纹：`CN=App1748349182, OU=CR1, O=CR2, C=GB`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalwareBazaar` 在野实样静态逆向与真机实采分析）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar`（`MalwareBazaar_2022_2026` 样本池）
  * 样本 SHA-256：`b9ddc7c5f9adbf012494ab258acd80ab35311b52e3b28f2a78a1d8dad75ab259`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Crocodilus_b9ddc7c5f9adbf01.apk`
  * 本地原始压缩归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Crocodilus_b9ddc7c5f9ad_b9ddc7c5f9adbf012494ab258acd80ab35311b52e3b28f2a78a1d8dad75ab259.zip`
