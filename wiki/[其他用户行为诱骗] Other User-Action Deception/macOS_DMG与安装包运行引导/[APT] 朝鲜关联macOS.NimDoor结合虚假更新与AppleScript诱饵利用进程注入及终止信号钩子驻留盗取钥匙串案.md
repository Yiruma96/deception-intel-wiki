# [APT] 朝鲜关联macOS.NimDoor结合虚假更新与AppleScript诱饵利用进程注入及终止信号钩子驻留盗取钥匙串案

* **攻击类型**：APT 社工诱骗与高危权限/进程注入持久化对抗（Telegram 冒充熟人约会 + 假冒 `Zoom SDK` 更新引导运行万行空白填充 AppleScript、滥用调试授权实施挂起进程注入、利用 `SIGINT`/`SIGTERM` 终止信号钩子反杀重装持久化并盗取钥匙串与 Telegram 会话）
* **活跃时间与地区**：2024 年 10 月–2025 年 7 月（2024 年 10 月剥离版 `CoreKitAgent` 首次由韩国上传至 VirusTotal；2025 年 4 月针对 Web3 与加密货币初创企业的野外攻击集中爆发，Huntabil.IT 于 4 月 23 日、Huntress 于 6 月中旬、SentinelLabs 于 7 月陆续披露） · 全球（含韩国上传遥测及多家 Web3/加密行业机构） · 公开多起 Web3 与加密货币机构同类遇袭事件，SentinelLabs 共计收录 17 项核心二进制 SHA-1 与 5 项恶意脚本 SHA-1
* **涉事软件与样本**：
  * **恶意家族**：`macOS.NimDoor`（混合 AppleScript、C++ 与 Nim 语言编写的复合 macOS 攻击链；Huntress 关联同初期链条至朝鲜 BlueNoroff 活动）
  * **伪装对象与视觉欺骗路径**：假冒 `Zoom` 会议与 `Zoom SDK` 更新脚本 `zoom_sdk_support.scpt`；后期持久化路径冒充 Google（`~/Library/Application Support/Google LLC/GoogIe LLC`，文件名故意以大写字母 `I` 冒充小写 `l`；LaunchAgent `~/Library/LaunchAgents/com.google.update.plist`）；伪装系统服务路径 `~/Library/CoreKit/CoreKitAgent`、`~/Library/DnsService/`、`~/.ses`；临时配置 `/private/tmp/cfg` 与 `/private/tmp/.config`
  * **核心载荷组件（附 Ad-hoc 签名标识符）**：
    * 链条一（C++ 进程注入 + WSS 远控 + Bash 窃密）：`a`（标识符 `InjectWithDyldArm64`，携带 `com.apple.security.cs.debugger` 与 `com.apple.security.get-task-allow` 授权）、`netchk`（经 PBKDF2-HMAC-SHA256 解密出良性随机生成载体 `Target` 与实际远控载荷 `trojan1_arm64`）、窃密脚本 `upl` 与 `tlgrm`
    * 链条二（Nim 持久化 + 信号反杀 + AppleScript 信标）：`installer`（约 233 KB，标识符 `user_startup_installer_arm64`）、`GoogIe LLC`（约 195 KB，标识符 `user_startup_loader_arm64`）、`CoreKitAgent`（未剥离版约 340 KB `user_startup_main_arm64` / 剥离版约 233 KB）、持久化 AppleScript 信标 `~/.ses`
  * **C2 与仿冒域名**：
    * 假冒 Zoom 更新投放域名：`support.us05web-zoom[.]pro`、`support.us05web-zoom[.]forum`、`support.us05web-zoom[.]cloud`、`support.us06web-zoom[.]online`（诱导页面最终重定向至真实 Zoom 会议 `https://us05web.zoom[.]us/j/4724012536?pwd=ADlAXdxkUclRhvYoJbpKQmizkQ1RV4.1`）
    * 远控与数据外传 C2：`wss://firstfromsep[.]online/client`（`trojan1_arm64` 加密 WebSocket 通道）、`https://dataupload[.]store/uploadfiles`（`upl` 与 `tlgrm` 数据上传）、`writeup[.]live` 与 `safeup[.]store`（`~/.ses` AppleScript 信标 C2）
  * **样本 SHA-1 哈希（SentinelLabs 报告完整清单）**：
    * 二进制：`027d4020f2dd1eb473636bc112a84f0a90b6651c` (`trojan1_arm64` x86_64)、`0602a5b8f089f957eeda51f81ac0f9ad4e336b87` (`GoogIe LLC` universal)、`06566eabf54caafe36ebe94430d392b9cf3426ba` (`installer` universal)、`08af4c21cd0a165695c756b6fda37016197b01e7` (`installer` universal)、`16a6b0023ba3fde15bd0bba1b17a18bfa00a8f59` (`GoogIe LLC` arm64)、`1a5392102d57e9ea4dd33d3b7181d66b4d08d01d` (`CoreKitAgent` x86_64)、`2c0177b302c4643c49dd7016530a4749298d964c` (`CoreKitAgent` arm64)、`2d746dda85805c79b5f6ea376f97d9b2f547da5d` (`netchk` arm64)、`2ed2edec8ccc44292410042c730c190027b87930` (`trojan1_arm64` arm64)、`3168e996cb20bd7b4208d0864e962a4b70c5a0e7` (`GoogIe LLC` x86_64)、`5b16e9d6e92be2124ba496bf82d38fb35681c7ad` (`a` universal)、`7c04225a62b953e1268653f637b569a3b2eb06f8` (`installer` arm64)、`945fcd3e08854a081c04c06eeb95ad6e0d9cdc19` (`CoreKitAgent` universal)、`a25c06e8545666d6d2a88c8da300cf3383149d5a` (`CoreKitAgent` universal)、`c9540dee9bdb28894332c5a74f696b4f94e4680c` (`GoogIe_LLC` universal)、`e227e2e4a6ffb7280dfe7618be20514823d3e4f5` (`installer` x86_64)、`ee3795f6418fc0cacbe884a8eb803498c2b5776f` (`netchk` x86_64)
    * 脚本：`023a15ac687e2d2e187d03e9976a89ef5f6c1617` (`zoom_sdk_support.scpt`)、`bb72ca0e19a95c48a9ee4fd658958a0ae2af44b6` (`tlgm`/`tlgrm`)、`4743d5202dbe565721d75f7fb1eca43266a652d4` (`upl`)、`1e76f497051829fa804e72b9d14f44da5a531df8` (`expl`、`upl` 变体)、`79f37e0b728de2c5a4bfe8fcf292941d54e121b8` (`upl` 变体)

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Telegram 冒充熟人邀约会议并投递虚假 Zoom 更新指引

* **行为序列与强迫交互**：
  1. 攻击者在 Telegram 上冒充 Web3/加密货币企业员工所信赖的联系人，主动发起沟通并邀请目标通过 `Calendly` 预约一场线上视频会议。
  2. 会议预约确认后，攻击者向受害者发送一封包含 Zoom 会议链接的电子邮件，并在正文中附带操作要求，声称入会前需先运行一个名为“Zoom SDK update script”的更新修复脚本。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原文指出，攻击者在 Telegram 上冒充可信联系人邀约通过 Calendly 排期会议，随后发送附带 Zoom 会议链接的邮件，并指示目标运行所谓的“Zoom SDK 更新脚本（Zoom SDK update script）”。

#### 阶段 2：诱导在 Script Editor 中手动点击运行万行空白填充的 `.scpt` 假更新脚本

* **行为序列与强迫交互**：
  1. 受害者打开从仿冒域名（如 `support.us05web-zoom[.]forum`）下载的 AppleScript 文件 `zoom_sdk_support.scpt`。该脚本刻意在顶部/前段填充约 **10,000 行纯空白字符** 以隐藏末端真正恶意代码，令习惯于快速扫一眼脚本前几行的用户难察异常。
  2. 在脚本第 10121 行附近，攻击者精心排布了一段以 `#` 号边框围起来的仿官方提示横幅，声称受害者当前的 Zoom SDK 版本已弃用，诱导其直接点击 Script Editor 顶部的 `▶️` 开始按钮执行更新（横幅下方紧跟一行暴露制作痕迹的拼写失误注释 `-- Zook SDK update`）。
  3. 受害者点击 `▶️` 运行后，脚本先通过 `open -g` 静默在后台打开真实合法的 Zoom 官方开发文档网址 `https://developers.zoom.us/docs/sdk/native-sdks/` 作为烟雾弹掩护，同时在文件末尾执行 3 行恶意指令，向 `support.us05web-zoom[.]forum` 请求第二阶段脚本。
  4. 二阶段脚本下载名为 `check` 的 HTML 文件（内含真实 Zoom 会议跳转链接以维持正常入会假象），同时将 HTML 通过 `curl` 与 `run script` 解析执行，进而向 `/private/var/tmp` 落地 `a` 与 `installer` 两个 Mach-O 可执行文件，正式劈叉拉起两条独立并行攻击链。
* **真实诱骗原话 / 界面文案**：

> **【zoom_sdk_support.scpt 脚本内嵌横幅提示原文（Script Editor 第 10121 行）】**
> * `"Update Zoom SDKs to newer versions"`（“将 Zoom SDK 更新至新版本”）
> * `"Your current Zoom SDK version is deprecated. Zoom SDK allows developers to integrate Zoom's video conferencing features into applications for enhanced communication and collaboration. To ensure optimal performance, security, and access to new features, please update to the latest version by pressing the ▶️ start button."`（“您当前的 Zoom SDK 版本已弃用。Zoom SDK 允许开发者将 Zoom 视频会议功能集成到应用中以提升沟通协作体验。为确保最佳性能、安全性及使用新功能，请点击 ▶️ 开始按钮更新至最新版本。”）
>
> **【二阶段 check HTML 真实会议重定向掩护文案】**
> * `"<a ref=\"https://us05web.zoom[.]us/j/4724012536?pwd=ADlAXdxkUclRhvYoJbpKQmizkQ1RV4.1\">Temporary Redirect</a>"`（“临时重定向”）

![阶段 2 实景（报告原图）：Script Editor 中打开的 zoom_sdk_support.scpt 诱饵脚本，显示万行空白填充后的假冒 Zoom SDK 弃用警告横幅及 Zook 拼写失误](../../assets/report_screenshots/p1_perm/www-sentinelone-com-edcd809c36_c2ba8afa.png)

#### 阶段 3：链条一实施挂起进程注入并建立加密 WSS 远控通道

* **行为序列与强迫交互**：
  1. 通用架构 C++ 二进制 `a`（标识符 `InjectWithDyldArm64`，以参数 `./a ./netchk gift123$%^` 调用，全部操作暂存于新建目录 `~/Library/DnsService`）读取同目录加密文件 `netchk`。
  2. `a` 使用口令 `gift123$%^` 配合 Base64 串前 16 个字符作为盐值，经 10,000 次迭代 PBKDF2-HMAC-SHA256 派生 32 字节密钥，调用封装 `CCCrypt` 的自定义 CBC 模式块链异或解密出两个内嵌 Mach-O 文件：良性随机生成程序 `Target` 与核心远控载荷 `trojan1_arm64`。
  3. 借助二进制自带的 `com.apple.security.cs.debugger` 与 `com.apple.security.get-task-allow` 调试权限，`a` 通过 `posix_spawnattr_setflags(&attrp, POSIX_SPAWN_START_SUSPENDED)` 以挂起状态拉起无害的 `Target` 进程，将 `trojan1_arm64` 代码注入其内存空间后，发送 `kill(pid, SIGCONT)` 恢复进程执行，完成 macOS 上极为罕见的进程注入。
  4. 注入后的 `trojan1_arm64` 完成 HTTP 握手后建立 TLS 加密的 WebSocket 长连接 `wss://firstfromsep[.]online/client`，采用 3 套不同 RC4 密钥结合 Base64 多层加密通信，向操作者开放 `execCmd` (12)、`setCwd` (34)、`getCwd` (78)、`getSysInfo` (234) 远控能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：链条一 Bash 脚本打包外传五款浏览器、钥匙串与 Telegram 加密会话

* **行为序列与强迫交互**：
  1. `trojan1_arm64` 随即拉取并执行两份专门化 Bash 窃密脚本：`upl` 与 `tlgrm`。
  2. `upl` 静默扫描并复制五大浏览器（`Arc`、`Brave`、`Firefox`、`Google Chrome`、`Microsoft Edge`）数据至 `/private/var/tmp/uplex_<username>/<browser>/`，同步收集系统级钥匙串 `/Library/Keychains/System.keychain`、用户登录钥匙串 `~/Library/Keychains/login.keychain-db` 以及终端历史记录 `~/.bash_history`、`~/.zsh_history`、`~/.zsh/`，随后调用 macOS 原生 `ditto -ck` 压缩并通过 `curl` 上传至 `https://dataupload[.]store/uploadfiles`。
  3. `tlgrm` 专门定位窃取 Telegram 本地加密数据库 `postbox/db` 及配套解密密钥块 `.tempkeyEncrypted`（用于攻击者离线解密或暴力破解会话），并调用结构几乎完全一致的 `uploadData()` 函数上传至同一接口 `https://dataupload[.]store/uploadfiles`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：链条二 Nim 载荷注册 `SIGINT`/`SIGTERM` 钩子实现“越杀越驻留”与轻量级 AppleScript 信标

* **行为序列与强迫交互**：
  1. 与链条一并行，约 233 KB 的 Nim 编译二进制 `installer` 检查 `~/Library/LaunchAgents/com.google.update.plist`，创建 `~/Library/CoreKit/` 与 `~/Library/Application Support/Google LLC/`（或 `GoogIe LLC`）目录，并在 `/private/tmp/cfg` 或 `/private/tmp/.config` 初始化 0 字节只写配置文件，随后释放 `GoogIe LLC`（小写 `l` 替换为大写 `I` 的拼写伪装）与 `CoreKitAgent`。
  2. `GoogIe LLC` 采集本地环境信息与硬编码数据，加密生成 298 字节十六进制配置写入 `/private/tmp/.config` 或 `cfg` 后拉起 `CoreKitAgent`。`CoreKitAgent` 基于 macOS `kqueue` 与 10 分支表驱动状态机异步运行（包含一个利用 `mach_absolute_time()` 注册的 10 分钟异步休眠 `0x927c0` / 600,000 ms 反沙箱机制），并将包含 `CLIENT_AUTH_KEY`（前 47 字符与 `SERVER_AUTH_KEY` 一致）的配置写入 `~/Library/LaunchAgents/com.google.update.plist` 实现开机启动。
  3. **终止信号钩子反杀驻留**：在状态机 Case 1 中，`CoreKitAgent` 主动覆写捕获 `SIGINT`（0x2，如用户终端按 `Ctrl+C`）与 `SIGTERM`（0xf，如用户使用 `kill` 命令、活动监视器结束进程或系统关机重启）。一旦受害者或安全人员试图终止该恶意进程，信号处理器在进程临死退出瞬间立即触发持久化重装逻辑——重新向磁盘写入 LaunchAgent `com.google.update.plist`、`GoogIe LLC` 与 `CoreKitAgent` 副本，并调用 `addExecutionPermissions_user95startup95mainZutils_u32` 赋予可执行权限，实现“越杀越驻留”。
  4. **轻量级 AppleScript 信标后门**：`CoreKitAgent` 另通过 `_fromHex__pkgZnimcryptoZutils_u257` 解码一段长十六进制字符串，在磁盘释放隐藏文件 `~/.ses` 并用 `osascript` 启动。`~/.ses` 将字符串拆分为字符列表以躲避静态扫描，每 30 秒随机向 `writeup[.]live` 或 `safeup[.]store` 上报本机进程列表，并通过 `run script` 直接执行 C2 返回的任何 AppleScript 指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **AppleScript 空白填充与字符拆分混淆**：
  * `zoom_sdk_support.scpt` 使用 10,000 行空白字符把恶意代码推至文件极深处，并借后台 `open -g` 拉起官方 Zoom SDK 文档网页转移用户注意力。
  * `~/.ses` 将 C2 域名（`writeup[.]live`、`safeup[.]store`）与 HTTP 请求头拆分为单字符列表拼接构造，规避常规文本规则匹配，并以 `date` Unix 时间戳生成受害主机唯一标识。
* **挂起进程注入与加密通信协议细节**：
  * `InjectWithDyldArm64` (`a`) 依赖 `com.apple.security.cs.debugger` 与 `com.apple.security.get-task-allow` 权限实施 `POSIX_SPAWN_START_SUSPENDED` + 代码注入 + `SIGCONT` 唤醒。
  * `trojan1_arm64` 与 `wss://firstfromsep[.]online/client` 通信采用三组硬编码 RC4 密钥：身份认证 `auth` 消息 `payload.cipher` 密钥 `Ej7bx@YRG2uUhya#50Yt*ao`；下发指令 `message` 消息密钥 `3LZu5H$yF^FSwPu3SqbL*sK`；整包 JSON（含 `{"name":"","payload":"","target":""}`）外层密钥 `lZjJ7iuK2qcmMW6hacZOw62`。
* **Nim 表驱动状态机、异步休眠与信号反杀**：
  * `CoreKitAgent` 入口 `_main` 转入异步延续函数 `_mainX20X28AsyncX29___user95startup95main_u45`，通过硬编码查找表 `00 00 fe ff 03 00 00 00 fe ff fe ff fe ff fe ff` 驱动 10 个状态分支切换。
  * Case 6 异步休眠伪代码：
```c
void* rax_29 = _sleepAsync__user95startup95main_u73(0x927c0);  // 600,000ms = 10min
if (*r12 != 0)
    _eqdestroy___pureZasyncdispatch_u1229(rax_29);  // Error cleanup
else {
    _eqsink___pureZasyncdispatch_u7188(rsi_1 + 0x40, rax_29);  // Store future
    if (*r12 == 0) {
        *(r15 + 8) = 7;  // Transition to state 7
        rsi_15 = *(r15 + 0x40);
    }
}
```
  * Case 1 拦截 `0x2` (`SIGINT`) 与 `0xf` (`SIGTERM`)，在捕获终止信号瞬间自动重建 LaunchAgent、Loader 与 Trojan 副本并重置可执行权限（需使用不可拦截的 `SIGKILL` / `kill -9` 才可绕过其信号处理器）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [macOS NimDoor | DPRK Threat Actors Target Web3 with AppleScript Lures, Nim Binaries & SIGTERM Persistence - SentinelOne](https://www.sentinelone.com/labs/macos-nimdoor-dprk-threat-actors-target-web3-and-crypto-platforms-with-nim-based-malware)
