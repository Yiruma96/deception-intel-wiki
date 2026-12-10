# [事件] Elmedia Player与Folx官网遭入侵分发捆绑OSX.Proton的合法签名磁盘映像窃取钥匙串与钱包案

* **攻击类型**：macOS 官方网站供应链投毒与合法开发者签名滥用（Supply-Chain Attack / Trojanized Disk Image with Valid Apple Developer ID & Fake Authorization Prompt）
* **活跃时间与地区**：2017 年 10 月 19 日美东时间 08:00 至 15:15 EDT（ESET 10:35am EDT 邮件通报 Eltima，2:25pm EDT 厂商确认处置，3:10pm EDT 官网清理恢复正常，10 月 20 日 12:15pm EDT 补充确认 `Folx` 亦遭捆绑；C2 域名注册于 2017-10-15） · 全球 macOS 用户（`Elmedia Player` 此前用户规模已突破 1,000,000；仅官网直链下载受影响，应用内置自动更新机制未遭篡改；Apple 随后吊销涉案开发者签名证书）
* **涉事软件与样本**：
  * **遭投毒正版应用**：Eltima 旗下 `Elmedia Player`（媒体播放器）与 `Folx`（下载管理器）
  * **投毒分发 URL**：`hxxps://mac[.]eltima[.]com/download/elmediaplayer.dmg`、`hxxp://www.elmedia-video-player.[.]com/download/elmediaplayer.dmg`、`hxxps://mac.eltima[.]com/download/downloader_mac.dmg`
  * **苹果开发者签名证书**：
    * 正版原生签名（2017-07-24 04:56:24 EDT）：`Developer ID Application: ELTIMA LLC (N7U4HGP254)`（SHA-1：`0603353852e174fc0337642e3957c7423f182a8c`）
    * 投毒重打包签名（2017-10-19 08:00:05 / 12:22:24 / 14:00:38 EDT 实时重打包）：`Developer ID Application: Clifton Grimm (9H35WM5TA5)`
  * **恶意家族与落地文件**：`OSX/Proton`（`OSX/Proton.D` 启动器、`OSX/Proton.C` 主载荷）；落地路径 `/tmp/Updater.app/`、`/Library/LaunchAgents/com.Eltima.UpdaterAgent.plist`、`/Library/.rand/`、`/Library/.rand/updateragent.app/Contents/MacOS/updateragent`
  * **C2 基础设施**：`eltima[.]in` / `5.196.42.123`（仿冒合法域名 `eltima.com`，域名注册于 2017-10-15）
  * **SHA-1 哈希清单**：
    * 投毒 DMG 安装包（3 个）：`e9dcdae1406ab1132dc9d507fd63503e5c4d41d9`（08:00:05）、`8cfa551d15320f0157ece3bdf30b1c62765a93a5`（12:22:24）、`0400b35d703d872adc64aa7ef914a260903998ca`（14:00:38）
    * `Elmedia Player.app/Contents/Resources/.pl.zip`（含 Proton 与 Python 脚本，2 个）：`9E5378165BB20E9A7F74A7FCC73B528F7B231A75`、`10A09C09FD5DD76202E308718A357ABC7DE291B5`
    * `Elmedia Player.app/Contents/MacOS/Elmedia Player`（`OSX/Proton.D` 启动器包装，2 个）：`C9472D791C076A10DCE5FF0D3AB6E7706524B741`、`30D77908AC9D37C4C14D32EA3E0B8DF4C7E75464`
    * `Updater.app/Contents/MacOS/Updater`（`OSX/Proton.C` 未签名载荷，2 个）：`3EF34E2581937BABD2B7CE63AB1D92CD9440181A`、`EF5A11A1BB5B2423554309688AA7947F4AFA5388`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官网供应链篡改与合法开发者证书实时重打包

* **行为序列与强迫交互**：
  1. 2017 年 10 月 15 日，攻击者抢先注册与软件商官网 `eltima.com` 高度相似的仿冒 C2 域名 `eltima[.]in`（解析至 `5.196.42.123`），延用了此前投毒 `HandBrake`（仿冒域名 `handbrakestore[.]com`、`handbrake[.]cc`）的同款供应链手法。
  2. 2017 年 10 月 19 日美东时间 08:00 起，攻击者攻陷 Eltima 官网分发链，将 `Elmedia Player` 与 `Folx` 的官方 `.dmg` 下载链接替换为捆绑有 `OSX/Proton` 的木马化包装版本，并在当天 08:00、12:22、14:00 至少三次实时重打包。
  3. 攻击者使用第三方有效苹果开发者证书 **`Developer ID Application: Clifton Grimm (9H35WM5TA5)`** 对重打包后的恶意应用进行签名（取代原厂证书 `ELTIMA LLC (N7U4HGP254)`），使安装包完全具备通过苹果系统校验的合法签名外衣。
* **真实诱骗原话 / 界面文案**：原文未披露攻击者入侵官网页面时修改的具体网页文案。

#### 阶段 2：信任渠道下载挂载与 Gatekeeper 零告警放行

* **行为序列与强迫交互**：
  1. 受害者主动访问开发商官方下载页面（`mac.eltima.com` 或 `elmedia-video-player.com`），下载 `elmediaplayer.dmg` 或 `downloader_mac.dmg` 磁盘映像。
  2. 挂载 `.dmg` 并将应用拖入运行后，由于包装器携带未吊销的有效 `Developer ID` 签名，macOS Gatekeeper 直接放行，不弹出任何“未知开发者”拦截告警。
  3. 恶意启动器首先从应用自身 `Resources` 目录启动真正的 `Elmedia Player` 主程序，在前台正常呈现播放器窗口作为掩护，随后从 `Contents/Resources/.pl.zip` 解压并拉起 `/tmp/Updater.app/` 中的 `OSX/Proton` 载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段安装界面或加载界面的具体提示文字。

#### 阶段 3：伪造系统授权弹窗诱骗管理员密码提权

* **行为序列与强迫交互**：
  1. `OSX/Proton` 在正版软件界面掩护下，向用户弹出一个高仿 macOS 原生系统的**假授权窗口（fake Authorization window）**，请求管理员权限以完成所谓的初始化或更新操作。
  2. 由于受害者刚刚自主从官网下载并首次安装启动软件，对此类系统认证框戒备心理极低，极易顺势输入本机管理员账号与密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `OSX/Proton` 在前台运行正版 `Elmedia Player` 的同时弹出一个伪造的 macOS 授权认证弹窗（fake Authorization window），诱骗刚启动软件的用户输入管理员密码以获取 root 权限。

#### 阶段 4：全局 LaunchAgent 持久化与钥匙串、钱包全量窃取

* **行为序列与强迫交互**：
  1. 一旦获得管理员密码，`OSX/Proton` 即写入系统级持久化配置 `/Library/LaunchAgents/com.Eltima.UpdaterAgent.plist`（指向 `/Library/.rand/updateragent.app/Contents/MacOS/updateragent`，对所有用户生效并自启保活）。
  2. 后门自动采集系统指纹，包括硬件序列号（`IOPlatformSerialNumber`）、当前用户全名、主机名、SIP 状态（`csrutil status`）、默认网关（`route -n get default | awk '/gateway/ { print $2 }'`）与已安装应用列表。
  3. 载荷批量窃取高价值凭据与资产数据：利用改进版 `chainbreaker` 工具提取 macOS 钥匙串（Keychain）密码、窃取 Chrome/Safari/Opera/Firefox 历史记录与 Cookies/登录数据、打包全部 `.ssh` 私钥、`.gnupg` 密钥、Tunnelblick VPN 配置、1Password（3.9 / 4）数据库以及 Electrum（`~/.electrum/wallets`）、Bitcoin Core（`wallet.dat`）与 Armory 加密货币钱包文件，并可通过 C2（`eltima[.]in`）下发 SSH 隧道（22/5900 端口）与任意命令执行指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方文字或弹窗话术。

---

### 真实样本静态逆向与代码对抗特征

* **持久化 LaunchAgent 配置文件（`/Library/LaunchAgents/com.Eltima.UpdaterAgent.plist`）**：
  ```text
  $ plutil -p /Library/LaunchAgents/com.Eltima.UpdaterAgent.plist
  {
    "ProgramArguments" => [
      0 => "/Library/.rand/updateragent.app/Contents/MacOS/updateragent"
    ]
    "KeepAlive" => 1
    "RunAtLoad" => 1
    "Label" => "com.Eltima.UpdaterAgent"
  }
  ```
* **远控后门指令集（`OSX/Proton`）**：
  * `archive`（使用 zip 归档文件）、`copy` / `create` / `delete`（本地文件增删改查）、`download` / `upload`（向 C2 传收文件）、`file_search`（执行 `find / -iname "%@" 2> /dev/null` 全盘检索）、`force_update`（带数字签名校验的自更新）、`phonehome`、`remote_execute`（执行 `.zip` 内二进制或任意 shell 命令）、`tunnel`（利用 22 或 5900 端口建立 SSH 隧道）。
* **多层次溯源与仿冒基础设施特征**：
  * 攻击者采用外层合法签名启动器（`Elmedia Player.app/Contents/MacOS/Elmedia Player`）+ 内嵌加密压缩包（`Resources/.pl.zip`）+ 未签名后台载荷（`Updater.app/Contents/MacOS/Updater`）的三层嵌套结构规避 Gatekeeper，且 C2 域名均采用与受害软件官网高度相似的仿冒命名（如 `eltima.com` 对应 `eltima[.]in`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [OSX/Proton spreading again through trojanized Elmedia Player installer](https://www.welivesecurity.com/2017/10/20/osx-proton-supply-chain-attack-elmedia)
