# [事件] OSX.KeRanger混入带合法开发者签名的Transmission官方磁盘映像绕过Gatekeeper加密勒索案

* **攻击类型**：高危权限诱导与官方软件供应链投毒勒索（合法签名证书绕过 Gatekeeper · 资源文件伪装可执行载荷与 3 日潜伏加密勒索）
* **活跃时间与地区**：2016 年 3 月 4 日 11:00 PST 至 3 月 5 日 19:00 PST（官方分发窗口，3 月 4 日检出并由 Unit 42 于 3 月 6 日披露） · 全球 macOS 用户 · 首款实战化 OS X 勒索软件，单机索要 1 枚比特币（当时约合 400 美元）
* **涉事软件与样本**：
  * 被投毒正版软件：开源 BT 客户端 `Transmission` v2.90（官网分发包 `Transmission-2.90.dmg`、`Transmission.app`）
  * 恶意家族：`OSX.KeRanger`（`Ransomware.OSX.KeRanger`）
  * 滥用签名证书：持有合法 Apple Mac 应用开发证书的土耳其公司，Developer ID 为 `Z7276PX673`（与 Transmission 过往官方签名 ID 不同，后遭 Apple 吊销并更新 XProtect 特征）
  * 核心载荷与状态文件：`Transmission.app/Contents/Resources/General.rtf`（UPX 3.91 加壳且伪装为 RTF 图标的 Mach-O 可执行文件）、`~/Library/kernel_service`、`~/Library/.kernel_pid`、`~/Library/.kernel_time`、`~/Library/.kernel_complete`、勒索说明 `README_FOR_DECRYPT.txt`
  * Tor 代理 C2 域名：`lclebb6kvohlkcml.onion[.]link` / `.nu`、`bmacyzmea723xyaz.onion[.]link` / `.nu`、`nejdtkok7oz5kjoc.onion[.]link` / `.nu`
  * 收款比特币地址：`1PGAUBqHNcwSHYKnpHgzCrPkyxNxvsmEof`
  * 样本 SHA-256 哈希：
    * 变体 1：`Transmission-2.90.dmg`（`d1ac55a4e610380f0ab239fcc1c5f5a42722e8ee1554cba8074bbae4a5f6dbe1`）、`Transmission` 主程序（`e3ad733cea9eba29e86610050c1a15592e6c77820927b9edeb77310975393574`）、`General.rtf`（`31b6adb633cff2a0f34cefd2a218097f3a9a8176c9363cc70fe41fe02af810b9`）
    * 变体 2：`Transmission-2.90.dmg`（`d7d765b1ddd235a57a2d13bd065f293a7469594c7e13ea7700e55501206a09b5`）、`Transmission` 主程序（`ddc3dbee2a8ea9d8ed93f0843400653a89350612f2914868485476a847c6484a`）、`General.rtf`（`6061a554f5997a43c91f49f8aaf40c80a3f547fc6187bee57cd5573641fcf153`）

---

### 攻击链路完整还原

#### 阶段 1：接触与投毒（官方网站分发恶意磁盘映像）

* **行为序列与强迫交互**：
  1. 2016 年 3 月 4 日上午，攻击者向开源 BT 客户端 Transmission 官方下载站（`https://www.transmissionbt.com` / `download.transmissionbt.com`）投放两份被重新编译并植入 `KeRanger` 的 `Transmission-2.90.dmg` 安装映像。
  2. 普通 Mac 用户沿正常官方渠道访问下载页面并点击 `Download Now` 获取安装文件，对官方域名与 HTTPS 绿锁具有天然信任。

![阶段 1 实景（报告原图）：Transmission 官网挂马分发页面提供 2.90 版下载入口](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--0a74bfc3d3_296a373b.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（页面维持 Transmission 2.90 官方常规下载入口文案）。

#### 阶段 2：合法证书签名绕过 Gatekeeper 校验

* **行为序列与强迫交互**：
  1. 受害者下载挂载 `Transmission-2.90.dmg` 后将 `Transmission.app` 拖入应用程序目录并双击启动。
  2. 由于恶意安装包使用了有效的 Apple 开发者签名证书（Team ID `Z7276PX673`）重新签名，macOS 默认 Gatekeeper 安全校验直接放行，未弹出任何未签名或未知开发者拦截警告。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪装文档载荷释放与三日静默休眠

* **行为序列与强迫交互**：
  1. 篡改后的主程序 `Transmission.app/Contents/MacOS/Transmission` 在渲染任何客户端界面之前，先将包内 `Contents/Resources/General.rtf`（表面采用 RTF 文档图标伪装，实为 UPX 3.91 加壳的 Mach-O 可执行文件）复制为 `~/Library/kernel_service` 并立即运行，同时正常加载 BT 客户端前台界面作为掩护。
  2. `kernel_service` 首次执行时在 `~/Library/` 下创建 `.kernel_pid`、`.kernel_time` 与 `.kernel_complete` 文件并记录当前时间戳，随后进入长达 3 天的休眠期（另有一变体在休眠期间每 5 分钟向 C2 发送一次轮询请求），刻意错开安装时间窗口以规避关联排查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Tor 网络取钥、全盘加密与比特币赎金勒索

* **行为序列与强迫交互**：
  1. 3 天潜伏期满后，载荷采集受感染 Mac 的型号名称与 UUID，通过 `onion[.]link` / `onion[.]nu` Tor 网关域名上报 C2，直至获取两段 Base64 编码响应（第一段为 RSA 公钥，第二段为赎金说明文本）。
  2. 载荷随后遍历 `/Users` 目录全量文件以及 `/Volumes` 下匹配约 300 种扩展名（涵盖文档、图片、音视频、压缩包、源代码、数据库、邮件与证书）的文件，加密后追加 `.encrypted` 后缀，并在各加密目录下生成 `README_FOR_DECRYPT.txt` 勒索信要求受害者访问指定 Tor 网页支付 1 枚比特币赎回文件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（`README_FOR_DECRYPT.txt` 勒索要求）】**
> * 勒索信要求受害者通过特定 Tor 网络站点向比特币地址 `1PGAUBqHNcwSHYKnpHgzCrPkyxNxvsmEof` 支付整整 1 枚比特币（当时约 400 美元），该站点同时向受害者提供从外部渠道购买比特币并转账以换取解密包的引导说明。

---

### 真实样本静态逆向与代码对抗特征

* **文件图标伪装与加壳启动链路**：恶意组件将 Mach-O 可执行体伪装为 `Contents/Resources/General.rtf` 并使用 UPX 3.91 加壳，通过篡改合法 `Transmission` 主程序入口在 UI 出现前完成向 `~/Library/kernel_service` 的拷贝、赋权与后台拉起；值得注意的是，已披露版本未写入 `LaunchAgents` 持久化配置，重启或强杀 `kernel_service` 进程即可中止后台驻留（除非再次运行受感染应用）。
* **混合密码体制与未启用功能模块**：样本静态链接开源加密库 `mbed TLS`（原 PolarSSL），对每个目标文件生成随机数并以 C2 下发的 RSA 公钥加密封装于文件头部，再结合文件内容派生初始化向量（IV）混合生成 AES 密钥执行对称加密。静态符号分析还发现样本中包含已实现但尚未启用的 `_create_tcp_socket`、`_execute_cmd` 与 `_encrypt_timemachine` 函数，表明攻击者同步处于开发后门指令及加密 Time Machine 备份以彻底阻断系统恢复的演进阶段。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New OS X Ransomware KeRanger Infected Transmission BitTorrent Client Installer](https://unit42.paloaltonetworks.com/new-os-x-ransomware-keranger-infected-transmission-bittorrent-client-installer)
