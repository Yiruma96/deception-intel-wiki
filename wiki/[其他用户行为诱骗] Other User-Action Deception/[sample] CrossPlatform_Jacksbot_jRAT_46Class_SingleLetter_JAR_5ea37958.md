# [sample] Jacksbot / jRAT 跨平台 46 类单字母混淆 Java 远控 JAR 样本（5ea37958）

* **攻击类型**：跨平台 Java 远程控制木马（RAT） · 依托系统 JRE 双击运行跨平台 `.jar` 载荷 + 单字母字节码混淆与键盘记录远控
* **活跃时间与地区**：2014-01-01（Objective-See 样本库归档记录日期） · 涉及地区、发案数量与涉案金额未在归档记录中披露
* **涉事软件与样本**：原始归档名 `Jacksbot (jRAT).zip`（外层归档 SHA-256：`74d0fb68082344d799b009c0cd7f3e3e40abc1c486a467f3106bc17ce9d55c0b`） · 内层跨平台 JAR 载荷 `JacksBot`（52,954 字节，共 46 个成员，无代码签名） · 恶意家族 `Jacksbot (jRAT)`（`Adwind` 同系） · 内嵌清单声明入口类 `Main` 并集成 `org/jnativehook`（`JNativeHook Library 1.1.0`，作者 `Alexander Barker`）及加密配置 `config.dat`、`key.dat` · 静态字节码内未见明文 C2 域名或 URL · 内层 JAR SHA-256：`5ea379581cfd7869f3975fdc810f013fd3d37ca24d54138d918fb54672f763ff` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/Jacksbot_(jRAT)_5ea379581cfd_Jacksbot (jRAT).zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/Jacksbot_(jRAT)_5ea379581cfd7869.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨平台 JAR 远控载荷封装与归档投递

* **行为序列与强迫交互**：
  1. 攻击者将跨平台 Java 远控载荷封装为标准未签名 JAR 压缩包（仅 52,954 字节），利用目标主机预装的 Java 运行时环境（JRE）实现单一可执行文件同时兼容 macOS、Windows 与 Linux。
  2. 与后期演进为自带运行时（BYOR，如拉取 Adoptium OpenJDK 执行恶意 JAR）的投递方式不同，此类早期跨平台载荷主要依赖社工投递诱使已安装 JRE 的用户在桌面端双击打开执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（JAR 包内未包含可读诱饵文档或前端诱导界面文本）。

#### 阶段 2：JVM 拉起 `Main` 入口并解密配置建立远控持久化

* **行为序列与强迫交互**：
  1. 受害者运行 JAR 后，JVM 根据 `META-INF/MANIFEST.MF` 指定的 `Main-Class: Main` 加载入口类 `Main.class`。
  2. 程序从同包内的 `key.dat` 与 `config.dat` 读取并解密运行配置，建立跨平台持久化自启并开放后台远控通道（注：由于样本类名及核心逻辑已高度混淆且 `config.dat` 加密，具体 C2 地址与通信协议无法仅从静态容器元数据直接明文提取）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：全局键盘监听、屏幕采集与跨平台文件窃密

* **行为序列与强迫交互**：
  1. 清单内嵌 `JNativeHook Library 1.1.0`（`org/jnativehook`）全局钩子声明，配合远控模块执行跨平台键盘记录（Keylogging）、屏幕截图、文件管理与用户凭据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **JAR 容器结构与清单实证（实样 `5ea37958...`，52,954 字节）**：
  * 文件头为标准 ZIP/JAR 魔数 `50 4B 03 04`，未签署 JAR 数字签名（`META-INF/` 下仅含 `MANIFEST.MF`，无 `.SF`/`.RSA` 签名文件）。
  * `META-INF/MANIFEST.MF`（198 字节）实测内容如下：
```text
Manifest-Version: 1.0
Class-Path: .
Main-Class: Main

Name: org/jnativehook
Implementation-Vendor: Alexander Barker
Implementation-Title: JNativeHook Library
Implementation-Version: 1.1.0
```
* **全包 46 成员单字母混淆与配置分离特征**：
  * 归档内包含 `META-INF/MANIFEST.MF`、`Main.class`、`config.dat`、`key.dat` 以及 42 个单字母命名的 Java `.class` 字节码文件（魔数为 `CA FE BA BE`，包含小写 `a.class`–`z.class` 与大写 `A.class`–`P.class`，例如 `B.class` 24,536 字节、`e.class` 4,676 字节、`H.class` 3,422 字节、`u.class` 530 字节、`C.class` 502 字节）：
```text
META-INF/MANIFEST.MF (198 B)
Main.class
a.class .. z.class   (26 single-letter lowercase classes)
A.class .. P.class   (16 single-letter uppercase classes)
config.dat, key.dat  (encrypted configuration & decryption key)
```
* **静态字节码魔数识别注意点**：
  * 标准 Java `.class` 文件魔数 `CA FE BA BE` 与 macOS Mach-O Universal (Fat) Binary 魔数完全一致，部分自动化元数据分析器可能将单字母 `.class` 误识别为 Mach-O 二进制，实测该 42 个类文件及 `Main.class` 均为纯 JVM 字节码。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由 Objective-See 权威恶意样本归档记录及本地实样静态逆向整理）
* **真实下载样本**：
  * 来源池：`local_objective_see` · 内层 JAR SHA-256：`5ea379581cfd7869f3975fdc810f013fd3d37ca24d54138d918fb54672f763ff` · 外层归档 SHA-256：`74d0fb68082344d799b009c0cd7f3e3e40abc1c486a467f3106bc17ce9d55c0b`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/Jacksbot_(jRAT)_5ea379581cfd_Jacksbot (jRAT).zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/Jacksbot_(jRAT)_5ea379581cfd7869.zip`
