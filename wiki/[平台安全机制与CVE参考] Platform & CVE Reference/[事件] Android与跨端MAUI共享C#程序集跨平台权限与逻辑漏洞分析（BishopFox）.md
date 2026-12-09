# [事件] Android与跨端MAUI共享C#程序集跨平台权限与逻辑漏洞分析（BishopFox）

* **攻击类型**：跨平台框架攻击面利用 · 共享中间语言（IL）高保真反编译、硬编码凭据提取、`SecureStorage` 权限抽象误配置与跨端逻辑越权
* **活跃时间与地区**：2026 年 9 月 24 日公开披露（Bishop Fox 技术研究报告） · 全球适用（针对所有采用微软 `.NET MAUI` 框架构建 Android、iOS、Windows 与 macOS 应用的企业及第三方客户端） · 演示样本提取出 136 个有效 PE（`.dll`）程序集（136/136 校验通过）
* **涉事软件与样本**：
  * **涉事框架与运行时**：Microsoft `.NET MAUI`（Xamarin.Forms 继任框架）；Android 端基于 **Mono** 运行时及 Mono AOT，iOS 端基于强制 **AOT** 编译
  * **演示剖析对象（文中示例名称）**：`AcmeRemote`（涉及 `AcmeRemote.App.dll`、`AcmeRemote.AcmeNet.dll`、`AcmeRemote.App.AcmeNet.dll`、`ZeroConfTemp.dll` 等共享程序集）
  * **特征组件与容器文件**：`AndroidManifest.xml` 中包含 `Microsoft.Maui`、`Microsoft.Maui.Controls`、`Microsoft.Maui.Graphics` 及 Java Callable Wrapper 命名特征 `crc64<hash>.ClassName`；Android `lib/arm64-v8a/` 中的 `libaot-<AssemblyName>.dll.so`、`libassembly-store.so`、`libassemblies.<abi>.blob.so`（内含 `XALZ` LZ4 压缩封装的 `payload` ELF 节区）；iOS `Payload/<AppName>.app/` 内直接随主程序附带的 `.dll` 文件
  * **跨端核心权限抽象接口**：`SecureStorage.SetAsync()`（分别桥接 Android Keystore 与 iOS Keychain）
  * **提取分析工具**：Bishop Fox 开源工具 `mauidll`、ILSpy（.NET 反编译器）、Frida

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标框架识别与跨平台安装包解包

* **行为序列与强迫交互**：
  1. 攻击者或安全研究人员获取目标跨平台应用（如企业远程控制或金融业务客户端）的 Android APK / App Bundle 或 iOS IPA 安装包。
  2. 对 Android 包执行静态指纹识别：尽管 `AndroidManifest.xml` 为二进制格式，但通过 `strings` 检索仍可直接命中 `Microsoft.Maui`、`Microsoft.Maui.Controls`、`Microsoft.Maui.Graphics` 等字样；同时，.NET for Android 为继承自 Java 类型的 C# 类自动生成的 Java Callable Wrapper 遵循 `crc64<hash>.ClassName` 命名模式，即使清单其余部分经过混淆该指纹依然保留。
  3. 处理 Split-APKs（Android App Bundle）：直接解压基础 APK 时看不到 `lib/` 目录（无原生库与 Mono 运行时），需从对应 ABI 分包 `config.<abi>.apk` 中定位原生库；而在 iOS 端解压 IPA 至 `Payload/<AppName>.app/` 后，可直接找到随主可执行文件并列存放的松散 `.dll` 托管程序集。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术（该报告为针对 `.NET MAUI` 跨平台应用架构与安全边界的渗透测试及逆向分析研究）。

#### 阶段 2：识破 AOT 原生桩伪装并从 `XALZ` 封装提取共享 C# 程序集

* **行为序列与强迫交互**：
  1. 在 Android 的 `lib/arm64-v8a/` 目录中，可见大量名为 `libaot-<AssemblyName>.dll.so` 的文件；直接用 ILSpy 打开会失败，通过 `file` 与 `nm -D` 检查可见其为 `ELF 64-bit LSB shared object, ARM aarch64, stripped`，包含 `mono_aot_file_info` 符号——这是 Mono 为加速冷启动而生成的真实 ARM64 原生 AOT 桩代码，而非托管 `.NET` 程序集。
  2. 真正的共享 C# 托管程序集位于另一组文件（`libassembly-store.so` 或 `libassemblies.<abi>.blob.so`）中，被封装在名为 `payload` 的非标准 ELF 节区内，且每个 `.dll` 字节流外层均带有 `XALZ` 头部并采用 LZ4 块压缩。
  3. 使用 Bishop Fox 开发的自定义提取工具 `./mauidll libassembly-store.so` 计算偏移并解压后，即可批量还原为磁盘上的标准 PE（`MZ` 头）`.NET` DLL 文件（在 `AcmeRemote` 演示中一次性还原 136 个条目，136/136 有效）。随后将其直接拖入 ILSpy 即可完整反编译。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：使用 mauidll 提取后在 ILSpy 中直接打开 .NET MAUI 共享程序集并还原完整 C# 类名、方法与控制流](../assets/report_screenshots/p1_perm/bishopfox-com-ccac57dd93_b2bca558.png)

#### 阶段 3：共享层高保真反编译与五大共性权限/逻辑缺陷定位

* **行为序列与强迫交互**：
  1. **高保真 IL 反编译暴露源码结构**：由于标准发布版依赖 Mono AOT 而非纯 Native AOT，且未开启裁剪（Trimming）与强混淆，反编译后的 C# 代码在 Android 与 iOS 双端均高度保留原始类名、方法名、字符串常量与控制流。
  2. **挖掘共享程序集中的硬编码凭据**：开发者在单一共享工程中“临时写入”的 API 密钥、数据库连接字符串或硬编码加密盐值会被同时编译进各端发行包，经反编译即可一并提取并波及所有应用商店版本。
  3. **审计 `SecureStorage` 权限抽象误配置**：共享代码调用 `SecureStorage.SetAsync()` 时表面一致，编译期通过多目标（multi-targeting）在 iOS 桥接 Keychain、在 Android 桥接 Keystore；但研发团队常误以为该抽象默认启用硬件级安全芯片（Secure Enclave / StrongBox）与生物识别门控（biometric gating），实际默认配置仅依赖平台基础存储加密，导致敏感令牌暴露于低防护存储边界。
  4. **定位共享业务逻辑单点失效与 NuGet 供应链风险**：共享层中一处有缺陷的权限校验（broken authorization logic）、会话验证例程、不安全反序列化或弱加密对比，从发布一刻起即同时存在于 iOS 与 Android 端；同理，共享工程引入的过时或受损 NuGet 第三方包也会同步扩大双端爆炸半径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨平台动态插桩绕过与“单点突破、全端沦陷”利用

* **行为序列与强迫交互**：
  1. 结合静态源码发现开展动态代理分析：拦截共享网络层流量，揭示证书绑定（certificate pinning）实现、自定义加密方案与后端 API 行为，同时监控本地文件写入、Deep-link 处理器与 SQL 注入 / XSS 输入面，并核查实际写入 Android Keystore 与 iOS Keychain 的数据保护属性。
  2. 利用 Frida 对运行中的 .NET 运行时进行动态插桩：由于 MAUI 方法名在反编译后通常保持完整未剥离，攻击者无需针对剥离符号做模式匹配，可直接按全限定方法名精确 Hook，绕过证书绑定、Patch 掉生物识别校验或篡改内存应用状态（在部分场景下甚至无需 Root 或越狱）。
  3. 凭借 Android 端更容易获取与提取的 `libassembly-store.so` 审计成果，攻击者无需重复对 iOS 加密二进制进行复杂原生逆向，即可直接将相同的鉴权绕过、硬编码凭据与逻辑利用路径复用至 iOS（及 Windows/macOS）客户端，实现“一次攻破、全平台通杀（break once, break everywhere）”。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Android MAUI 指纹与 ELF 原生桩识别命令**：
```bash
# 1. 在 APK 中检索 MAUI 框架特征字符串（Java Callable Wrapper 遵循 crc64<hash>.ClassName）
strings target.apk | grep -i "maui" --color
# 输出示例：
# Microsoft.Maui
# Microsoft.Maui.Controls
# Microsoft.Maui.Graphics

# 2. 区分原生 AOT 桩（无法被 ILSpy 解析）与真实托管程序集仓库
file libaot-AcmeRemote.App.dll.so
# libaot-AcmeRemote.App.dll.so: ELF 64-bit LSB shared object, ARM aarch64, stripped

nm -D libaot-AcmeRemote.App.dll.so
# 0000000000182eb8 D mono_aot_file_info

# 3. 检测真实托管程序集存储中的 XALZ（LZ4 块压缩）封装标识
strings -a libassembly-store.so | grep -o -m1 XALZ
# XALZ
```
* **使用 `mauidll` 从 ELF `payload` 节区批量还原标准 PE（`.dll`）程序集**：
```bash
./mauidll libassembly-store.so
# AcmeRemote.AcmeNet.dll: 49272 -> 92672 bytes, valid PE
# AcmeRemote.App.AcmeNet.dll: 14804 -> 29696 bytes, valid PE
# ZeroConfTemp.dll: 8463 -> 13824 bytes, valid PE
# AcmeRemote.App.dll: 152748 -> 386048 bytes, valid PE
# Extracted 136 entries, valid PE (MZ) after extraction: 136/136
```
* **平台打包差异与反编译特征对比**：
  * **Android（APK / Split-APK）**：原生库拆分在 `config.<abi>.apk`；托管 DLL 经 LZ4 压缩封装在 `libassembly-store.so` 或 `libassemblies.<abi>.blob.so` 的非标准 ELF `payload` 节区中（`XALZ` 封装），旁路并存 `libaot-<AssemblyName>.dll.so` 原生桩。
  * **iOS（IPA）**：Mono AOT 编译的原生代码直接链接进主可执行文件，不存在 `libassemblies.*.blob.so` 或 ELF `payload` 节区；原始托管 `.dll` 文件通常直接以松散文件形式存放在 `Payload/<AppName>.app/` 目录内，与主可执行文件并列，可直接加载进 ILSpy。
  * **安全抽象差异风险**：共享层调用 `SecureStorage.SetAsync()` 在编译期分别解析为 Android Keystore 与 iOS Keychain 实现，但默认不强制硬件级隔离与生物识别访问控制。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bishop Fox (2026-09-24) — Unified Code, Unified Risks: Uncovering Vulnerabilities in .NET MAUI Applications](https://bishopfox.com/blog/unified-code-unified-risks-uncovering-vulnerabilities-net-maui-applications)
