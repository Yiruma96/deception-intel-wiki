# [sample] LightSpy APT WifiList.framework（泄露中文注释混淆脚本 confuse.sh 与 Wi-Fi 钥匙串窃取插件实样）

* **攻击类型**：APT 移动间谍软件模块化组件 · iOS 动态框架无线网络侦察与钥匙串密码窃取插件（含构建期符号混淆流水线泄露）
* **活跃时间与地区**：2025-02-18 归档捕获 · 地区与受害数量/感染规模原文未披露（隶属 LightSpy iOS 模块化监控行动子样本）
* **涉事软件与样本**：伪装占位包名 `xxxxxx.WifiList` · 恶意家族 `LightSpy` · 平台 `iOS`（`iphoneos14.3` / `MinimumOSVersion 11.0` / `arm64` / `DTXcode 1230`） · 归档文件名 `WifiList.framework.zip`（95,614 字节，解包共 32 个成员，含 `WifiList` 主二进制、混淆脚本 `confuse.sh` 1,022 字节、函数清单 `func.list` 及 `CocoaLumberjack` 头文件） · 样本 SHA-256：`a933b89ec88f0fea6fa2d6f137a7393fe270ef4a294b8fdb3fe73e307614247f` · 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/raw_archives/LightSpy_a933b89ec88f_a933b89ec88f0fea6fa2d6f137a7393fe270ef4a294b8fdb3fe73e307614247f.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/payloads/LightSpy_a933b89ec88f0fea.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：水坑投递与核心植入体装载

* **行为序列与强迫交互**：
  1. 原报告指出该框架属于 LightSpy iOS 模块化监控体系的按需下发组件，在目标设备经水坑攻击或 WebKit 漏洞链加载 LightSpy 核心（`light.framework`）后下发。
  2. 整个组件运行于后台动态装载阶段，未面向受害者展示任何应用界面或权限引导文案。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：构建期混淆流水线打包与动态加载

* **行为序列与强迫交互**：
  1. 云端下发 `WifiList.framework.zip`（95,614 字节，32 个成员），其 `Info.plist` 使用占位标识 `xxxxxx.WifiList`（目标环境 `iphoneos14.3`、`MinimumOSVersion 11.0`、`arm64`、Xcode 12.3）。
  2. 攻击者在打包生产环境 Framework 时发生 OPSEC 失误，将构建目录下的 `confuse.sh`（1,022 字节 bash 脚本）与未混淆函数清单 `func.list` 一并打入发布包中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：Wi-Fi 环境侦察、钥匙串密码窃取与回传

* **行为序列与强迫交互**：
  1. 依据原报告对未混淆清单 `func.list` 与混淆后 Mach-O（137,264 B）的分析，插件实现 `GetWifiHistroy`、`GetWifiScanList`、`keychain_wifi_password`、`UtilNetworksManager`、`associateWithEncNetwork`、`ConvetTime` 与 `SendOverPackage` 等能力。
  2. 动态加载后采集周围无线网络 SSID/BSSID 地理指纹及钥匙串中保存的 Wi-Fi 密码，并经统一打包接口 `SendOverPackage` 回传 C2（注：本地磁盘字节审计仅直接提取出 `confuse.sh`、`func.list`、`Info.plist` 与 `CocoaLumberjack` 头文件，未从 `WifiList` 主二进制中直接扫出 Wi-Fi/钥匙串明文字符串）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **泄露的自动化符号混淆流水线（`WifiList.framework/confuse.sh`，1,022 字节）**：
  * 脚本核心变量与注释原文：
    * `TABLENAME=symbols`
    * `STRING_SYMBOL_FILE="func.list"`
    * `HEAD_FILE="$PROJECT_DIR/$PROJECT_NAME/codeObfuscation.h"`
    * 中文开发注释：`#维护数据库方便日后作排重`
  * 通过 `sqlite3` 维护符号映射表防止碰撞，并调用 `openssl rand` 生成随机字符串，再输出 `#define` 宏替换头文件 `codeObfuscation.h` 对 Objective-C 符号进行批量混淆。
* **未混淆源码函数清单（`func.list`）**：
  * 明文列出：`GetWifiHistroy`（含拼写错误 `Histroy`）、`GetWifiScanList`、`keychain_wifi_password`、`ConvetTime`（含拼写错误 `Convet`）、`UtilNetworksManager`、`associateWithEncNetwork`、`SendOverPackage`。
* **混淆后 Mach-O 符号与诊断串对照（源自原报告记载）**：
  * 类与方法名被替换为 16 位随机字母，例如 `-[NZcuzBfxPUMRqqwY SSID]`、`-[NZcuzBfxPUMRqqwY BSSID]`、`+[WifiList TWGKJTQvkALKTrdX:fromID:]`。
  * 诊断格式串：`%@ SSID: %@ Encryption Model: %@ Channel: %i CurrentNetwork: %i Hidden: %i Associating: %i`。
  * 共享 LightSpy 插件契约接口：`execCmd:Argv:`、`getCmdTypeWithCmd:`、`GetPluginDescribe`。
* **磁盘实测元数据**：
  * 归档体积 `95,614` 字节，解包 `32` 个成员，包含 `WifiList` 主二进制、`confuse.sh`、`func.list` 与 `CocoaLumberjack` 头文件。
  * `Info.plist` 实测 `CFBundleIdentifier = xxxxxx.WifiList`、`MinimumOSVersion = 11.0`、`DTXcode = 1230`、`arm64`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原旧档案未附外链权威网页，归属父级事件档案：`wiki/[APT攻击] APT Campaigns/[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动.md`
* **真实下载样本**：
  * 完整 SHA-256：`a933b89ec88f0fea6fa2d6f137a7393fe270ef4a294b8fdb3fe73e307614247f`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/raw_archives/LightSpy_a933b89ec88f_a933b89ec88f0fea6fa2d6f137a7393fe270ef4a294b8fdb3fe73e307614247f.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/payloads/LightSpy_a933b89ec88f0fea.zip`
  * 其他本地留存路径：[WifiList.framework.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a933b89ec88f0fea/WifiList.framework.zip) · [a933b89ec88f0fea6fa2d6f137a7393fe270ef4a294b8fdb3fe73e307614247f.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/a933b89ec88f0fea6fa2d6f137a7393fe270ef4a294b8fdb3fe73e307614247f.zip)
