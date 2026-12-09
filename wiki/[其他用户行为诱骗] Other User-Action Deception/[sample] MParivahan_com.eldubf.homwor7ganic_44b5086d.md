# [sample] MParivahan_com.eldubf.homwor7ganic_44b5086d（印度假 mParivahan 交通应用投递器：形近词 `MParivan.apk` 与桌面名 `Completedness` 割裂、ZIP 伪加密与原生壳 `libsubungual.so` 剖析）

* **攻击类型**：其他用户行为诱骗（Android 政务交通应用形近词仿冒侧载与高对抗原生加壳一阶段投递器） · 借助与印度官方交通服务应用 `mParivahan` 形近的投递文件名 `MParivan.apk` 诱导车主侧载，安装后桌面改用冷僻英文词 `Completedness` 隐匿存在，并结合 ZIP 通用位标志伪加密、传感器环境检测及双架构原生加载库 `libsubungual.so` 遮蔽 `11.4 MB` 内嵌加密载荷 `assets/Bhq0m`，经由应用枚举与保活后诱导放行 `REQUEST_INSTALL_PACKAGES` 落地二阶段银行木马
* **活跃时间与地区**：`2026-05-19` 构建批次（版本号 `v15.0.11--26.5.19`），`2026-05-27 12:24:52 UTC` 签发自签名证书，`2026-06-17 13:03:17` 首次在野捕获 · 面向印度机动车车主（仿冒印度官方交通与电子罚单平台 `mParivahan`） · APK 体积 `12,472,801` 字节（极简 `7` 个 ZIP 条目，其中 `assets/Bhq0m` 占 `11,969,392` 字节）；原归档档案未披露具体感染人数与涉案金额
* **涉事软件与样本**：
  * **外部投递文件名与桌面显示名**：投递安装包名 `MParivan.apk`（形近拼写仿冒印度交通部官方应用 `mParivahan`，少拼字母 `h` 与 `a`）；安装后桌面实际显示名 `Completedness`；版本号 `v15.0.11--26.5.19`
  * **包名与组件类**：`com.eldubf.homwor7ganic`（`minSdk=26` / `targetSdk=28`）；入口 `Application` 类 `Analyst.Goulds`；启动 Activity `com.eldubf.homwor7ganic.ClowringActivity`；其余组件包括 `OscillationActivity`、`WaisService`、`IsaccoReceiver`、`MowingsReceiver`、`ChamberReceiver` 及 `FirebaseInstanceIdReceiver`（`classes.dex` 另含 `Analyst.Qi6d` 与 `Analyst.V7Ga`）
  * **签名证书**：APK Signature Scheme v2 自签名证书，单字段随机 11 位字母主体 `CN=HPLaPyqtAZF`（SHA-256 前缀 `5D:7F:D1:CA:D4:AD:3B:EB...`，签发时间 `2026-05-27 12:24:52 UTC`，有效期至 `2036-05-24 12:24:52 UTC`）
  * **恶意家族与分类**：`mParivahan Dropper`（MalwareBazaar 归入 BankBot / 印度交通钓鱼投递家族）
  * **原生壳与加密载荷体**：`lib/arm64-v8a/libsubungual.so`（`268,872` 字节）与 `lib/armeabi-v7a/libsubungual.so`（`147,300` 字节）；`assets/Bhq0m`（`11,969,392` 字节高熵加密二阶段载荷数据）
  * **声明权限（`AndroidManifest.xml` 实测 11 项）**：`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`QUERY_ALL_PACKAGES`、`POST_NOTIFICATIONS`、`FOREGROUND_SERVICE`、`RECEIVE_BOOT_COMPLETED`、`INTERNET`、`ACCESS_NETWORK_STATE`、`WAKE_LOCK`、`com.google.android.c2dm.permission.RECEIVE`、`com.google.android.c2dm.permission.SEND`（零无障碍、零设备管理器、零短信/通话权限）
  * **SHA-256**：`44b5086d35b879afb9278392c230cdd0d16ac9b830cd44e75ece6ccf0fd4952c`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/mParivahan_Dropper_44b5086d35b8_44b5086d35b879afb9278392c230cdd0d16ac9b830cd44e75ece6ccf0fd4952c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/mParivahan_Dropper_44b5086d35b879af.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：形近词 `MParivan.apk` 交通违章催缴投递与装后 `Completedness` 易名迷惑

* **行为序列与强迫交互**：
  1. 攻击者针对印度官方交通服务与电子罚单查询应用 `mParivahan`，通过 WhatsApp 或短信发送交通违章催缴通知，诱导机动车车主下载拼写相近的假冒安装包 `MParivan.apk`（`12.47 MB`，版本号 `v15.0.11--26.5.19` 仿造高版本成熟客户端）。
  2. 整个 APK 采用商业化随机词典自动化打包模板生成，外部下载文件名与安装后的系统应用名称彻底割裂：`AndroidManifest.xml` 将桌面显示名设为毫无关联的冷僻英文词 `Completedness`（意为“完成度”），致使受害者安装完毕后难以在应用列表中识别并卸载伪装软件。
  3. 同时，清单仅申请包含网络、通知、应用查询、忽略电池优化和安装未知应用在内的精简权限集，刻意回避在安装前直接暴露 `AccessibilityService` 或 `READ_SMS` 等强敏感权限声明。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原档分析记录显示该投递器针对印度官方交通应用 **mParivahan**，以 WhatsApp 或短信交通违章催缴话术诱导车主下载形近词安装包 `MParivan.apk`；本地落盘 APK 内已将桌面显示名称替换为随机词汇 `"Completedness"`，未固化明文社工界面文本。

#### 阶段 2：传感器环境检测与原生壳 `libsubungual.so` 内存解密释放载荷

* **行为序列与强迫交互**：
  1. 受害者点击桌面图标 `Completedness` 启动入口组件 `ClowringActivity`（由 `Application` 子类 `Analyst.Goulds` 接管初始化），此时极其轻薄的明文 `classes.dex`（仅 `2,144` 字节）先通过 `Analyst.V7Ga` 注册 `SensorEventListener` 读取设备物理传感器状态（`onSensorChanged`），用于对抗缺乏真实传感器的自动化沙箱环境。
  2. 随后引导桩调用 `System.loadLibrary("subungual")` 加载唯一自定义原生动态库 `libsubungual.so`（提供 `arm64-v8a` 与 `armeabi-v7a` 双架构），在原生 C/C++ 层解密体积高达 `11,969,392` 字节的内置高熵数据文件 `assets/Bhq0m`，在内存或私有目录中还原并激活真正的二阶段恶意代码逻辑（静态阶段无明文 HTML 或行为钩子暴露）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（原生壳脱壳过程在后台静默完成）。

#### 阶段 3：目标金融 App 枚举、保活诱导与二阶段未知来源安装放行

* **行为序列与强迫交互**：
  1. 结合 Manifest 声明的权限结构与原档案对其投递链路的剖析，二阶段载荷激活后利用 `QUERY_ALL_PACKAGES` 枚举受害者手机上已安装的印度主流网银与 UPI 支付客户端，同时请求 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（忽略电池优化）与 `POST_NOTIFICATIONS`（通知权限）确保持久唤醒与消息触达。
  2. 随后借助 `REQUEST_INSTALL_PACKAGES` 权限，以「更新验证服务」或「加载电子罚单组件」为由弹出系统安装未知应用引导框，诱导受害者放行并部署具备完整拦截权限的二阶段银行木马（`BankBot` / 短信 OTP 转发组件）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原档分析记录指出，脱壳后的二阶段投递流程以「更新验证服务 / 加载电子罚单组件」为名，借 `REQUEST_INSTALL_PACKAGES` 诱导受害者放行未知来源应用安装。

#### 阶段 4：二阶段假罚单缴费密码框收割银行卡/UPI 凭据与 OTP 盗刷

* **行为序列与强迫交互**：
  1. 依据原档案对完整攻击链的还原，二阶段落地界面会继续模拟交通违章查询与罚单缴纳页面，诱导车主录入银行卡号、CVV、有效期以及网银密码或 UPI PIN 码以完成小额缴款。
  2. 配合二阶段木马组件的后台短信拦截与转发能力截获银行动态 OTP 验证码，攻击者随即完成受害者账户资金盗刷（注：本样本静态层受 `libsubungual.so` 与加密 `assets/Bhq0m` 遮蔽，阶段 3–4 交互界面需经动态运行解密后方可在页面层完整观测）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段逐字台词（相关缴费密码框及社工表单封装于原生加密资源 `assets/Bhq0m` 内，静态明文层不可见）。

---

### 真实样本静态逆向与代码对抗特征

* **极简 7 条目结构与 `ZIP gpbf=0x1` 伪加密抗分析手法**：
  * 样本 APK 总大小 `12,472,801` 字节，全包竟然仅包含 `7` 个 ZIP 条目，其中核心体积完全集中于单个二进制资源 `assets/Bhq0m`（`11,969,392` 字节，首 32 字节为高熵密文 `8a678e1249abc327...`）。
  * 更具对抗性的是，`AndroidManifest.xml`（`5,824` 字节）与 `resources.arsc`（`572` 字节）在 ZIP 头部刻意置位了通用位标志加密位 `flag=0x1`（`compress_type=0` 未压缩），导致标准解压库误判为加密条目而拒绝对其解析；但直接读取偏移处原始存储字节仍可辨识标准二进制 XML 魔数 `03 00 08 00` 与资源表魔数 `02 00 0c 00`，证实该手法属于典型 **ZIP 伪加密** 对抗。
* **极薄明文 `classes.dex` 引导桩实证**：
  * `classes.dex` 体积仅 `2,144` 字节（SHA-256：`8fbb9af38d055c645ceb7ec99a8af0b6a70e5457c3daf7769d3c07003a46c760`，Dex `035`），全部字符串不足 30 条，仅承担原生库加载与传感器检测职责：
```text
# classes.dex 完整类与关键符号实测（2,144 字节）：
LAnalyst/Goulds; (extends Application)
LAnalyst/Qi6d;
LAnalyst/V7Ga;   (implements android/hardware/SensorEventListener -> onSensorChanged)
Lcom/eldubf/homwor7ganic/ClowringActivity;
Lcom/eldubf/homwor7ganic/{OscillationActivity, WaisService, ChamberReceiver, IsaccoReceiver, MowingsReceiver};
System.loadLibrary("subungual")   // 对应 lib/arm64-v8a/libsubungual.so (268,872 B) 与 armeabi-v7a (147,300 B)
```
* **自动化加壳工厂生僻词典命名与签发时间锚点**：
  * 对伪加密解密后的 `AndroidManifest.xml` 字符串池（共 `60` 项）及 APK Signing Block v2（`APK Sig Block 42`）字节核验，清晰还原该 2026 年商业化 Android Crypting 流水线自动生成的无关联生僻词标识：
```text
package: com.eldubf.homwor7ganic  |  versionName: v15.0.11--26.5.19  |  app_name: Completedness
Signer CN: HPLaPyqtAZF  |  Validity: 2026-05-27 12:24:52 UTC -> 2036-05-24 12:24:52 UTC
Native stub: libsubungual.so (subungual = “甲下的”)  |  Encrypted payload asset: assets/Bhq0m
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘 APK 伪加密清单、引导 DEX 与签名块实测逆向整理）。
* **真实下载样本**：
  * **来源池**：`local_verified_archive` / MalwareBazaar（首次捕获日期 `2026-06-17 13:03:17`，原始投递名 `MParivan.apk`）
  * **SHA-256**：`44b5086d35b879afb9278392c230cdd0d16ac9b830cd44e75ece6ccf0fd4952c`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/mParivahan_Dropper_44b5086d35b8_44b5086d35b879afb9278392c230cdd0d16ac9b830cd44e75ece6ccf0fd4952c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/mParivahan_Dropper_44b5086d35b879af.apk`
  * **关联本地历史归档路径**：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\44b5086d35b879af\44b5086d35b879afb9278392c230cdd0d16ac9b830cd44e75ece6ccf0fd4952c.apk`；`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\44b5086d35b879af\44b5086d35b879afb9278392c230cdd0d16ac9b830cd44e75ece6ccf0fd4952c.zip`（归档解压密码 `infected`）
