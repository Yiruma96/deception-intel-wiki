# [sample] 朝鲜 CoinTicker / EvilEgg 仿系统库组件与双后门植入事件（libswiftFoundation.dylib / 4daba6f3）

* **攻击类型**：APT 定向渗透 / 仿冒加密货币行情应用与系统动态库马甲侧载（正常业务掩护 + 后台隐身植入远控）
* **活跃时间与地区**：活跃时间未在样本元数据中披露（关联朝鲜 Lazarus / Slow Pisces 针对加密货币行业的跨代 macOS 行动）；主要针对加密货币行业从业者与资产持有者；未披露具体感染量与涉案金额。
* **涉事软件与样本**：
  * 伪装应用与核心组件：`CoinTicker`（Bundle ID：`com.coins.CoinTicker`，配置 `LSUIElement=True`），内含仿系统 Swift 运行时库命名的动态库 `EvilEgg/CoinTicker.app/Contents/Frameworks/libswiftFoundation.dylib`（`2,844,560` 字节）
  * 报道签名与关联接口（整包/同族记录）：外层应用包报告记载持有苹果签名 `Developer ID Application: Andrej Sevostopol (49LJX6DH22)`，调用真实行情接口 `api.bitfinex.com/v1/pubticker/` 作掩护，伪苹果 C2 域名 `appleservices[.]info/knock.php`（本地落盘单 `dylib` 组件本身未检出嵌入式证书与 C2 明文串）
  * 关联恶意家族与后门：`CoinTicker-EvilEgg-DPRK`（结合 EggShell / EvilOSX 远控与 `LaunchAgents` 持久化）
  * 样本哈希：核心组件 SHA-256 `4daba6f3c36ccadd4fee75a545d74c4d911361c918cf3462981a802439166fcb`；归档包 `EvilEgg.zip` SHA-256 `4dca70d5f8aa0a884f26f5d4ba74181c1fedff2e946251989ff2e4a257d7a60c`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/CoinTicker-EvilEgg-DPRK_4daba6f3c36c_EvilEgg.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/CoinTicker-EvilEgg-DPRK_4daba6f3c36ccadd.dylib`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：加密行情应用投递与组件夹带

* **行为序列与强迫交互**：
  1. 攻击者面向加密货币行业目标投放伪装为加密货币实时看盘工具的 `CoinTicker.app` 安装包。
  2. 应用框架目录 `Contents/Frameworks/` 内夹带与苹果系统 Swift 运行时库同名的载荷 `libswiftFoundation.dylib`，借助合法系统库命名混入应用包结构。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：有效签名信任与后台隐身伪装

* **行为序列与强迫交互**：
  1. 据原档案记载，外层 `CoinTicker.app` 应用包使用有效苹果签名 `Developer ID Application: Andrej Sevostopol (49LJX6DH22)`（标识 `com.coins.CoinTicker`）绕过基础系统拦截。
  2. 应用在配置中启用 `LSUIElement=True` 标记，使其在运行期不显示 Dock 图标，以后台常驻形态降低用户感知。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：真实行情业务掩护交互

* **行为序列与强迫交互**：
  1. 应用启动后在菜单栏调用真实公开接口 `api.bitfinex.com/v1/pubticker/` 获取并展示实时币价行情。
  2. 受害者可正常查看加密货币价格走势，界面无假密码弹窗或其他异常提示，从而麻痹目标戒心并掩护后台恶意流程执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：系统环境探测与后台双后门植入

* **行为序列与强迫交互**：
  1. 内层 `libswiftFoundation.dylib` 组件在后台调用 Swift Foundation 文件系统与序列化接口，检测系统卷属性（`volumeIsRootFileSystem`、`isSystemImmutable`）、解析文件别名（`URLByResolvingAliasFileAtURL:options:error:`）并执行 JSON 打包落盘。
  2. 据原档案记载，整套恶意应用在后台静默回连伪冒苹果域名 `appleservices[.]info/knock.php`，下载植入 EggShell / EvilOSX 远控载荷并配置 `LaunchAgents` 持久化。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 架构与运行时特征**：本地实测实体 `libswiftFoundation.dylib` 为 `2,844,560` 字节的 64 位 `x86_64` Mach-O 动态库（魔数 `cffaedfe07000001`），包含 `27` 个加载命令（`ncmds=27`）与 `11,397` 个符号（`sym_count=11397`），运行时为 `Swift`，链接 `libswiftCore`、`libswiftCoreFoundation`、`libswiftCoreGraphics`、`libswiftDispatch` 及 `libobjc.A`。
* **关键导入符号与 Objective-C 方法**：
  * Swift Foundation 文件系统与系统探测符号：`__T010Foundation17URLResourceValuesV17isSystemImmutableSbSgvg`、`__T010Foundation17URLResourceValuesV22volumeIsRootFileSystemSbSgvg`、`__T010Foundation3URLV34withUnsafeFileSystemRepresentation`、`__T0s14StringProtocolP10FoundationE27getFileSystemRepresentation`、`__swift_stdlib_operatingSystemVersion`
  * Objective-C 方法与选择器：`URLByResolvingAliasFileAtURL:options:error:`、`bookmarkDataWithOptions`、`resourceValuesForKeys:error:`、`setResourceValues:error:`、`dataWithJSONObject:options:error:`、`writeToFile:atomically:encoding:error:` 以及 `password` 选择器
* **系统马甲伪装与分析边界**：恶意组件直接复用系统 Swift 运行时文件名 `libswiftFoundation.dylib` 混入应用框架目录；本地落盘单 `dylib` 文件中未内嵌代码签名证书，可提取字符串主要为 plist DOCTYPE（`hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`）及 Swift Foundation 符号，而外层 Developer ID 签名、Bitfinex 行情接口与 `appleservices[.]info` 回连特征属外层 `CoinTicker.app` 应用包及同族分析记载的整包级行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立新增网页全文（本档案基于 Objective-See 本地样本归档与静态逆向整理；关联母事件档案为 `[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md`）。
* **真实下载样本**：
  * 核心组件 SHA-256：`4daba6f3c36ccadd4fee75a545d74c4d911361c918cf3462981a802439166fcb`（`EvilEgg/CoinTicker.app/Contents/Frameworks/libswiftFoundation.dylib`）
  * 归档包 SHA-256：`4dca70d5f8aa0a884f26f5d4ba74181c1fedff2e946251989ff2e4a257d7a60c`（`EvilEgg.zip`）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/CoinTicker-EvilEgg-DPRK_4daba6f3c36c_EvilEgg.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/CoinTicker-EvilEgg-DPRK_4daba6f3c36ccadd.dylib`（另存解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/4daba6f3c36ccadd/libswiftFoundation.dylib`）
