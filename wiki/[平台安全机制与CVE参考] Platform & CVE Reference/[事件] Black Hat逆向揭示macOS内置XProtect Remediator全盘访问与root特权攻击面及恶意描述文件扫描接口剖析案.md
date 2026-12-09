# [事件] Black Hat逆向揭示macOS内置XProtect Remediator全盘访问与root特权攻击面及恶意描述文件扫描接口剖析案

* **攻击类型**：macOS 内置安全清除引擎特权滥用与端侧对抗剖析（借壳 `XProtect Remediator` 的 `Full Disk Access` 与 `root` 权限实施 TOCTOU 符号链接任意文件删除与 TCC 绕过、`pkill` DoS、Provenance Sandbox 绕过、DMG 背景图诱导绕过 Gatekeeper 的 OCR 检测以及 `XProtectConfigurationProfiles` 恶意描述文件审计接口剖析）
* **活跃时间与地区**：2023 年 3 月 – 2025 年 10 月（XPR v91 于 2023-03 引入 `BadGacha`；v96 于 2023-04 引入 `RankStank` 与 `RoachFlight` 应对波及超 **60 万** 家企业的 3CX 供应链攻击；v114 于 2023-10 引入 `RedPine` 并于 v142 2024-08 移除；v122 于 2024-01 引入 `CardboardCutout`；v131 于 2024-04 重写 `Adload` 的 86 条超 1,400 行 YARA 规则；v145 于 2024-09-03 发布；`CVE-2024-23201` 修复于 macOS Sonoma 14.3；`CVE-2024-40842` 与 `CVE-2024-40843` 披露并修复；Provenance Sandbox 绕过修复于 macOS Sequoia 15；FFRI 于 2025-10-07 发布白皮书；Red Canary 报告 2023–2024 年 macOS 威胁检测量增长 **400%**） · 全球 macOS 终端内置防护基础设施
* **涉事软件与样本**：
  * **macOS 内置组件与二进制**：`/Library/Apple/System/Library/CoreServices/XProtect.app`（`Contents/MacOS/XProtect`、`Contents/XPCServices/XProtectPluginService.xpc`、`Contents/Resources/libXProtectPayloads.dylib` 及 24 个 `XProtectRemediator<family>` Stripped Swift 5 扫描器：`Adload`、`BadGacha`、`BlueTop`、`Bundlore`、`CardboardCutout`、`ColdSnap`、`Crapyrator`、`Dolittle`、`DubRobber`、`Eicar`、`FloppyFlipper`、`Genieo`、`GreenAcre`、`KeySteal`、`MRTv3`、`Pirrit`、`RankStank`、`RedPine`、`RoachFlight`、`SheepSwap`、`SnowBeagle`、`SnowDrift`、`ToyDrop`、`Trovi`、`WaterNet`）、`/var/db/SystemPolicyConfiguration/ExecPolicy`（`provenance_tracking` 表）、`syspolicyd`、`Quarantine.kext`、`/usr/lib/system/libquarantine.dylib`
  * **高危私有 Entitlements**：`com.apple.private.tcc.allow`（含 `kTCCServiceSystemPolicyAllFiles` 即 Full Disk Access 与 `kTCCServiceSystemPolicyAppBundles`）、`com.apple.private.security.syspolicy.provenance`、`com.apple.private.security.signal-exempt`、`com.apple.private.endpoint-security.submit.xp`、`com.apple.private.xprotect.pluginservice`、`com.apple.private.xprotect.trustedpluginservice`、`com.apple.system-task-ports.read`（仅 `RedPine` 持有，可在 SIP 启用下读取进程内存）、`com.apple.private.managedclient.configurationprofiles`（`XProtectConfigurationProfiles` 调用 `_CP_GetUserProfiles` 与 `_CP_RemoveUserProfileWithIdentifier` 所需）
  * **关联漏洞与揭露恶意指标**：`CVE-2024-23201`（`pkill` DoS）、`CVE-2024-40842`（`MAGIC` 环境变量泄露文件内容）、`CVE-2024-40843`（`BlueTop` TOCTOU 符号链接 TCC 绕过与提权）；`Smooth Operator` 已知二阶段载荷 `/tmp/UpdateAgent` SHA-256 `6c121f2b2efa6592c2c22b29218157ec9e63f385e7a1d7425857d603ddef8c59`（CDHash `04e23817983f1c0e9290ce7f90e6c9e75bf45190`）及 Apple 独家披露的未知变体 CDHash `99c31f166d1f1654a1b7dd1a6bec3b935022a020`；`TriangleDB` macOS 植入体（`RedPine` YARA 类名 `CRConfig`、`CRPwrInfo`、`CRGetFile`、`CRXDump`）；Gatekeeper 绕过家族 `AMOS`、`ChromeLoader`、`Empire Transfer`、`Cuckoo`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：DMG 安装背景图诱导用户手动绕过 Gatekeeper 与流氓持久化植入

* **行为序列与强迫交互**：
  1. 在 macOS 信息窃密木马（如 `AMOS`、`ChromeLoader`、`Empire Transfer`、`Cuckoo`）的大规模投放中，攻击者利用 `.DS_Store` 配置与隐藏目录（DMG 根目录下的 `.background` 目录或 `.background.` 前缀文件）在挂载的 `.dmg` 镜像背景图中植入引导文案，诱骗用户无视 Gatekeeper 拦截警告手动右键打开未公证应用（即白皮书区分的“Gatekeeper Sidestepping”）。
  2. 此外，部分广告软件与木马还会向受害者终端植入恶意 `.mobileconfig` 配置描述文件以篡改 DNS 服务器设置、写入持久化 `launchd` 服务（包括使用已被吊销公证票据的二进制）、或在用户侧设置 `localhost:8080` / `127.0.0.1:8080` 本地 SOCKS 代理与异常 `~/.crontab`（如 `Adload`）、安装恶意 Safari App 扩展（如 `SheepSwap` 靶向清理的 `Adload`/`Shlayer` 变体）。
* **真实诱骗原话 / 界面文案**：

> **【DMG 背景图诱导用户绕过 Gatekeeper 的操作指示文案（源自 `XProtectRemediatorBadGacha` 解密 OCR 关键词与 AMOS 实样）】**
> * `"right-click"` / `"right click"` / `"option click"` / `"choose open"` / `"click open"` / `"press open"`（诱导用户右键或按住 Option 点击应用图标并选择「打开」，以绕过默认双击拦截）
> * `"unidentified developer"` / `"are you sure you want"` / `"will always allow it"` / `"run on this mac"`（配合提示“来自未识别开发者”、“你确定要打开吗”等系统弹窗时的引导放行文案）

#### 阶段 2：规避 XPR 定时查杀与突破 Provenance Sandbox 溯源追踪

* **行为序列与强迫交互**：
  1. macOS 的 `launchd` 通过 `/Library/Apple/System/Library/LaunchDaemons/` 与 `/Library/Apple/System/Library/LaunchAgents/` 下的 4 个 plist（`com.apple.XProtect.daemon.scan.startup.plist` 等）同时以登录用户与 `root` 身份周期性及开机触发 `XProtect` -> `XProtectPluginService.xpc` -> `NSTask` 拉起各 `XProtectRemediator<family>` 扫描器。在修复 `CVE-2024-23201`（macOS Sonoma 14.3 引入 `com.apple.private.security.signal-exempt` 豁免 `SIGTERM`）前，低权限恶意进程可通过死循环 `pkill XProtect` 强杀扫描器使其致盲。
  2. 针对 macOS Ventura 引入的 Provenance Sandbox（`syspolicyd` 在 Gatekeeper 放行后生成 11 字节随机整数写入扩展属性 `com.apple.provenance`，低 8 字节作为 `/var/db/SystemPolicyConfiguration/ExecPolicy` 数据库 `provenance_tracking` 表主键，并经 `Quarantine.kext` 传递给所有衍生文件与子进程，供 XPR 上报 `com.apple.bastion.file-provenance-info` 遥测反查第一阶段投放器），攻击者在 macOS Sequoia 15 修复前可利用两条路径逃逸：
     - **文件标志阻止属性写入**：为应用包设置 `uchg`（user immutable）标志，导致 `syspolicyd` 无法写入 `com.apple.provenance`，后续执行不再进入 Provenance Sandbox。
     - **脱离沙箱的启动方式**：通过 Launch Services 启动（如 `open` 启动释放的 `.terminal` 文件）或通过 `automator` 命令运行 Automator 工作流包，使载荷进程在 Provenance Sandbox 之外执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：锁定 XPR `Full Disk Access` 与 `root` 扫描路径布置诱饵（`CVE-2024-40843`）

* **行为序列与强迫交互**：
  1. 攻击者面向持有最高级私有权限的 XPR 组件寻找本地提权与 TCC 绕过突破口：以 `XProtectRemediatorBlueTop` 为例，其不仅通过 `com.apple.private.tcc.allow` 同时持有 `kTCCServiceSystemPolicyAllFiles`（Full Disk Access，可免弹窗读写桌面、文稿等受 TCC 保护目录）与 `kTCCServiceSystemPolicyAppBundles`（App Bundle 修改权），而且在守护进程模式下直接以 **`root`** 身份执行，且其清理目标包含普通用户完全可写的 `~/Library/LaunchAgents` 下的 `.plist` 及对应可执行文件。
  2. 低权限恶意进程在本地构造一个与 `BlueTop` 扫描器内置 YARA 规则（例如 `macos_bluego`）匹配的“伪恶意软件”二进制样本。
  3. 攻击者将一份指向该伪恶意软件的 `.plist` 写入普通用户可写的 `~/Library/LaunchAgents` 目录完成注册，随后静待以 `root` 权限运行的 `XProtectRemediatorBlueTop` 定期扫描到来。
  4. 攻击者通过 `log stream` 实时监听 macOS 统一日志（Unified Log），一旦捕获到 `XProtectRemediatorBlueTop` 发出的 YARA 命中记录 `[com.apple.XProtectFramework.PluginAPI:YARARuleMatchV4] Rule YaraRule[macos_bluego]: Hit`，即可精确获知扫描器已完成检测、即将执行删除动作的毫秒级窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：TOCTOU 符号链接替换借壳特权删档，及 XPR 内置描述文件审计接口剖析

* **行为序列与强迫交互**：
  1. **TOCTOU 借壳特权删除（`CVE-2024-40843`）**：在捕获命中日志后的竞态窗口内，低权限攻击者迅速将原伪恶意软件文件替换为指向受 TCC 保护文件（如用户桌面/文稿关键数据）或高权限系统文件的符号链接；紧接着持有 `root` 与 `Full Disk Access` 特权的 `XProtectRemediatorBlueTop` 执行删除操作，直接达成 TCC 隐私保护绕过与普通用户向 `root` 的越权删除效果（研究指出消费级终端上 XPR 默认静默清除且无显著弹窗，仅触发 Background Task Management 通知亦存在已知规避手法，需结合 EDR 遥测或主动加固方能察觉）。
  2. **苹果侧内建描述文件审计与用户告警基础设施剖析**：FFRI 逆向 `XPAPIHelpers` 单例类时首次还原出两个尚未在当前 v145 扫描器中实际启用、但代码已就绪的核心防御接口——其一为 `configProfiles`（`XProtectConfigurationProfiles` 类遵循 `XProtectConfigProfilesAPIProtocol`），可调用私有 `ConfigurationProfiles` 框架的 `_CP_GetUserProfiles` 枚举用户配置描述文件并调用 `_CP_RemoveUserProfileWithIdentifier` 直接删除篡改 DNS 或下发恶意 MDM 策略的配置描述文件（需 `com.apple.private.managedclient.configurationprofiles` 权限）；其二为 `alertGUI`（`XPAlertWindow` 类遵循 `XPAlertGUIProtocol`），封装 `NSAlert`（`messageText`、`informativeText`、`NSImageNameCaution` 与 `runModal`），预留了在检测到恶意软件时向终端用户弹出官方警示弹窗的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`XProtectRemediatorBlueTop` 私有权限签名（Entitlements）**：
```xml
[Key] com.apple.private.endpoint-security.submit.xp -> true
[Key] com.apple.private.security.signal-exempt -> true
[Key] com.apple.private.security.syspolicy.provenance -> true
[Key] com.apple.private.tcc.allow -> [
  "kTCCServiceSystemPolicyAllFiles",
  "kTCCServiceSystemPolicyAppBundles"
]
[Key] com.apple.private.xprotect.pluginservice -> true
```

* **`mod_init_func0` 字符串 XOR 解密与 `XPAPIHelpers` 核心接口（含描述文件扫描与告警窗）**：
```c
// RoachFlight 扫描器 mod_init_func0 在入口点前执行逐字节 XOR 解密（YARA/路径/CDHash/内部家族名）
if (data_1000eefb1) {
    int128_t* rax_3 = &data_1000eef88;
    for (int64_t i_1 = 0; i_1 != 0x148; ) {
        *(uint8_t*)rax_3 ^= (char)(0x303a31323a333000 >> ((uint8_t)i_1 & 0x38));
        i_1 += 8;
        rax_3 += 1;
    }
    data_1000eefb1 = 0;
}
```
```swift
class XPAPIHelpers {
    let logger: XPLogger
    var pluginService: XProtectPluginDispatchProtocol
    let codeSignature: XProtectPluginCodeSignatureAPIProtocol
    let file: XProtectPluginAPIPath
    var launchd: XProtectPluginLaunchdAPIProtocol
    var launchServices: XPLaunchServicesProtocol
    var yara: XProtectPluginAPIYaraProtocol
    var process: XProtectPluginProcessAPIProtocol
    var event: XProtectPluginAPIEventsProtocol
    let networkSettings: XProtectPluginAPINetworkSettingsProtocol
    var keychain: XProtectPluginKeychainAPIProtocol
    var plugin: XProtectPluginProtocol
    var pipeline: _OBJC_CLASS_$_CPPProfile ?
    var connection: VerifiableXPCConnectionProtocol
    var configProfiles: XProtectConfigProfilesAPIProtocol // XProtectConfigurationProfiles (_CP_GetUserProfiles / _CP_RemoveUserProfileWithIdentifier)
    lazy var alertGUI: XPAlertGUIProtocol ?             // XPAlertWindow (NSAlert)
    var memory: XPProcessMemoryAPI
    lazy var behavioralEvents: XPEventDatabaseAPIProtocol ??
}
```

* **Swift Result Builders 驱动的 `RemediationBuilder DSL` 典型查杀与威胁狩猎逻辑**：
```swift
// 1. BadGacha：基于 Vision 框架 VNRecognizeTextRequest 对挂载 DMG 背景图执行 OCR（仅检测上报 reportOnly）
BadGachaRemediator {
    Process { ProcessHasBackingFile(false) }.reportOnly() // v135 后因误报移除
}

// 2. RankStank & RoachFlight：针对 3CX Smooth Operator 一二阶段及未知变体 CDHash
RankStankRemediator {
    File(path: "/Applications/3CX Desktop App.app/Contents/Frameworks/Electron Framework.framework/Versions/A/Libraries/libffmpeg.dylib") {
        FileYara(YaraMatcher(rankStankYara))
    }
    File(path: "~/Library/Application Support/3CX Desktop App/.main_storage") {}
    File(path: "~/Library/Application Support/3CX Desktop App/UpdateAgent") {}
}
let targetCDHashes = ["04e23817983f1c0e9290ce7f90e6c9e75bf45190", "99c31f166d1f1654a1b7dd1a6bec3b935022a020"]
RoachFlightRemediator {
    for cdHash in targetCDHashes {
        Process { ProcessCDHash(cdHash) }.deleteExecutable()
    }
}

// 3. RedPine：依托 com.apple.system-task-ports.read 权限在内存中扫描 TriangleDB 并监控可疑反射加载路径
RedPineScanner {
    Process {
        ProcessIsAppleSigned(false)
        HasLoadedLibrary("/System/Library/PrivateFrameworks/FMCore.framework")
        HasLoadedLibrary("/System/Library/Frameworks/CoreLocation.framework/CoreLocation")
        HasLoadedLibrary("/System/Library/Frameworks/AVFoundation.framework/AVFoundation")
        HasLoadedLibrary("/usr/lib/libsqlite3.dylib")
    }.reportOnly()
}
```

* **攻击利用 PoC 与对抗特征（`CVE-2024-23201`、`CVE-2024-40843` 与自定义反射加载器）**：
```bash
# CVE-2024-23201 DoS PoC
while true; do pkill XProtect 2>/dev/null; done

# CVE-2024-40843 触发时间窗口监听日志特征
XProtectRemediatorBlueTop: [com.apple.XProtectFramework.PluginAPI:YARARuleMatchV4] Rule YaraRule[macos_bluego]: Hit
```
```cpp
// FFRI 复现的自定义反射加载器（修改 dyld_all_image_infos.infoArray 伪造任意 backing file 路径）
extern "C" void* dlopen_from_memory(void* mh, const char* path, int len) {
    auto image = ImageLoaderMachO::instantiateFromMemory(path, (macho_header*)mh, len, g_linkContext);
    // ... link & runInitializers ...
    dyld_all_image_infos* all_images = get_all_image_infos();
    append_dylib_info(all_images, (void*)image->machHeader(), path);
    return (void*)image->machHeader();
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Black Hat USA Whitepaper: XUnprotect - Reverse Engineering macOS XProtect Remediator FDA Entitlements & Configuration Profile Scanners - FFRI](https://www.ffri.jp/wp-content/uploads/2026/01/USA-25-Koh-XUnprotect-Reverse-Engineering-macOS-XProtect-Remediator-wp.pdf)
