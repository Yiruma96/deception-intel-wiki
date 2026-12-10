# [事件] KeySteal伪装ChatGPT与免费签名工具诱导鉴权窃取钥匙串

* **攻击类型**：macOS 信息窃密木马（InfoStealer）/ 开源生产力工具木马化（Trojanized Open-Source App）与 GUI 密码框诱导窃密
* **活跃时间与地区**：2021 年首次被记录，2022 年 11 月 Trend Micro 披露 `ReSignTool` 伪装变体，2023 年 2 月 Apple 更新 XProtect v2166 特征，2024 年 1 月 SentinelOne 披露绕过 XProtect 的 `ChatGPT` / `UnixProject` 新变种 · 面向全球 Apple/macOS 用户（C2 标识及域名呈 `USA_APP` / `usa.` 特征） · Trend Micro 披露 4 个 `TrojanSpy.MacOS.KEYSTEAL.A` SHA-256 样本，SentinelOne 披露 2 个新变种 SHA-1 样本，持久化组件每 600 秒（10 分钟）与 C2 通信一次
* **涉事软件与样本**：
  * **恶意家族与检测名**：KeySteal（`TrojanSpy.MacOS.KEYSTEAL.A`）
  * **伪装载体与应用**：早期篡改 GitHub 开源 iOS 重签名工具 ReSignTool 并打包为 `archive.pkg`（含 `Applications\ResignTool.app\Contents\MacOS\ResignTool`）；2024 年新变种伪装为多架构 Mach-O 可执行文件 `"ChatGPT"` 与 `"UnixProject"`
  * **签名证书与包标识**：`archive.pkg` 带有 Developer ID `"fenghua he"`（TeamID：`32W7BZNTSV`）签名；`ResignTool` Mach-O 二进制附加包名为 `com.injoy.ResignTool` 的 ad-hoc 签名；2024 年新变种同样采用 ad-hoc 签名并残留 Xcode 构建特征
  * **持久化释放路径**：`/Library/LaunchDaemons/com.apple.googlechrome.plist`、`~/Library/LaunchAgents/com.apple.googleserver.plist`、`~/Library/Google/Plug-ins/Google`（对应包内 `Library\QuickTime\Google Chrome`）
  * **硬编码 C2 与标识**：`hxxps[:]//usa.4jrb7xn8rxsn8o4lghk7lx6vnvnvazva.com/`（硬编码身份标识 `USA_APP`）
  * **样本哈希**：
    * SHA-256（2022）：`7593ec1357315431b04a17a55f01bd1295ca4b00ce8b910f8854a7e414e8f2cc`（`archive.pkg`）、`410da3923ea30d5fdd69b9ae69716b094d276cc609f76590369ff254f71c65da`（`Applications\ResignTool.app\Contents\MacOS\ResignTool`）、`f5b4a388fee4183dfa46908000c5c50dceb4bf8025c4cfcb4d478c5d03833202`（`Library\QuickTime\Google Chrome`）、`16758a57928f9d31c76d0ace8f89b4367d849ccbf20441845af32e2768209a81`（`~/Library/Google/Plug-ins/Google` / `Applications\ResignTool.app\Contents\Resources\CodeSignature`）
    * SHA-1（2024）：`95d775b68f841f82521d516b67ccd4541b221d17`、`f75a06398811bfbcb46bad8ab8600f98df4b38d4`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充开源工具与 AI 客户端诱骗下载与投递

* **行为序列与强迫交互**：
  1. **2022 年早期变体（捆绑开源签名工具）**：攻击者利用 GitHub 开源工具 ReSignTool（用于在 macOS 上修改 iOS/iPadOS `.ipa` 安装包签名信息）源码开放、易于篡改的特点，向其中植入钥匙串窃密模块，并重新封装为带有 Developer ID `"fenghua he"`（`32W7BZNTSV`）签名的安装包 `archive.pkg`，借助文件共享网站吸引希望免费获取生产力工具的 Apple 用户下载安装。
  2. **2024 年演进变体（蹭 AI 热点独立分发）**：Apple 于 2023 年 2 月在 XProtect v2166 中加入旧版特征后，攻击者改版代码结构，弃用 ReSignTool 壳体与 `.pkg` 安装包形式，将多架构 Mach-O 恶意二进制文件直接命名为热门应用 `"ChatGPT"` 或 `"UnixProject"`（SentinelOne 指出该阶段具体分发途径尚不明确），借助低检出率绕过 XProtect 与多数 VirusTotal 静态引擎。
* **真实诱骗原话 / 界面文案**：原文未披露下载页面或社交推广文案，主要以 `ReSignTool`、`archive.pkg`、`"ChatGPT"` 与 `"UnixProject"` 作为应用名称伪装诱导用户执行。

#### 阶段 2：安装后置脚本清除隔离属性并植入伪装 Google 启动项

* **行为序列与强迫交互**：
  1. 受害者双击运行 `archive.pkg` 完成安装流程后，安装包触发隐藏的 `post-install`（安装后）脚本。
  2. 脚本向系统与用户目录释放持久化组件：写入系统级守护进程配置 `/Library/LaunchDaemons/com.apple.googlechrome.plist` 与用户级启动代理配置 `~/Library/LaunchAgents/com.apple.googleserver.plist`，同时释放核心后台窃密程序 `~/Library/Google/Plug-ins/Google`，并通过 `chmod +x` 赋予其可执行权限。
  3. 脚本调用 `xattr -c -r ~/Library/Google/Plug-ins/Google` 清除释放文件的 macOS 隔离属性（quarantine attribute），从而绕过 Gatekeeper 安全拦截机制。
* **真实诱骗原话 / 界面文案**：

> **【持久化配置伪装标识】**
> * 启动项文件名与标签伪装为 Apple 及 Google 官方服务：`com.apple.googlechrome.plist`、`com.apple.googleserver`、`~/Library/Google/Plug-ins/Google`。

![阶段 2 实景（报告原图）：恶意 LaunchAgent 配置文件 com.apple.googleserver.plist 的 KeepAlive 与 Program 持久化字段](../../../../assets/report_screenshots/p2_cred/www-trendmicro-com-484fcb4c87_34750167.png)

#### 阶段 3：GUI 密码弹窗诱骗输入用户口令与正常功能掩护执行

* **行为序列与强迫交互**：
  1. 当受害者启动表面正常的 `ResignTool.app` 时，恶意主程序 `Applications\ResignTool.app\Contents\MacOS\ResignTool` 在后台优先运行窃密例程：先采集宿主机的硬件序列号（Serial Number）并附带硬编码标识字符串 `USA_APP`，以 HTTP POST 请求上报至 C2 服务器 `hxxps[:]//usa.4jrb7xn8rxsn8o4lghk7lx6vnvnvazva.com/`。
  2. 待 C2 服务器返回预设激活指令（`newdev`、`newid` 或 `gogogo`）并完成本地钥匙串数据加密后，恶意程序弹出一个图形界面消息框（message box），要求用户输入 macOS 用户密码。
  3. 受害者在看似工具正常鉴权的弹窗中输入密码后，密码立即被加密回传至 C2；随后恶意程序才调起 ReSignTool 原有的正常主逻辑，使受害者误以为软件安装与使用一切正常。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Trend Micro 报告披露，恶意程序在完成钥匙串加密后会弹出图形界面消息框（message box），提示用户输入其用户密码（the user password），用于后续解密攻击者窃取的钥匙串文件（报告正文中未以文本转录该图内具体提示词）。

#### 阶段 4：钥匙串及描述文件全量枚举、3DES 加密外传与 10 分钟心跳驻留

* **行为序列与强迫交互**：
  1. 恶意程序递归检索 macOS 三个敏感凭据目录：`/Library/Keychains`、`~/Keychains` 以及 `~/MobileDevice/Provisioning Profiles`。
  2. 过滤提取扩展名为 `.keychain`、`.keychain-db`（存储账号密码、私钥、数字证书与安全笔记的 macOS 钥匙串数据库）以及 `.mobileprovision`（iOS/iPadOS 配置描述文件）的所有文件。
  3. 调用非常见的 `JKEncrypt` 加密库，以硬编码密钥 `YpXOUCzTA1ZPhn9HUE0iQX4r` 和初始向量 `yNJ48AGX` 对窃取的钥匙串数据进行 3DES 256 加密，并通过 HTTP POST 外传至 C2 服务器；攻击者结合阶段 3 骗取的用户登录密码即可解密钥匙串。
  4. 与此同时，持久化二进制 `~/Library/Google/Plug-ins/Google` 不仅复刻了完整的钥匙串窃密逻辑，还内置定时器每 600 秒（10 分钟）向 C2 发起一次持续心跳通信，长期驻留潜伏。

---


![阶段 2 实景（同家族 KeySteal 实验室实测包结构画面）：展示木马伪装系统与 Chrome 守护组件的签名重打包结构（画面实景：macOS 窗口展示 archive.pkg 包内容树，含 Applications、ResignTool.app、LaunchDaemons 与 com.apple.googlechrome.plist 等项）](../../../../assets/samples/macos/vendor_lab_keysteal.png)

![阶段 3 实景初态（同序列真实权限/密码界面参照）：仿 macOS 系统组件请求管理员密码的伪双按钮模态弹窗（画面实景：锁图标旁写 com.apple.audio.driver2 wants to make changes. Enter your password to allow this.，用户名已填 user，密码框为空，底部有 Cancel 与 OK 按钮）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景递进态（同序列真实权限/密码界面参照）：口令校验未通过时的报错重输循环窗口，持续施压直至获取有效凭据（画面实景：macOS System Preferences 风格窗口，橙色挂锁图标旁提示 Incorrect password. Please try again. (4/10)，下方为蓝色边框密码输入框与 Continue 按钮）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

### 真实样本静态逆向与代码对抗特征

* **安装后持久化与 Gatekeeper 绕过命令**：`.pkg` 内置后置脚本通过修改权限与剥离隔离属性绕过苹果原生防护，并配置 `KeepAlive = 1`、`RunAtLoad = 1` 实现开机与崩溃自启：
```bash
chmod +x ~/Library/Google/Plug-ins/Google
xattr -c -r ~/Library/Google/Plug-ins/Google
```
* **C2 协议与指令握手特征**：
  * 硬编码 C2 地址：`hxxps[:]//usa.4jrb7xn8rxsn8o4lghk7lx6vnvnvazva.com/`（早期版本与 2024 年新变种均未轮换该 C2）。
  * 初始上线参数：`Serial Number`（设备序列号）+ `Identity`（样本硬编码为 `USA_APP`）。
  * 服务端控制回显指令：仅当 C2 返回 `newdev`、`newid` 或 `gogogo` 时，触发钥匙串枚举与外传。
* **目标目录、文件扩展名与 3DES 加密参数**：
  * 目标路径：`/Library/Keychains`、`~/Keychains`、`~/MobileDevice/Provisioning Profiles`。
  * 目标扩展名：`keychain`、`keychain-db`、`mobileprovision`。
  * 加密配置：2022 年样本采用 Objective-C 编写并引入 `JKEncrypt` 库执行 3DES 256 加密，硬编码 Key 为 `YpXOUCzTA1ZPhn9HUE0iQX4r`，IV 为 `yNJ48AGX`。
* **代码签名与 2024 年免杀演进特征**：
  * 早期 `.pkg` 持有 Developer ID `"fenghua he"`（`32W7BZNTSV`），内嵌 Mach-O 使用包名 `com.injoy.ResignTool` 的 ad-hoc 签名；
  * 2024 年新样本（`ChatGPT`、`UnixProject`）同样采用 Objective-C 在 Xcode 中编译并附带 ad-hoc 签名，但将核心恶意方法名由 `JKEncrypt` 替换为 `UUnixMain`、`KCenterModity` 与 `ICenterModity`，成功绕过 Apple XProtect v2166 静态规则。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Pilfered Keys: Free App Infected by Malware Steals Keychain Data - Trend Micro](https://www.trendmicro.com/en_us/research/22/k/pilfered-keys-free-app-infected-by-malware-steals-keychain-data.html)
  * [The Many Faces of Undetected macOS InfoStealers - SentinelOne](https://www.sentinelone.com/blog/the-many-faces-of-undetected-macos-infostealers-keysteal-atomic-cherrypie-continue-to-adapt)
* **权威网页报告**：无外部独立网页报告链接（本篇为基于本地持久化实样与 Objective-See 归档元数据重构的样本档案，技术背景参考 Trend Micro `KeySteal` 披露）。
* **真实下载样本**：
* 样本家族 / 平台：`KeySteal` / `macOS Universal Fat`（Objective-See 样本池）
* 原始归档 SHA-256：`88e38541f497f413ea5f89b14811b35a490adcaa1fffe0529e985682bed4c40e`
* 本地样本总库路径：
* `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/KeySteal_410da3923ea3_KeySteal.zip`
* `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/KeySteal_410da3923ea30d5f.bin`
