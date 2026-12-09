# [sample] APT_LightSpy_macOS_KeyChains_0f66a4da（跨端 LightSpy macOS 插件化监控框架：专用 KeyChains 动态库+浏览器/网络环境采集）

* **攻击类型**：APT 跨端桌面间谍软件 · macOS 模块化动态库监控框架（Keychain 凭据窃取、本地数据库解析、WebSocket 长连 C2 与插件热更新）
* **活跃时间与地区**：历史样本池归档（Objective-See `LightSpy.zip`） · 活跃时间线、目标地区与感染数量原文未披露（隶属 LightSpy 跨端监控行动 macOS 分支）
* **涉事软件与样本**：恶意家族 `LightSpy` · 平台 `macOS`（`x86_64` Mach-O，magic `cffaedfe`） · 核心载荷 `C40F0D27 2`（`1,252,656` 字节，`CodeDirectory signing_id=libframework-5555494466a51b65be333f7f8cbcf1fdff02bd0d`，`adhoc=true`，`entitlements=[]`） · 同归档包含 15 个插件组件（`libKeyChains`、`libAudioRecorder` 87,184 B、`libBrowserHistory`、`libCameraShot`、`libWifiList`、`libShellCommand` 等） · 伴随开发者签名证书（于 `libAudioRecorder` 检出）：`Apple Development: 739771064@qq.com (2865Y236R4)` · 核心载荷 SHA-256：`0f66a4daba647486d2c9d838592cba298df2dbf38f2008b6571af8a562bc306c` · 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/LightSpy_0f66a4daba64_LightSpy.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/LightSpy_0f66a4daba647486.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：宿主投放与模块化组件落地

* **行为序列与强迫交互**：
  1. 样本归档 `LightSpy.zip` 共包含 15 个独立模块组件，覆盖 `libKeyChains`、`libAudioRecorder`、`libBrowserHistory`、`libCameraShot`、`libWifiList`、`libShellCommand` 等能力。
  2. 核心 Mach-O 载荷 `C40F0D27 2`（1,252,656 字节）采用 `adhoc` 签名且 `entitlements` 为空，通过 `_dlopen` 动态加载后续插件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：系统框架命名伪装与静默休眠控制

* **行为序列与强迫交互**：
  1. 该 Mach-O 在 `CodeDirectory` 中将 `signing_id` 设置为 `libframework-5555494466a51b65be333f7f8cbcf1fdff02bd0d`，以 `libframework-` 前缀仿冒系统框架动态库命名。
  2. 全程运行于后台无窗口模式，二进制中未见 `NSAlert`、`NSWindow` 或 `osascript` 等自绘/系统弹窗调用；同时内置 `updateDormantConfig:` / `UpdateDormantConfig:` 接口以配置休眠周期，降低长期驻留期间的活动暴露。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（纯后台组件，未向用户展示弹窗或交互文案）。

#### 阶段 3：Keychain 凭据、本地 SQLite 与网络环境采集

* **行为序列与强迫交互**：
  1. 链接 `/System/Library/Frameworks/Security.framework/Versions/A/Security`，调用 `_SecItemCopyMatching`、`_SecItemAdd` 与 Objective-C 方法 `+[DeviceID getKeychainQuery:]`、`getDeviceIDInKeychain` 读取及写入 macOS 钥匙串条目与设备标识。
  2. 调用全套 `_sqlite3_*` 接口及 `executeUpdate:withArgumentsInArray:`、`createCommandRecord`、`addCommandRecord:t:v:` 解析浏览器及本地应用 SQLite 数据库并维护指令队列。
  3. 调用 `_CFNetworkCopySystemProxySettings` 与 `CoreWLAN` 框架采集系统代理配置与 Wi-Fi 环境信息，并通过 `_popen` 与 `_OBJC_CLASS_$_NSTask` 执行系统命令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：WebSocket 长连回传与插件热更新

* **行为序列与强迫交互**：
  1. 通过 `SocketRocketUtility.ExecBody` 与 `webSocket:didFailWithError:` 维持 WebSocket 长连接向 C2 通道通信。
  2. 调用 `uploadLogFile:`、`uploadPluginVersion:` 与 `forceUpdatePligin:` 实现日志文件外传、已加载插件版本号上报及远程强制热更新。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 核心属性与签名特征**：
  * 主载荷 `C40F0D27 2`：64 位 `x86_64` Mach-O（magic `cffaedfe`），未加壳，体积 `1,252,656` 字节，`CodeDirectory signing_id = libframework-5555494466a51b65be333f7f8cbcf1fdff02bd0d`、`adhoc = true`、`entitlements = []`。
  * 同包插件 `libAudioRecorder`（`87,184` 字节）携带 Apple 开发证书：`Apple Development: 739771064@qq.com (2865Y236R4)`，并包含指向 `www.apple.com` 证书链的常规 URL。
* **关键导入符号与 Objective-C 方法**：
  * Keychain 与安全框架：`/System/Library/Frameworks/Security.framework/Versions/A/Security`、`_SecItemCopyMatching`、`_SecItemAdd`、`+[DeviceID getKeychainQuery:]`、`getDeviceIDInKeychain`。
  * SQLite 与指令队列：全套 `_sqlite3_*` 导入、`executeUpdate:withArgumentsInArray:`、`createCommandRecord`、`addCommandRecord:t:v:`。
  * 网络环境与命令执行：`_CFNetworkCopySystemProxySettings`、`CoreWLAN` 框架、`_popen`、`_OBJC_CLASS_$_NSTask`、`_dlopen`。
  * WebSocket C2 与插件生命周期管理：`SocketRocketUtility.ExecBody`、`webSocket:didFailWithError:`、`uploadLogFile:`、`uploadPluginVersion:`、`updateDormantConfig:`、`UpdateDormantConfig:`、`forceUpdatePligin:`。
* **静态覆盖边界说明**：上述符号直接证实了 Keychain 读写、SQLite 数据与命令队列处理、代理/Wi-Fi 环境采集、命令执行及 WebSocket 热更新能力；具体 C2 地址、初期投递外壳及同归档其余插件内部逻辑在当前静态载荷符号表中未全部展开。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原旧档案未附外链权威网页，归属父级事件档案：`wiki/[APT攻击] APT Campaigns/[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动.md`
* **真实下载样本**：
  * 核心载荷完整 SHA-256：`0f66a4daba647486d2c9d838592cba298df2dbf38f2008b6571af8a562bc306c`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/LightSpy_0f66a4daba64_LightSpy.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/LightSpy_0f66a4daba647486.bin`
  * 其他本地留存路径：[0f66a4da_C40F0D27 2](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/0f66a4daba647486/inner_extracted/0f66a4da_C40F0D27%202) · `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\LightSpy.zip`
