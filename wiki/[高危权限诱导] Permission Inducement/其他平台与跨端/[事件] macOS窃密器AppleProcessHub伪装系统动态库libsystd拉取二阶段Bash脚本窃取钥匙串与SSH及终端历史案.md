# [事件] macOS窃密器AppleProcessHub伪装系统动态库libsystd拉取二阶段Bash脚本窃取钥匙串与SSH及终端历史案

* **攻击类型**：凭据窃取 / 防御规避（伪装 macOS 系统动态库与仿冒 Apple 服务域名的多阶段窃密木马）
* **活跃时间与地区**：2025 年 5 月 15 日由 MalwareHunterTeam 首次披露（VirusTotal 初始检出率仅 2/64），四日后由 Moonlock Lab 与 Kandji（现 Iru）陆续发布深度技术分析 · 全球范围 macOS 开发者与企业终端威胁
* **涉事软件与样本**：恶意家族 `AppleProcessHub` 窃密器；一阶段载荷伪装命名为 `libsystd.dylib`（实为 `x86_64` Objective-C Mach-O 可执行文件，SHA-256：`3f86c4cc956a6df5ddfad5d03334ece07e78351dec3ca62390f203f82675e00f`）；二阶段收集脚本 `fSidEOWW.sh`（SHA-256：`639e824e329c429a53d0e64f3a4f254131443a669da93a59a755fb7171d49745`）；仿冒苹果系统服务命名的 C2 域名 `appleprocesshub[.]com`（接口 `/v1/resource`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装系统动态库名称低检出落地

* **行为序列与强迫交互**：
  1. 攻击者将一阶段 `x86_64` Objective-C Mach-O 独立可执行下载器伪装为类似系统底层动态库的文件名 `libsystd.dylib`，首次曝光时 VirusTotal 检出率仅为 2/64，具备较强视觉伪装性与静态查杀规避能力。
  2. 受害终端执行该文件后，程序直接进入后台初始化流程，未展示交互界面，随即采集宿主硬件序列号以标识目标设备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体社会工程话术（主要依赖系统库风格文件名 `libsystd.dylib` 与仿冒苹果服务的外部域名实现名称混淆）。

![阶段 1 实景（报告原图）：MalwareHunterTeam 首次披露 libsystd.dylib 样本哈希及 VirusTotal 2/64 低检出率截图](../../assets/report_screenshots/p1_perm/www-kandji-io-41d37d6627_4ba7ba0a.png)

#### 阶段 2：设备指纹写入与仿冒苹果服务域名通信

* **行为序列与强迫交互**：
  1. 初始加载器通过 IOKit 查询 Mac 硬件序列号，并将其持久化写入当前用户的 `NSUserDefaults`（键名 `identifier`）。
  2. 程序借助 Grand Central Dispatch（GCD）延迟调度网络请求任务，在内存中解密分段隐藏的字符串以组装出高仿苹果官方命名的 C2 接口 `appleprocesshub[.]com/v1/resource`，发起携带设备序列号的 HTTP GET 请求；若服务端无响应或返回过短，则按周期重复发起轮询。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：解析远端控制指令并动态执行二阶段脚本

* **行为序列与强迫交互**：
  1. 收到 C2 有效响应后，加载器对返回字节流执行对称解密并解析为包含 `time`、`enable` 与 `sign` 字段的 JSON 指令对象。
  2. 当控制开关 `enable` 为真时，程序通过 `NSTask` 调起系统 Shell 解释器直接执行服务端下发的二阶段脚本（观测实例为 `fSidEOWW.sh`），使加载器具备灵活投递任意远端脚本的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：窃取钥匙串与开发者运维凭据并外传

* **行为序列与强迫交互**：
  1. 二阶段脚本在当前用户上下文中定向收割高价值个人与企业运维资产，包括 `Login.keychain-db` 钥匙串、`.ssh` 密钥目录、`gitconfig`、`/etc/hosts` 以及完整的 `bash_history` 与 `zsh_history` 终端命令历史。
  2. 脚本将收集到的文件打包压缩并回传至 `appleprocesshub[.]com`；攻击者可进一步从命令历史与配置文件中提取内网 IP、主机名与内部系统路径，将个人主机失陷升级为对所属企业内网的横向渗透。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **文件类型伪装与间接调用对抗**：样本虽使用 `.dylib` 扩展名伪装动态库，但实际为独立运行的 `x86_64` Objective-C Mach-O 可执行文件；其广泛采用 GCD（`dispatch_after`）编排异步任务，并通过对象指针偏移间接调用 `objc_msgSend` 分发核心请求方法 `[Task request]`，有效阻断 Binary Ninja 等静态分析工具的直接交叉引用追踪。
* **配置加密与通用脚本执行框架**：C2 协议头、子域与资源路径采用分段 Base64 配合 AES-128-ECB 加密藏匿于二进制中，通信后依赖 JSON 开关字段决定是否通过 `NSTask` 将响应内容交由系统 Shell 执行，使 C2 端可随时替换不同二阶段窃密或远控脚本。
* **端侧防御缓解方向**：重点检测以 `.dylib` 命名却作为独立可执行进程启动的异常 Mach-O、非系统可信进程连接含 `apple` 字样的外部仿冒域名并触发 Shell 子进程执行的行为，以及单进程短时间内集中访问钥匙串、SSH 密钥与 Shell 历史记录的批量窃密特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Dissecting the macOS 'AppleProcessHub' Stealer (libsystd.dylib) Harvesting Keychain, SSH & Shell History - Kandji (Iru)](https://www.kandji.io/blog/macos-appleprocesshub-stealer)
* 本地真实样本总库归档（SHA-256 `3f86c4cc956a6df5ddfad5d03334ece07e78351dec3ca62390f203f82675e00f`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_3f86c4cc956a6df5ddfad5d03334ece07e78351dec3ca62390f203f82675e00f.zip`
