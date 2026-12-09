# [sample] Crocodilus 银行与加密钱包木马二阶段载荷样本（sizing.catsup.thriving · c59222cc）

* **攻击类型**：Android 银行与加密货币钱包木马 · 二阶段投递包诱导授权无障碍与设备管理器 + 恐吓弹窗促使在正版钱包内展示助记词后无障碍读取明文
* **活跃时间与地区**：2026-12-03 20:37:54（`c59222cc` 样本首次捕获，关联 ThreatFabric 披露的 `Crocodilus` 家族自 2025-05 至 2026-12 演化谱系，同家族前期变体曾仿冒波兰银行 `IKO`） · 具体总感染量与涉案金额未在单包归档中披露
* **涉事软件与样本**：本实样伪装应用名 `Chrome` · 包名 `sizing.catsup.thriving`（`targetSdk=35`，2,054,013 字节） · 同家族对照变体：`nuttiness.pamperer.cosmetics`（显示名 `IKO`，`6d55d90d`）、`baggage.stream.gonad`（显示名 `Magicstyle`，`b9ddc7c5`） · 签名证书：`META-INF/TESTALIA.RSA`（测试签名证书） · 核心权限与组件：无障碍服务 `sizing.catsup.thriving.eWmumTIktlkbl.QcFhDbuhroJFiB`（配置 `res/xml/yngxsft.xml`）、设备管理器 `DeviceAdminReceiver`（配置 `res/xml/device_admin_receiver.xml`，声明 `<force-lock/>`）、`FOREGROUND_SERVICE_MEDIA_PROJECTION`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`BROADCAST_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES` · 内部资源与加载特征：`classes.dex`、`assets/classes1.dex`、`assets/classes2.dex`、`assets/classes1.enc`–`classes3.enc`、`assets/lib1.so`–`lib6.so` 及噪声 JSON 文件（`vagshbyn.json`、`ragcz.json`、`zqcsh.json` 等） · 未在静态清单或未加密字符串中发现明文 C2 域名 · SHA-256：`c59222cc8ef4a068e2a97c97227e43105863a4b2c507d24c88625f853cf74711` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Crocodilus_c59222cc8ef4_c59222cc8ef4a068e2a97c97227e43105863a4b2c507d24c88625f853cf74711.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Crocodilus_c59222cc8ef4a068.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借助假更新落地页与一阶段安装器规避受限设置并伪装为 Chrome

* **行为序列与强迫交互**：
  1. 根据关联的 ThreatFabric 家族拆解记录，受害者先被假更新落地页诱导安装一阶段 Dropper，再由一阶段会话安装器释放二阶段包 `Crocodilus`（本实样对应包名 `sizing.catsup.thriving`，显示名 `Chrome`），借会话安装流程绕过 Android 13–15 的“受限设置”无障碍锁。
  2. 同家族在野变体还曾仿冒波兰 PKO 银行官方应用 `IKO` 或工具类应用 `Magicstyle` 进行定向投放。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：冷启动引导开启全事件无障碍服务并自动激活设备管理器

* **行为序列与强迫交互**：
  1. 应用启动后以 `Chrome`（或仿冒银行 `IKO`）的标签名称诱导受害者在系统设置中授予无障碍服务权限（对应组件 `sizing.catsup.thriving.eWmumTIktlkbl.QcFhDbuhroJFiB`）。
  2. 获取 `canPerformGestures` 手势执行权后，木马自动模拟点击辅助激活 `DeviceAdminReceiver`（`<force-lock/>`）与防卸载保护。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：限时恐吓弹窗诱导在正版加密钱包内主动展示助记词

* **行为序列与强迫交互**：
  1. 针对 MetaMask、Trust Wallet、Phantom 等加密钱包用户对第三方仿冒输入框的警惕心理，`Crocodilus` 不再自行绘制假登录密码框，而是在受害者打开加密钱包时弹出伪造官方系统警告，制造“12 小时内不备份助记词即永久丢失钱包资产访问权”的紧迫恐慌。
  2. 受害者受恐吓后主动在**正版钱包 App 内部**点击“显示助记词”，无须输入任何第三方表单即直接暴露明文助记词。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（伪造钱包助记词备份恐吓弹窗，源自 ThreatFabric 家族拆解归档）】**
> * 警告用户在 12 小时内必须备份其钱包助记词（Seed Phrase），否则将永久失去对钱包的访问权限。

*(注：本条为结合 ThreatFabric 对 `Crocodilus` 家族机制拆解的转述记录；在本地静态解包的 `c59222cc` 清单与未加密 `assets/` 资源层尚未解密 `classes*.enc` 中的动态弹窗文案。)*

#### 阶段 4：无障碍直读助记词、黑屏遮罩控屏与通讯录投毒二次诈骗

* **行为序列与强迫交互**：
  1. 在正版钱包展示 12/24 个助记词的瞬间，木马依托无障碍服务声明的 `android:canRetrieveWindowContent="true"` 与全量事件监听（`0xFFFFFFFF`）直接解析屏幕节点树中的助记词明文并外传。
  2. 随后结合黑屏静音遮罩、设备管理器 `<force-lock/>` 锁屏控制及短信拦截权限清空加密资产与银行账户。
  3. 同时支持向受害者通讯录静默写入伪造“银行官方客服”联系人（Contact List Poisoning），配合后续语音电话实施二次诱骗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **无障碍服务与设备管理器 XML 实证（提取自 `c59222cc` 实样）**：
  * 实样 `AndroidManifest.xml` 同时声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`FOREGROUND_SERVICE_MEDIA_PROJECTION` 以及 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`BROADCAST_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES` 等高危权限。对应 XML 配置如下：
```xml
<!-- res/xml/yngxsft.xml -->
<accessibility-service
    android:accessibilityEventTypes="0xFFFFFFFF"
    android:accessibilityFeedbackType="0x00000001"
    android:notificationTimeout="100"
    android:accessibilityFlags="0x00000010"
    android:canRetrieveWindowContent="true"
    android:canPerformGestures="true" />

<!-- res/xml/device_admin_receiver.xml -->
<device-admin>
  <uses-policies><force-lock/></uses-policies>
</device-admin>
```
* **随机三词包名构建指纹与三代在野模板演进**：
  * 从 2025-05 至 2026-12，家族包名均呈现“随机三英文单词”风格且稳定适配 `targetSdk=35`（Android 15）：
    * `6d55d90d`：包名 `nuttiness.pamperer.cosmetics` / 显示名 `IKO` / 无障碍服务 `...iRhkqgbpsuK.dNCGxurzQUjoF`
    * `b9ddc7c5`：包名 `baggage.stream.gonad` / 显示名 `Magicstyle` / 无障碍服务 `...tdbuiNelea.xappKOWtA`
    * `c59222cc`：包名 `sizing.catsup.thriving` / 显示名 `Chrome` / 无障碍服务 `sizing.catsup.thriving.eWmumTIktlkbl.QcFhDbuhroJFiB`
* **多 DEX + 加密资源 + 批量伪造 JSON 噪声混淆**：
  * `c59222cc` 实样共包含 416 个 APK 条目，无常规覆盖层 HTML 资源，签名证书为测试证书 `META-INF/TESTALIA.RSA`。
  * `assets/` 目录下同时包含多份待动态加载的 DEX/加密块（`classes1.dex`、`classes2.dex`、`classes1.enc`–`classes3.enc`）、6 个原生库（`lib1.so`–`lib6.so`）、伪装证书与媒体文件（`*.crt`、`*.png`、`*.mp3`），以及批量生成的随机用户 JSON 噪声文件（如 `vagshbyn.json`、`ragcz.json`、`zqcsh.json`、`kshbicy.json`、`hjhed.json`、`ucrflbejs.json`）用于稀释静态特征：
```json
// assets/vagshbyn.json
{
    "id": 7764,
    "name": "User42",
    "email": "user38@example.com",
    "active": false
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录、MalwareBazaar / ThreatFabric 关联档案及本地实样静态逆向整理）
* **真实下载样本**：
  * SHA-256：`c59222cc8ef4a068e2a97c97227e43105863a4b2c507d24c88625f853cf74711`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Crocodilus_c59222cc8ef4_c59222cc8ef4a068e2a97c97227e43105863a4b2c507d24c88625f853cf74711.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Crocodilus_c59222cc8ef4a068.apk`
