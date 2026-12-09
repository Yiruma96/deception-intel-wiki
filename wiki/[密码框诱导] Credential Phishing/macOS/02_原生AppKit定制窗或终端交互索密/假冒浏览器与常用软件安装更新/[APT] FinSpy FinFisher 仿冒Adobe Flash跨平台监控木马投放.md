# [APT] FinSpy FinFisher 仿冒Adobe Flash跨平台监控木马投放

* **攻击类型**：高危权限诱导与跨平台商业监控木马投递（仿冒 Adobe Flash Player 更新告警页诱骗下载、跨平台后门安装包侧载、失败后弹窗诱导授予 root 权限及隐蔽持久化）
* **活跃时间与地区**：2011 年起长期追踪，本案核心发现集中于 2018 年 2 月至 2020 年 2 月（含 2019 年 4–11 月样本生成、2019 年 9 月伪装 Flash 站点及 2020 年 2 月 Cobalt Strike 测试）；针对埃及人权捍卫者（HRDs）、记者及公民社会组织（历史上亦见于巴林、埃塞俄比亚、阿联酋、土耳其）；原文披露覆盖 Windows、macOS、Linux、Android 四大平台样本，未公布具体感染数量或金额。
* **涉事软件与样本**：
  * 监控套件与关联组织：**FinSpy**（德国慕尼黑 FinFisher GmbH 开发）；埃及定向基础设施归属 **NilePhish**（PDB 路径暴露操作员用户名 `shenno`）；测试载荷 **Cobalt Strike**
  * 伪装应用与载体：Windows 仿冒 **Adobe Flash Player（32.0.0.269）** 安装包、后门化 **WinRAR 5.71**（`wrar571.exe`）、`clean.downloader.exe`（拉取合法 `putty.exe`）、含宏 Word 与混淆 VBS；macOS **`Jabuka.app`**（含 `installer`、`Info.plist`、`Resources/data`）与 **`caglayan-macos.dmg`**；Linux **`PDF`**（释放 `/tmp/udev2`）；Android **`WIFI.apk`**
  * 钓鱼域名、C2 与基础设施：`flash.browserupdate[.]download`、`files.browserupdate[.]download`（OVH `5.135.174[.]213` 反代至 Offshore Servers `185.125.230[.]203`）、`browserupdate[.]com`、`loglive.co`、`webmaillive.co`、`onlineaccount.live`、`https://172.241.27[.]171/support/personal.asp`、`158.69.105[.]207`、`hxxp://207.244.95.223/docs/attachment.php?attachmentid=ce9de8c78b1053b5b3c1ad7887ddf53d&d=`、TLV 代理 `185.25.50.[REDACTED]` 与 `103.11.67.[REDACTED]`（端口 443）
  * 高危权限与持久化点：诱导授予 **macOS root 权限**，写入 `/System/Library/LaunchAgents/logind.plist`、`/Library/Frameworks/Storage.framework` 与 `/private/etc/logind`；Linux 写入用户登录脚本及 KDE 自启动项（`~/.cache/.cfg`）；Android 启用短信、通讯录、定位与通话记录模块并支持短信重配置
  * 签名证书与 SHA-256 哈希：
    * Windows Flash 32.0.0.269 Dropper：`f960144126748b971386731d35e41288336ad72a9da0c6b942287f397d57c600`
    * Windows `clean.downloader.exe`：`14658327efaa15275fb8718956ee97ebcad5bc80312a4f3182a3b10cd3dcf257`
    * Windows `wrar571.exe`：`bb8c0e477512adab1db26eb77fe10dadbc5dcbf8e94569061c7199ca4626a420`
    * macOS `Jabuka.app` 组件：`37e749b79f4a24ead2868dffdb22c5034053615fed1166fdea05b4ca43b65c83`（`data`）、`b5304d70dfe832c5a830762f8abc5bc9c4c6431f8ecfe80a6ae37b9d4cb430fd`（`Info.plist`）、`80d6e71c54fb3d4a904637e4d56e108a8255036cbb4760493b142889e47b951f`（`installer`）
    * macOS `caglayan-macos.dmg`：`4f3003dd2ed8dcb68133f95c14e28b168bd0f52e5ae9842f528d3f7866495cea`
    * Linux `PDF`：`1e9162cd0941557304a6a097dfaadf59f90bc8bbaa9879afe67b5ce0d1514be8`；历史关联样本：`bd1b8bc046dbf19f8c9bbf9398fdbc47c777e1d9e6d9ff1787ada05ed75c1b12`
    * Android `WIFI.apk`：`854774a198db490a1ae9f06d5da5fe6a1f683bf3d7186e56776516f982d41ad3`（证书哈希：`7C6E4F2E84EBAA8D25040F63D840E14F6F822125`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向钓鱼引流或网络注入劫持

* **行为序列与强迫交互**：
  1. 自 2018 年起，NilePhish 依托 Offshore Servers 运营基础设施，于 2019 年 9–10 月注册 `loglive.co`、`webmaillive.co`、`onlineaccount.live` 等仿冒域名并搭建 `flash.browserupdate[.]download`，通过定向钓鱼或疑似埃及本地网络注入劫持将目标导向假冒更新站点。
  2. 2019 年秋季，另一独立服务器 `158.69.105[.]207` 公开暴露了面向 macOS（`Jabuka.app`）、Linux（`PDF`）、Windows（`wrar571.exe`）与 Android（`WIFI.apk`）的多平台 FinSpy 安装诱饵。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段钓鱼邮件或重定向文案的逐字原话。

#### 阶段 2：伪造更新告警页与跨平台安装包诱导下载

* **行为序列与强迫交互**：
  1. 受害者进入 `flash.browserupdate[.]download` 后，页面伪造 Adobe Flash Player 更新告警，且整页设为点击任意位置即自动下载后门化 Flash Player（32.0.0.269）释放器。
  2. 攻击者同步利用宏文档、后门化 WinRAR 5.71（`wrar571.exe`）、`WIFI.apk`、伪装文档 `PDF` 及 macOS 应用 `Jabuka.app`，诱导不同端侧用户手动下载安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 网页伪装成 Adobe Flash Player 更新警告提示，建议用户安装更新，点击页面任意区域均会触发捆绑木马的 Flash 安装包下载（报告原文："The website pretended to be a warning by Adobe Flash Player recommending installing an update. Clicking anywhere on the page would download a recent version of Flash Player backdoored with FinSpy."）。

#### 阶段 3：提权尝试、弹窗诱导授予 root 权限与持久化

* **行为序列与强迫交互**：
  1. **macOS 强制提权与持久化**：`Jabuka.app` 先检查是否位于虚拟机环境；若为物理机，则解密 `arch.zip` 并尝试通过内嵌旧版提权程序（`helper`、`helper2`）获取 root 权限。**若提权失败，则直接弹窗请求用户授予 root 管理员权限**，随后将插件部署至 `/Library/Frameworks/Storage.framework` 并在 `/System/Library/LaunchAgents/logind.plist` 注册自启动。
  2. **Linux 与 Windows 驻留**：Linux `PDF` 释放 `/tmp/udev2` 后在 `~/.cache/.cfg` 等隐藏目录部署 `crond` 与核心模块 `80.so`，并向 shell 登录配置及 KDE 自启动项写入伪装成系统字体加载的启动逻辑；Windows 释放器则连接远端地址内存加载后续载荷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 在 macOS 端，当内嵌提权程序均无法自动获取系统权限时，安装程序会向用户请求授予 root 管理员权限以启动下一阶段安装器（报告原文："This first stage uses the exploits to get root access. If none of them work, it will ask the user to grant root permissions to launch the next stage installer."）。

#### 阶段 4：模块化监控窃密与加密回传

* **行为序列与强迫交互**：
  1. macOS 与 Linux 核心组件按需解密 AES 加密插件，实现文件枚举（`FSMain`/`FSCF`/`FSAF`/`FSDF`）、命令行控制（`CL`）、音视频与屏幕录制（`A`/`CW`/`SM`）及键盘记录（`IO`/`MCMain`），Linux 版另含 Skype 监控模块（`14`）。
  2. PC 端将窃取数据经 `7f` 模块加密并随机伪装常见 `Content-Type` 通过 HTTPS（443 端口）回传；Android `WIFI.apk` 默认回传短信、通讯录、定位与通话记录，并可接收短信指令触发自毁或代理重配置。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对受害者的界面诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨平台混淆与环境规避架构**：
  * macOS 与 Linux 二进制均采用 `LLVM-obfuscator` 混淆，启动前检查虚拟机硬件特征与调试器状态（Linux `crond` 结合 `/tmp/.X11.lock` 互斥锁与 `ptrace` 自检）；Linux 持久化片段以注释 `# Load fonts by id` 伪装成字体配置加载任务。
* **自定义 TLV（Size-Type-Value）配置与对抗名单**：
  * macOS（`TlvTypeTrojanID: "Jabuka"`）与 Linux（`TlvTypeTrojanID: "PDF"`）共享反分析黑名单（`TlvTypeBlackListEntry`，屏蔽 `Procmon`、`wireshark`、`OllyDbg`、`idag`、`WinDbg` 等）及浏览器/即时通讯/邮件白名单（`TlvTypeWhiteListEntry`），并配置无代理超时自毁阈值（`TlvTypeConfigAutoRemovalIfNoProxy: 168`）。
* **Android 端内嵌配置与短信重配置机制**：
  * `WIFI.apk` 使用方法名混淆（如 `iIiOi11OIOOl01O`）与 XOR 字节数组加密字符串，基于设备属性哈希生成本地 Unix Socket，并将 TLV 配置直接嵌入 `.dex` 中；通过 Java 方法 `org.xmlpush.v3.q.c.a()` 解析 `TlvTypeMobileTargetEmergencyConfig` 短信实现远程参数与自毁时间（`TlvTypeConfigMobileAutoRemovalDateTime`）重配置。
* **Windows 后门入口与网络伪装特征**：
  * `wrar571.exe` 通过修改自解压程序入口校验跳转至内存加载逻辑；NilePhish 测试的 Cobalt Strike 配置启用 443 端口 SSL 通信，并将 HTTP 请求头伪装为 `www.amazon.com` 访问流量（注入目标为系统 `rundll32.exe`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Amnesty Security Lab: FinSpy Found in Egypt (Mac & Linux Revealed)](https://securitylab.amnesty.org/latest/2020/09/german-made-finspy-spyware-found-in-egypt-and-mac-and-linux-versions-revealed)
* 本地真实样本总库归档（SHA-256 `854774a198db490a1ae9f06d5da5fe6a1f683bf3d7186e56776516f982d41ad3`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_854774a198db490a1ae9f06d5da5fe6a1f683bf3d7186e56776516f982d41ad3.zip`；静态特征：READ_SMS, RECEIVE_SMS, SEND_SMS, READ_CONTACTS, NFC, RECORD_AUDIO
