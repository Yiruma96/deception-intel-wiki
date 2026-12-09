# [sample] Android_Crocodilus_2025TripleB64Attach_01787821（2025 Android 15 Crocodilus 反射加载实样：字符串反转与三重 Base64 劫持 `Application.attach`）

* **攻击类型**：其他用户行为诱骗 · Android 15 新型加密银行与加密资产木马（`Allegro Kupony` / `Chrome` 字符串伪装 + 字符串反转与三重 Base64 反射劫持 `Application.attach` + 全加密二阶段 DEX/SO 容器投递）
* **活跃时间与地区**：2025 年样本（面向 Android 15 / `targetSdk=35`，MalwareBazaar 2022–2026 收录，本机静态逆向分析）· 字符池含波兰电商诱饵 `Allegro Kupony` 及土耳其语异常文本 `Başlatılamadı`，具体受害规模与涉案金额未在单包档案中披露
* **涉事软件与样本**：伪装候选标识 `Allegro Kupony`、`Chrome`（出现于 `AndroidManifest.xml` 字符串池；包名 `shore.footprint`，`targetSdk=35`）；恶意家族 `Crocodilus`；一阶段外壳 `Application` 类 `ilie.dbbn.qhhk.Rkkn`（加载器 `RwdlEufb.m_npas`）；无障碍服务类 `shore.footprint.OBJAnztPYPZuC.YhnePlDEattFSD`（无 `android:label` 与 `android:description`）；加密二阶段载荷 `assets/encroc1.dex`、`assets/encroc2.dex`、`assets/encroc3.enc`–`encroc6.enc`、`assets/tcp.json`、`assets/lib1.so`–`lib10.so`；构建器时间戳签名证书 `CN=App1747820286, OU=CR1, O=CR2, C=GB`；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`CAMERA`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（声明 26 项权限）；SHA-256 `0178782131396a7fe379de4a244a6bc7896646fdbf824fcb8cb815efe1ac2d81`（本地样本总库路径：[Crocodilus_0178782131396a7f.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Crocodilus_0178782131396a7f.apk)）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：自动化构建器签发与品牌诱饵资源装配

* **行为序列与强迫交互**：
  1. 样本使用 Crocodilus 家族自动化构建器生成时间戳证书（`CN=App1747820286, OU=CR1, O=CR2, C=GB`），并将全部包名、组件类名混淆为随机大小写字符（如 `shore.footprint`、`OBJAnztPYPZuC.YhnePlDEattFSD`、`AcpBBjNZp.QQKxixqvxjGpl`、`qIJmDWDwffiQDR.*`）。
  2. `AndroidManifest.xml` 字符串池中埋入波兰电商优惠券品牌 `Allegro Kupony` 与浏览器品牌 `Chrome` 字样（主应用标签通过资源引用绑定），并声明目标 SDK 为 `35`（Android 15）及 26 项系统高危权限。
  3. 资源目录 `assets/` 内置大量 PNG 图片资产（如 `aphzy.png`、`cvbhavwaz.png`）与占位测试 JSON（`fgousc.json`、`wonltxneg.json`，仅含 `User55`、`user14@example.com` 等干扰数据），掩护真正的加密载荷文件。
* **真实诱骗原话 / 界面文案**：

> **【Manifest 字符串池疑似仿冒品牌标识（二进制 AXML 资源引用未全量展开）】**
> * `"Allegro Kupony"`（Allegro 优惠券）
> * `"Chrome"`（Chrome 浏览器）

#### 阶段 2：冷启动反射劫持 `Application.attach` 解密二阶段载荷

* **行为序列与强迫交互**：
  1. 进程启动时，一阶段壳 `Application` 类 `ilie.dbbn.qhhk.Rkkn.attachBaseContext(Context)` 立即调用加载器 `RwdlEufb.m_npas`；若解密或加载失败，直接抛出硬编码土耳其语异常 `RuntimeException("Başlatılamadı")` 终止运行，无任何降级逻辑。
  2. 加载器通过 `RwdlEufb.m_jhew` 对硬编码隐藏类名执行「字符串反转 + 连续三次 Base64 解码」，再交由 `OqxkAell.m_urbs` 与 `Class.forName` 定位隐藏 `Application` 类。
  3. 随后依次调用 `UmhsNnxu.m_dkdz` 反射实例化隐藏 `Application`、`ZbksSfht.m_fzdk` 获取 `Application.class.getDeclaredMethod("attach", Context.class)` 并强行 `setAccessible(true)`，最终通过 `FfvkEkaf.m_hxyx`（`Method.invoke`）将宿主 `Context` 移交至解密后的二阶段载荷。
* **真实诱骗原话 / 界面文案**：

> **【加载器失败异常硬编码消息（`ilie.dbbn.qhhk.Rkkn.attachBaseContext`，不呈现于正常引导 UI）】**
> * `"Başlatılamadı"`（无法启动）

#### 阶段 3：隐匿引导界面投递与无标签无障碍服务授权

* **行为序列与强迫交互**：
  1. 所有无障碍诱导页面、跳转 `ACCESSIBILITY_SETTINGS` 指令及拒权循环逻辑均不在明文 `classes.dex`（133 KB）中呈现，而是整体封装于加密的 `assets/encroc1.dex`、`encroc2.dex`、`encroc3-6.enc`、`tcp.json` 与 `lib1-10.so` 二阶段载荷中，在运行期解密接管后展示给受害者。
  2. 在系统无障碍服务列表中，Manifest 声明的无障碍服务 `shore.footprint.OBJAnztPYPZuC.YhnePlDEattFSD` 刻意未声明 `android:label` 与 `android:description`，导致系统设置页中不显示任何功能用途说明。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（引导 UI 与诱导文案全部位于加密二阶段载荷 `encroc*` / `lib*.so` 中，静态不可见）。

#### 阶段 4：高权限无障碍接管、设备管理锁定与银行/资产窃密

* **行为序列与强迫交互**：
  1. Manifest 为 `shore.footprint.OBJAnztPYPZuC.YhnePlDEattFSD` 同时配置了 `canRetrieveWindowContent="true"` 与 `canPerformGestures="true"`（全局通配监听，未声明 `isAccessibilityTool`），使其在获权后既可读取全屏幕内容、也可模拟手势自点击。
  2. 样本同时声明设备管理员权限（`BIND_DEVICE_ADMIN`）、应用列表读取（`QUERY_ALL_PACKAGES`）、短信收发（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）、通讯录、通话、摄像头及电池优化豁免权限，在二阶段载荷接管后执行银行/加密货币覆盖层投递、助记词窃取与持久化驻留（对应无障碍服务及配套 `com.gear.rottingService`、`com.yams.startupReceiver`、`com.epidermal.monitorReceiver` 等实现类全部位于加密二阶段 DEX 中）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（具体覆写页面与勒索/倒计时恐吓文案位于加密载荷内）。

---

### 真实样本静态逆向与代码对抗特征

* **纯壳结构与伪装后缀加密资产**：
  * APK 总体积 `2,154,045` 字节，明文 `classes.dex` 仅约 `133 KB`，且全 DEX 检索 `accessibility`、`ACTION_ACCESSIBILITY_SETTINGS`、`ACTION_APPLICATION_DETAILS_SETTINGS` 与 `isAccessibilityTool` 均零命中。
  * Manifest 声明的无障碍服务 `shore.footprint.OBJAnztPYPZuC.YhnePlDEattFSD`、Launcher 候选（`shore.footprint.iYTwXeouzOft` / `ZgZCALSGy`）、`com.gear.rottingService`、`com.yams.startupReceiver`、`com.epidermal.monitorReceiver` 在明文 DEX 中均无实现。
  * `assets/encroc1.dex` 与 `encroc2.dex` 文件头均为随机字节（非 `dex\n035` 魔数），`assets/lib1.so`–`lib10.so` 文件头均非 ELF 魔数（`7F 45 4C 46`），`assets/encroc3-6.enc` 与 `assets/tcp.json` 均为高熵密文。
* **字符串反转 + 三重 Base64 反射劫持链**：
  * `ilie.dbbn.qhhk.Rkkn#attachBaseContext` → `ilie.dbbn.qhhk.RwdlEufb#m_npas` → `RwdlEufb#m_jhew`（字符串反转 + 连续三次 Base64 解码）→ `ilie.dbbn.huzw.OqxkAell#m_urbs` → `UmhsNnxu#m_dkdz` → `ZbksSfht#m_fzdk`（反射 `Application.attach(Context)` + `setAccessible(true)`）→ `FfvkEkaf#m_hxyx`（`Method.invoke`）。
* **签名证书家族指纹**：签名主体为 `CN=App1747820286, OU=CR1, O=CR2, C=GB`，与 Crocodilus 家族同期自动构建器生成样本共享 `OU=CR1, O=CR2, C=GB` 模板结构。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为基于 MalwareBazaar 2022–2026 收录样本的本地单包实测逆向归档）
* **真实下载样本**：
  * `Crocodilus` APK（SHA-256：`0178782131396a7fe379de4a244a6bc7896646fdbf824fcb8cb815efe1ac2d81`）：
    * 样本总库归档：[Crocodilus_0178782131396a7f.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Crocodilus_0178782131396a7f.apk)
    * 原始样本文件：[Crocodilus__0178782131.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Crocodilus__0178782131.apk)
    * 本地静态审计档案：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Crocodilus__0178782131/静态审计报告.md)
